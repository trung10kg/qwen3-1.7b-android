# Cải thiện bản lượng tử hóa Qwen3-1.7B cho Galaxy A17

Ngày chạy: 22–23/11/2026. Máy đo: laptop i7-11800H, 16 GB RAM, Windows 11, llama.cpp prebuilt b12631, 8 luồng CPU.

**Kết luận ngắn:** imatrix giảm độ lệch của Q4_K_M gần một nửa mà không tăng dung lượng. Bản nên dùng trên A17 là **Q5_K_M-imat**: KLD 99% thấp nhất trong các bản 4–5 bit (0,257, so với 1,113 của Q4_K_M cũ), file 1404 MiB (+15%), RAM ước tính 2,7 GB.

## 1. Bảng tổng hợp

Dung lượng là kích thước file. Mọi chỉ số KLD/PPL đo so với logit F16 trên 50 đoạn × 512 token của wiki.test.raw. Tốc độ lấy từ lần đo chung `bench_laptop_all_rerun.md` (xem mục 7).

| Bản | File (MiB) | PPL ratio | KLD TB | KLD 99% | KLD max | Cùng token | RMS Δp | Tiếng Việt | tg128 (t/s) | pp512 (t/s) |
|---|---|---|---|---|---|---|---|---|---|---|
| F16 (gốc) | 3881 | 1,000 | 0 | 0 | 0 | 100% | 0 | 28/40 | 9,4 | 143 |
| Q8_0 | 2065 | 1,020 | 0,0031 | 0,029 | 0,25 | 97,57% | 1,63% | 27/40 | 17,8 | 129 |
| Q4_K_M cũ | 1223 | 1,120 | 0,111 | 1,113 | 14,01 | 86,75% | 9,23% | 23/40 | 26,8 | 269 |
| Q4_K_M-imat | 1223 | 1,039 | 0,060 | 0,629 | 7,32 | 89,93% | 7,35% | 30/40 | 28,3 | 293 |
| Q4_K_M-imat-q8emb | 1443 | 1,043 | 0,060 | 0,638 | 9,73 | 89,92% | 7,21% | 29/40 | 28,1 | 323 |
| **Q5_K_M-imat** | **1404** | **1,029** | **0,026** | **0,257** | **2,39** | **92,96%** | **4,87%** | 27/40 | 26,9 | 403 |
| UD-Q4_K_XL (Unsloth) | 1081 | 1,018 | 0,054 | 0,591 | 5,87 | 90,52% | 6,86% | 26/40 | 29,5 | 356 |

HellaSwag 400 câu: F16 59,25%, Q8_0 58,25%, Q4_K_M cũ 58,25%, Q4_K_M-imat 58,50%, q8emb 58,00%, Q5_K_M-imat 58,25%, UD-Q4_K_XL 57,25%. Khoảng tin cậy 95% rộng khoảng ±4,8 điểm, nên HellaSwag không phân biệt được các bản.

So với Q4_K_M cũ, Q4_K_M-imat cùng dung lượng giảm KLD trung bình 46%, KLD 99% 44%, KLD max 48%, và tăng tỉ lệ cùng token thêm 3,2 điểm.

## 2. RAM cần khi chạy trên A17

Ước tính = file model + KV cache 896 MiB (n_ctx 8192, f16, 28 lớp, như log app) + compute buffer khoảng 330 MiB (như log app) + khoảng 150 MiB cho app. Đây là cận trên: app thật với Q4_K_M cũ đo được Native Heap khoảng 2,05 GiB.

| Bản | RAM ước tính | So với khoảng 4 GB trống |
|---|---|---|
| F16 | khoảng 5,1 GiB | Không vừa |
| Q8_0 | khoảng 3,4 GiB | Vừa, sát giới hạn |
| Q4_K_M cũ / Q4_K_M-imat | khoảng 2,5 GiB | Vừa |
| Q4_K_M-imat-q8emb | khoảng 2,7 GiB | Vừa |
| Q5_K_M-imat | khoảng 2,7 GiB | Vừa |
| UD-Q4_K_XL | khoảng 2,4 GiB | Vừa |

## 3. Câu tiếng Việt khác với Q4_K_M cũ

| Bản | Câu được sửa (cũ sai, mới đúng) | Câu sai thêm (cũ đúng, mới sai) |
|---|---|---|
| Q4_K_M-imat | #5 Nguyễn Du, #8 châu Á, #14 Nitơ, #18 Portuguese, #23 15 quả táo, #28 150000, #29 7 + 8 × 2 = 23, #37 tháng 2 | #1 "Hanoi" thành "thành phố Hồ Chí Minh" |
| Q4_K_M-imat-q8emb | #5, #8, #14, #18, #28, #29, #37 | #1 "Hanoi" thành "thành phố Hồ Chí Minh" |
| Q5_K_M-imat | #5, #14, #18, #28 | Không có |
| UD-Q4_K_XL | #5, #14, #18, #28 | #26 2^10: "1024" thành "20" |

