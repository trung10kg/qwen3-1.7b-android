# Qwen Offline: chạy Qwen3-1.7B trên điện thoại Android, không cần Internet

Dự án này lượng tử hóa model [Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) xuống còn khoảng 1,2–1,4 GB (định dạng GGUF), rồi chạy nó trong app chat Android dựng trên [llama.cpp](https://github.com/ggml-org/llama.cpp). Sau khi nạp model, app chạy hoàn toàn offline, mọi xử lý đều nằm trên máy.

Thiết bị đã thử: Samsung Galaxy A17 (Helio G99, 8 GB RAM, Android 16).

## Tải về

APK mới nhất nằm ở [Releases v1.1](https://github.com/trung10kg/qwen3-1.7b-android/releases/tag/v1.1), file model nằm ở [Releases v1.0](https://github.com/trung10kg/qwen3-1.7b-android/releases/tag/v1.0):

| File | Dung lượng | Dùng khi nào |
|---|---|---|
| [`QwenOffline-v1.1.apk`](https://github.com/trung10kg/qwen3-1.7b-android/releases/download/v1.1/QwenOffline-v1.1.apk) | 121 MiB | App chat, có chế độ làm slide |
| [`Qwen3-1.7B-Q5_K_M-imat.gguf`](https://github.com/trung10kg/qwen3-1.7b-android/releases/download/v1.0/Qwen3-1.7B-Q5_K_M-imat.gguf) | 1404 MiB | **Khuyên dùng.** Gần bản gốc nhất trong các bản 4–5 bit |
| [`Qwen3-1.7B-Q4_K_M-imat.gguf`](https://github.com/trung10kg/qwen3-1.7b-android/releases/download/v1.0/Qwen3-1.7B-Q4_K_M-imat.gguf) | 1223 MiB | Máy ít RAM hoặc ít bộ nhớ trống hơn |

Chỉ cần tải APK và **một** file model.

## Yêu cầu điện thoại

- Android 13 trở lên.
- Khoảng 3 GB RAM trống khi chạy.
- Khoảng 3 GB bộ nhớ trống: app chép file model vào bộ nhớ riêng của nó, nên lúc nạp lần đầu cần chỗ cho cả bản gốc lẫn bản chép. Sau đó có thể xóa file gốc.

## Cách 1: chép APK và model sang điện thoại (không cần máy tính biết lập trình)

1. **Chép file.** Cắm điện thoại vào máy tính bằng cáp USB, chọn chế độ *Truyền tệp* trên điện thoại. Chép `QwenOffline-v1.1.apk` và file `.gguf` vào thư mục `Download` của điện thoại. (Cũng có thể tải thẳng hai file trên điện thoại từ trang Releases.)
2. **Cài APK.** Trên điện thoại, mở app *Tệp của bạn* (My Files), vào `Download`, chạm vào `QwenOffline-v1.1.apk`.
   - Nếu máy hỏi, cho phép app quản lý tệp *Cài đặt ứng dụng không rõ nguồn gốc*.
   - Google Play Protect có thể cảnh báo vì app không qua Play Store. Chọn *Thêm chi tiết* rồi *Vẫn cài đặt*.
3. **Nạp model.** Mở app **Qwen Offline**, bấm **Chọn model**, chọn file `.gguf` trong `Download`. App hiện "Đang chép model… x%", rồi "Đang nạp model…". Khi thanh trên cùng hiện tên model kèm "· offline" là xong.
4. Lúc này có thể xóa file `.gguf` trong `Download` để lấy lại bộ nhớ. Lần mở app sau, model tự nạp lại.

## Cách 2: cài bằng ADB (cho lập trình viên)

Bật *Gỡ lỗi USB* trong *Tùy chọn nhà phát triển*, cắm cáp, rồi chạy:

```bash
adb install -r QwenOffline-v1.1.apk
adb push Qwen3-1.7B-Q5_K_M-imat.gguf /sdcard/Download/
```

Sau đó làm tiếp bước 3 ở trên.

## Demo

- **Hỏi đáp tiếng Việt.** Màn hình trống có 4 gợi ý, ví dụ "Giải thích lượng tử hóa model AI một cách dễ hiểu" hay "Tóm tắt ngắn về Truyện Kiều". Chạm vào một gợi ý để gửi luôn.
- **Chế độ suy nghĩ.** Nút **Suy nghĩ** bật chế độ thinking của Qwen3: model suy luận trước rồi mới trả lời. Phần suy luận hiện trong khối thu gọn "Đã suy nghĩ", chạm để xem. Tắt đi để trả lời nhanh hơn.
- Trong lúc model đang viết, nút gửi chuyển thành **Dừng**. Biểu tượng ở góc trên mở **cuộc trò chuyện mới**. Mỗi câu trả lời có nút **Sao chép**.
- **Thử offline:** bật chế độ máy bay, app vẫn trả lời bình thường.

### Làm slide từ nội dung có sẵn (từ v1.1)

1. Bấm nút **Slide** cạnh nút **Suy nghĩ**, rồi dán nội dung cần trình bày (kế hoạch, báo cáo, ghi chú...). Muốn cố định số slide thì ghi thêm, ví dụ "Làm 5 slide.".
2. App gói nội dung vào một prompt cố định, yêu cầu model chỉ dùng thông tin có sẵn và giữ nguyên số liệu. Kết quả hiện thành các thẻ slide.
3. Con số nào trên slide không có trong nội dung gốc sẽ được tô vàng để bạn soát lại.
4. Bấm **Xuất PPTX**: file được lưu vào `Download/QwenSlides/`, mở được bằng PowerPoint, Google Slides hay WPS.

Lưu ý:
- Chế độ Slide luôn tắt Suy nghĩ. Khi thử, bật Suy nghĩ chậm hơn 2–4 lần mà vẫn bịa số liệu.
- Model vẫn có thể hiểu sai ý mà không đổi con số, ví dụ ghi "3 ngày/tháng" thay vì "3 ngày mỗi tuần". Hãy đọc lại slide trước khi dùng.
- Model xuất markdown (`#`, `##`, `-`) thay vì JSON. Khi thử, model 1.7B chỉ viết JSON lồng nhau hợp lệ 3/8 lần, còn markdown đọc được 8/8 lần.

## Các bản lượng tử hóa đã so sánh

Đo trên laptop i7-11800H, 8 luồng CPU. Mọi chỉ số đều so với bản gốc F16. KLD (KL-divergence) đo xem bản nén lệch khỏi bản gốc bao nhiêu, càng thấp càng tốt. "Tiếng Việt" là số câu đúng trên bộ 40 câu hỏi tự xây.

| Bản | File (MiB) | PPL so với F16 | KLD TB | KLD 99% | Cùng token | Tiếng Việt | Sinh chữ (t/s) |
|---|---|---|---|---|---|---|---|
| F16 (gốc) | 3881 | 1,000 | 0 | 0 | 100% | 28/40 | 9,4 |
| Q8_0 | 2065 | 1,020 | 0,003 | 0,029 | 97,6% | 27/40 | 17,8 |
| Q4_K_M (không imatrix) | 1223 | 1,120 | 0,111 | 1,113 | 86,8% | 23/40 | 26,8 |
| Q4_K_M-imat | 1223 | 1,039 | 0,060 | 0,629 | 89,9% | 30/40 | 28,3 |
| **Q5_K_M-imat** | **1404** | **1,029** | **0,026** | **0,257** | **93,0%** | 27/40 | 26,9 |
| UD-Q4_K_XL (Unsloth) | 1081 | 1,018 | 0,054 | 0,591 | 90,5% | 26/40 | 29,5 |

- imatrix tính trên dữ liệu khoảng 70% tiếng Việt và 30% tiếng Anh. Ở cùng dung lượng, nó giảm độ lệch của Q4_K_M gần một nửa.
- Bộ tiếng Việt chỉ có 40 câu, nên chênh 2–3 câu nằm trong mức nhiễu. KLD là chỉ số đáng tin hơn để chọn bản.
- Tốc độ trên điện thoại chưa được đo một cách hệ thống. Trên A17, bản Q4_K_M nạp trong khoảng 10 giây và dùng khoảng 2,1 GB RAM.

Chi tiết đầy đủ ở [eval/results/quant_improve.md](eval/results/quant_improve.md).

## Cấu trúc repo

```
llama.cpp/            submodule -> fork llama.cpp, nhánh qwen3-android-app
  examples/llama.android/   mã nguồn app Qwen Offline
eval/
  make_calib.py       tạo dữ liệu calibration Việt + Anh cho imatrix
  imatrix_vi_en.gguf  imatrix dùng để lượng tử hóa
  run_vi_qa.py, vi_qa.jsonl   bộ 40 câu hỏi tiếng Việt và script chấm
  run_quant_eval.sh   đo KLD, tiếng Việt, tốc độ, HellaSwag
  data/               dữ liệu calibration đã tạo (nguồn tải lại theo hướng dẫn dưới)
  results/            log và bảng kết quả
```

## Tự lượng tử hóa lại

Cần Python 3.12, `huggingface_hub`, `transformers`, `pyarrow` và bản llama.cpp dựng sẵn cho máy bạn ([llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases)), giải nén vào `tools/llama-bin`. Các lệnh dưới chạy từ thư mục gốc repo, trên Git Bash.

```bash
git clone --recursive https://github.com/trung10kg/qwen3-1.7b-android.git
cd qwen3-1.7b-android
B=./tools/llama-bin
M=models/Qwen3-1.7B

# 1. tải model gốc và chuyển sang GGUF F16
hf download Qwen/Qwen3-1.7B --local-dir $M
pip install -r llama.cpp/requirements/requirements-convert_hf_to_gguf.txt
python llama.cpp/convert_hf_to_gguf.py $M --outtype f16 --outfile $M-F16.gguf

# 2. (tùy chọn) tạo lại dữ liệu calibration; repo đã có sẵn eval/data/calib_vi_en.txt
python -c "from huggingface_hub import hf_hub_download; hf_hub_download('wikimedia/wikipedia', '20231101.vi/train-00001-of-00004.parquet', repo_type='dataset', local_dir='eval/data/viwiki')"
python -I -X utf8 eval/make_calib.py --vi-parquet eval/data/viwiki/20231101.vi/train-00001-of-00004.parquet

# 3. (tùy chọn) tính lại imatrix; repo đã có sẵn eval/imatrix_vi_en.gguf
$B/llama-imatrix -m $M-F16.gguf -f eval/data/calib_vi_en.txt -o eval/imatrix_vi_en.gguf -c 512 -t 8

# 4. lượng tử hóa
$B/llama-quantize --imatrix eval/imatrix_vi_en.gguf $M-F16.gguf $M-Q5_K_M-imat.gguf Q5_K_M
$B/llama-quantize --imatrix eval/imatrix_vi_en.gguf $M-F16.gguf $M-Q4_K_M-imat.gguf Q4_K_M

# 5. thử nhanh trên máy tính trước khi chép sang điện thoại
$B/llama-cli -m $M-Q5_K_M-imat.gguf -st -p "Thủ đô của Việt Nam là gì? /no_think"
```

Để chạy lại phần đo, [eval/run_quant_eval.sh](eval/run_quant_eval.sh) còn cần `wikitext-2-raw` và `hellaswag_val_full.txt` trong `eval/data/` (xem [scripts/get-wikitext-2.sh](llama.cpp/scripts/get-wikitext-2.sh) và [scripts/get-hellaswag.sh](llama.cpp/scripts/get-hellaswag.sh) trong llama.cpp). Script viết theo đường dẫn `/d/test_qwen3`, nên cần sửa dòng `cd` cho đúng máy bạn.

## Tự build APK

Cần Android Studio (hoặc JDK 17 + Android SDK, NDK, CMake).

```bash
cd llama.cpp/examples/llama.android
./gradlew assembleDebug
```

APK nằm ở `app/build/outputs/apk/debug/app-debug.apk`. Hãy dùng file ở đây. File cùng tên trong `app/build/intermediates/apk/debug/`, sinh ra khi bấm **Run** trong Android Studio, có cờ `testOnly`. Chép file đó sang điện thoại và chạm để cài sẽ báo "Ứng dụng chưa được cài đặt". Nó chỉ cài được bằng `adb install -t`.

## Giấy phép

- Model Qwen3-1.7B: Apache 2.0 ([Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B)). Các file GGUF trong Releases là bản lượng tử hóa của model này.
- llama.cpp và app mẫu llama.android: MIT.
- Dữ liệu calibration lấy từ Wikipedia tiếng Việt và WikiText-2: CC BY-SA.
