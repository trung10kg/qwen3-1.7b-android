"""Run the Vietnamese QA set against one GGUF model via llama-server and score it.

Usage: python run_vi_qa.py <model.gguf> <label>
Writes results/vi_qa_<label>.jsonl and prints a per-category summary.
"""
import json
import re
import subprocess
import sys
import time
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SERVER = ROOT.parent / "tools" / "llama-bin" / "llama-server.exe"
PORT = 8091
SYSTEM = "Trả lời ngắn gọn bằng tiếng Việt. Chỉ ghi đáp án cuối cùng, không giải thích."
NUM_RE = re.compile(r"\d+(?:[.,]\d{3})*(?:[.,]\d+)?")


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFC", s).lower()
    s = re.sub(r"[^\w\s₂]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def numbers(s: str) -> set[str]:
    out = set()
    for m in NUM_RE.findall(s):
        if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", m):
            m = re.sub(r"[.,]", "", m)  # thousands separators
        out.add(m.replace(",", "."))
    return out


def is_correct(item: dict, answer: str) -> bool:
    if item["type"] == "number":
        got = numbers(answer) - numbers(item["q"])
        return any(a in got for a in item["answers"])
    text = f" {norm_text(answer)} "
    return any(f" {norm_text(a)} " in text for a in item["answers"])


def post(path: str, body: dict) -> dict:
    req = urllib.request.Request(
        f"http://127.0.0.1:{PORT}{path}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def wait_ready(proc: subprocess.Popen) -> None:
    for _ in range(300):
        if proc.poll() is not None:
            raise RuntimeError(f"llama-server exited with {proc.returncode}")
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/health", timeout=2) as r:
                if r.status == 200:
                    return
        except Exception:
            pass
        time.sleep(1)
    raise TimeoutError("llama-server not ready")


def main() -> None:
    model, label = sys.argv[1], sys.argv[2]
    items = [json.loads(l) for l in (ROOT / "vi_qa.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    out_path = ROOT / "results" / f"vi_qa_{label}.jsonl"
    out_path.parent.mkdir(exist_ok=True)

    proc = subprocess.Popen(
        [str(SERVER), "-m", model, "-t", "8", "-c", "2048", "-np", "1", "--port", str(PORT)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        wait_ready(proc)
        results = []
        for it in items:
            t0 = time.time()
            r = post("/v1/chat/completions", {
                "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": it["q"]}],
                "temperature": 0, "max_tokens": 96, "seed": 0,
                "chat_template_kwargs": {"enable_thinking": False},
            })
            ans = r["choices"][0]["message"].get("content") or ""
            ans = re.sub(r"<think>.*?</think>", "", ans, flags=re.S).strip()
            results.append({**it, "response": ans, "correct": is_correct(it, ans), "sec": round(time.time() - t0, 2)})
    finally:
        proc.terminate()
        proc.wait(timeout=30)

    with out_path.open("w", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    cats = {}
    for r in results:
        c = cats.setdefault(r["cat"], [0, 0])
        c[0] += r["correct"]
        c[1] += 1
    total = sum(r["correct"] for r in results)
    print(json.dumps({"label": label, "total": f"{total}/{len(results)}",
                      **{k: f"{v[0]}/{v[1]}" for k, v in cats.items()}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