Kiểm định McNemar exact (cặp câu):

| Bản | So với F16 (chỉ F16 đúng / chỉ bản này đúng, p) | So với Q4_K_M cũ (chỉ cũ đúng / chỉ mới đúng, p) |
|---|---|---|
| Q4_K_M-imat | 1 / 3, p = 0,625 | 1 / 8, p = 0,039 |
| Q4_K_M-imat-q8emb | 1 / 2, p = 1,0 | 1 / 7, p = 0,070 |
| Q5_K_M-imat | 1 / 0, p = 1,0 | 0 / 4, p = 0,125 |
| UD-Q4_K_XL | 2 / 0, p = 0,5 | 1 / 4, p = 0,375 |
| Q8_0 | 1 / 0, p = 1,0 | 1 / 5, p = 0,219 |

Q4_K_M-imat đạt 30/40, cao hơn cả F16 (28/40). Điều này cho thấy bộ 40 câu nhiễu: lượng tử hóa đổi đáp án theo cả hai chiều. Không nên dùng điểm tiếng Việt để xếp hạng các bản gần nhau.

## 4. Kết luận và khuyến nghị cho A17

Xếp theo KLD 99% và KLD max (thấp là tốt):

1. **Q5_K_M-imat:** KLD 99% 0,257, max 2,39. Tốt nhất trong các bản 4–5 bit, file 1404 MiB (+15%), RAM khoảng 2,7 GiB. **Khuyến nghị dùng trên A17.**
2. UD-Q4_K_XL: KLD 99% 0,591, max 5,87, file nhỏ nhất (1081 MiB). Chọn nếu cần nhỏ và nhanh nhất.
3. Q4_K_M-imat: KLD 99% 0,629, max 7,32, cùng dung lượng với bản cũ. Là cải thiện tự làm tốt nhất ở cùng kích thước.
4. Q4_K_M-imat-q8emb: không hơn Q4_K_M-imat (KLD max còn kém hơn: 9,73 so với 7,32) mà nặng hơn 18%. **Không nên dùng.**
5. Q4_K_M cũ: kém nhất. Nên thay.

Về tốc độ: trên laptop các bản 4–5 bit sinh chữ gần như nhau (26,8–29,5 t/s), trong mức nhiễu khoảng ±10%. Trên điện thoại, sinh chữ bị giới hạn bởi băng thông RAM nhiều hơn, nên Q5_K_M-imat có thể chậm hơn Q4 khoảng tỉ lệ dung lượng (khoảng 15%). Đây là ước tính, chưa đo trên A17.

Vì sao q8emb không giúp: Q4_K_M vốn đã để lớp đầu ra ở Q6_K, nên nâng lên Q8_0 thêm rất ít. Embedding đầu vào chỉ là phép tra bảng, nên lượng tử hóa nó ít ảnh hưởng tới đầu ra.

Vì sao UD-Q4_K_XL nhỏ hơn: checkpoint Qwen lưu `lm_head.weight` là bản sao y hệt `token_embd.weight` (`tie_word_embeddings: true`; đã kiểm tra 2 triệu phần tử ngẫu nhiên đều trùng). `convert_hf_to_gguf.py` giữ cả hai, Unsloth bỏ bản sao. Bỏ bản sao trong các bản của ta có thể bớt khoảng 175–245 MiB; `llama-quantize` không có cờ để bỏ tensor, nên chưa thử.

## 5. Dữ liệu calibration

- File: `eval/data/calib_vi_en.txt`, tạo bằng `eval/make_calib.py` (seed 0). Thống kê trong `eval/data/calib_stats.json`.
- Tổng 413.044 token (tokenizer Qwen3): tiếng Việt 283.829 token (68,7%, 161 bài), tiếng Anh 129.203 token (31,3%, 30 bài).
- Nguồn tiếng Việt: `wikimedia/wikipedia`, config `20231101.vi`, shard `train-00001-of-00004.parquet`. Lọc bài dài trên 1500 ký tự, bỏ bài sơ khai do bot tạo ("là một loài", "là một xã"...), chọn bài có ít nhất 4 lần xuất hiện từ khóa chủ đề (địa lý, lịch sử, văn học, khoa học, toán). Lọc theo từ khóa nên vẫn lọt một số bài âm nhạc, thể thao, phim.
- Nguồn tiếng Anh: `wiki.train.raw` của WikiText-2. Không dùng `wiki.test.raw`, `vi_qa.jsonl` hay HellaSwag làm dữ liệu (script assert điều này).
- Lọc rò rỉ: bỏ **313 đoạn** (220 tiếng Việt, 93 tiếng Anh) chứa nguyên văn câu hỏi hoặc đáp án chữ của `vi_qa.jsonl`. Nhiều nhất: "hà nội" 54, "portuguese" 49, "tháng 2" 41, "hồ chí minh" 41. Không lọc theo đáp án là số ("100", "1945") hay đáp án quá ngắn, chung chung ("chi", "thú", "hg", "n2"), vì sẽ xóa gần hết văn bản mà không chống rò rỉ được. Kiểm tra lại toàn file sau lọc: 0 đoạn khớp.

