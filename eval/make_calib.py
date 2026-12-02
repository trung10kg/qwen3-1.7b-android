"""Build the imatrix calibration text: ~70% Vietnamese Wikipedia, ~30% WikiText-2 train.

Eval data (wiki.test.raw, vi_qa.jsonl, HellaSwag) is never used as calibration input.
vi_qa.jsonl is read only to drop paragraphs that contain an eval question or answer.

Usage:
  python make_calib.py --vi-parquet data/viwiki/20231101.vi/train-00001-of-00004.parquet
Writes data/calib_vi_en.txt and data/calib_stats.json.
"""
import argparse
import json
import random
import re
import unicodedata
from pathlib import Path

import pyarrow.parquet as pq
from transformers import AutoTokenizer

ROOT = Path(__file__).resolve().parent
FORBIDDEN = ("wiki.test.raw", "hellaswag", "vi_qa")

TOPIC_WORDS = {
    "dia_ly": ["địa lý", "tỉnh", "huyện", "sông", "núi", "đồng bằng", "khí hậu", "quốc gia", "thủ phủ"],
    "lich_su": ["lịch sử", "triều", "chiến tranh", "nhà vua", "thế kỷ", "khởi nghĩa", "đế quốc"],
    "van_hoc": ["văn học", "nhà thơ", "nhà văn", "tiểu thuyết", "tác phẩm", "thơ ca", "truyện"],
    "khoa_hoc": ["khoa học", "vật lý", "hóa học", "sinh học", "nguyên tố", "tế bào", "phân tử", "năng lượng"],
    "toan": ["toán học", "phương trình", "số nguyên", "hình học", "định lý", "đại số", "hàm số"],
}
STUB_RE = re.compile(r"là một loài|là một chi |là một xã|là một thị trấn")
TAIL_RE = re.compile(r"^(Tham khảo|Liên kết ngoài|Chú thích|Xem thêm|Đọc thêm|Ghi chú)\s*$")
# too generic to filter on: they match unrelated text everywhere
ANSWER_STOPLIST = {"chi", "thú"}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s).lower()).strip()


def build_filters(qa_path: Path):
    questions, answers = [], set()
    for line in qa_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        it = json.loads(line)
        questions.append(norm(it["q"]).rstrip("?.").strip())
        if it["type"] == "text":
            for a in it["answers"]:
                a = norm(a)
                if len(a) >= 3 and a not in ANSWER_STOPLIST and not a.isdigit():
                    answers.add(a)
    ans_re = [(a, re.compile(rf"(?<!\w){re.escape(a)}(?!\w)")) for a in sorted(answers)]
    return questions, ans_re


def contaminated(par: str, questions, ans_re):
    p = norm(par)
    for q in questions:
        if q in p:
            return "question"
    for a, rx in ans_re:
        if rx.search(p):
            return f"answer:{a}"
    return None


def topic_score(text: str) -> int:
    t = text.lower()
    return sum(t.count(w) for ws in TOPIC_WORDS.values() for w in ws)


def vi_docs(parquet: Path, rng: random.Random):
    table = pq.read_table(parquet, columns=["title", "text"]).to_pylist()
    rng.shuffle(table)
    for row in table:
        text = row["text"]
        if len(text) < 1500 or STUB_RE.search(text[:400]) or topic_score(text) < 4:
            continue
        pars = []
        for p in text.split("\n"):
            p = p.strip()
            if TAIL_RE.match(p):
                break
            if len(p) >= 80:
                pars.append(p)
        if pars:
            yield row["title"], pars


def en_docs(path: Path, rng: random.Random):
    docs, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if re.match(r"^ = [^=].* = $", line):
            cur = [line.strip(" =")]
            docs.append(cur)
        elif cur is not None and len(line.strip()) >= 80 and not line.strip().startswith("="):
            cur.append(line.strip())
    rng.shuffle(docs)
    for d in docs:
        if len(d) > 1:
            yield d[0], d[1:]


def take(docs, budget, tok, questions, ans_re, stats, lang):
    out, n_tok = [], 0
    for title, pars in docs:
        kept = []
        for p in pars:
            why = contaminated(p, questions, ans_re)
            if why:
                stats["filtered_paragraphs"][lang] += 1
                stats["filtered_by"][why] = stats["filtered_by"].get(why, 0) + 1
                continue
            kept.append(p)
        if not kept:
            continue
        doc = "\n".join(kept)
        n = len(tok(doc)["input_ids"])
        out.append(doc)
        n_tok += n
        stats["docs"][lang] += 1
        if n_tok >= budget:
            break
    stats["tokens"][lang] = n_tok
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vi-parquet", required=True)
    ap.add_argument("--en", default=str(ROOT / "data/wikitext-2-raw/wiki.train.raw"))
    ap.add_argument("--qa", default=str(ROOT / "vi_qa.jsonl"))
    ap.add_argument("--tokenizer", default=str(ROOT.parent / "models/Qwen3-1.7B"))
    ap.add_argument("--vi-tokens", type=int, default=280_000)
    ap.add_argument("--en-tokens", type=int, default=120_000)
    ap.add_argument("--out", default=str(ROOT / "data/calib_vi_en.txt"))
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()

    for p in (args.vi_parquet, args.en):
        assert not any(f in p.lower() for f in FORBIDDEN), f"eval data used as calibration: {p}"

    rng = random.Random(args.seed)
    tok = AutoTokenizer.from_pretrained(args.tokenizer)
    questions, ans_re = build_filters(Path(args.qa))
    stats = {"tokens": {}, "docs": {"vi": 0, "en": 0}, "filtered_paragraphs": {"vi": 0, "en": 0},
             "filtered_by": {}, "answer_patterns": [a for a, _ in ans_re], "seed": args.seed,
             "sources": {"vi": args.vi_parquet, "en": args.en}}

    vi = take(vi_docs(Path(args.vi_parquet), rng), args.vi_tokens, tok, questions, ans_re, stats, "vi")
    en = take(en_docs(Path(args.en), rng), args.en_tokens, tok, questions, ans_re, stats, "en")

    docs = vi + en
    rng.shuffle(docs)
    text = "\n\n".join(docs) + "\n"
    Path(args.out).write_text(text, encoding="utf-8")

    # final check over the whole output
    leaks = sum(1 for p in text.split("\n") if contaminated(p, questions, ans_re))
    stats["leaks_after_filter"] = leaks
    stats["tokens"]["total"] = len(tok(text)["input_ids"])
    (Path(args.out).parent / "calib_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: stats[k] for k in ("tokens", "docs", "filtered_paragraphs", "leaks_after_filter")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