## 6. Hạn chế

- **Chỉ đo trên laptop.** Chất lượng đầu ra trên A17 sẽ giống vì cùng file model; tốc độ thì chưa đo trên điện thoại.
- **Mẫu nhỏ:** 40 câu tiếng Việt, 400 câu HellaSwag, 50 đoạn WikiText-2 (tiếng Anh). KLD chưa đo trên văn bản tiếng Việt.
- **Chấm tự động** bằng so khớp cụm từ/số. Ví dụ "Tiếng Portuguese." được tính đúng cho câu #18; "Hanoi" đã được thêm vào đáp án ở lần trước.
- **Chỉ chế độ trả lời thẳng.** `run_vi_qa.py` tắt suy nghĩ bằng `chat_template_kwargs: {enable_thinking: false}` (tương đương `/no_think`); chế độ suy nghĩ không được đánh giá.
- **UD-Q4_K_XL** được Unsloth hiệu chỉnh bằng dữ liệu của họ (không rõ thành phần), nên không so sánh hoàn toàn công bằng về calibration.
- **Nhiễu tốc độ khoảng ±10%** trên laptop (Q4_K_M cũ và Q4_K_M-imat cùng loại, dung lượng mà pp512 chênh 9%).

## 7. Sự cố và cách xử lý

| Sự cố | Cách xử lý |
|---|---|
| Lần đo tốc độ đầu (`bench_laptop_<bản>.md`) chạy song song với lệnh quét dung lượng ổ C (`du`) | Dừng `du`, đo lại cả 7 bản trong một lượt: `bench_laptop_all_rerun.md`. Bảng mục 1 dùng lần đo lại. File cũ giữ nguyên. |
| Ổ C còn 0,7 GB trống do `pagefile.sys` phình tới 15,6 GB khi chạy F16 | Người dùng đồng ý xóa pip cache (166,9 MB) và file tạm cũ (7 MB). Pagefile tự co lại sau khi tiến trình F16 kết thúc; ổ C còn 6,8 GB. |
| Không có lỗi nào trong imatrix, quantize, KLD, QA, HellaSwag | Tất cả exit code 0. |

Không sửa `run_vi_qa.py`, `vi_qa.jsonl` hay file kết quả cũ. Không xóa model hay `kld_base_f16.bin`.

## 8. Lệnh đã chạy

Chạy từ `D:\test_qwen3`, `B=./tools/llama-bin`, `M=models/Qwen3-1.7B`.

```
# dữ liệu calibration
python -c "from huggingface_hub import hf_hub_download; hf_hub_download('wikimedia/wikipedia', '20231101.vi/train-00001-of-00004.parquet', repo_type='dataset', local_dir='eval/data/viwiki')"
python -I -X utf8 eval/make_calib.py --vi-parquet eval/data/viwiki/20231101.vi/train-00001-of-00004.parquet

# imatrix
$B/llama-imatrix.exe -m $M-F16.gguf -f eval/data/calib_vi_en.txt -o eval/imatrix_vi_en.gguf -c 512 -t 8

# lượng tử hóa
$B/llama-quantize.exe --imatrix eval/imatrix_vi_en.gguf $M-F16.gguf $M-Q4_K_M-imat.gguf Q4_K_M
$B/llama-quantize.exe --imatrix eval/imatrix_vi_en.gguf --token-embedding-type q8_0 --output-tensor-type q8_0 $M-F16.gguf $M-Q4_K_M-imat-q8emb.gguf Q4_K_M
$B/llama-quantize.exe --imatrix eval/imatrix_vi_en.gguf $M-F16.gguf $M-Q5_K_M-imat.gguf Q5_K_M

# bản Unsloth
python -c "from huggingface_hub import hf_hub_download; hf_hub_download('unsloth/Qwen3-1.7B-GGUF', 'Qwen3-1.7B-UD-Q4_K_XL.gguf', revision='d7f544eead698dbd1f15126ef60b45a1e1933222', local_dir='models/unsloth')"

# đo (KLD, tiếng Việt, tốc độ, HellaSwag cho từng bản)
bash eval/run_quant_eval.sh

# đo lại tốc độ chung
$B/llama-bench.exe -m $M-F16.gguf -m $M-Q8_0.gguf -m $M-Q4_K_M.gguf -m $M-Q4_K_M-imat.gguf -m $M-Q4_K_M-imat-q8emb.gguf -m $M-Q5_K_M-imat.gguf -m models/unsloth/Qwen3-1.7B-UD-Q4_K_XL.gguf -p 512 -n 128 -t 8 -r 3
```

File kết quả mới trong `eval/results/`: `imatrix_vi_en.log`, `quant_<bản>.log`, `kld_<bản>.log`, `vi_qa_<bản>.jsonl`, `bench_laptop_<bản>.md`, `bench_laptop_all_rerun.md`, `hellaswag_<bản>.log`.
