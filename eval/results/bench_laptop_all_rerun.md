load_backend: loaded RPC backend from D:\test_qwen3\tools\llama-bin\ggml-rpc.dll
load_backend: loaded CPU backend from D:\test_qwen3\tools\llama-bin\ggml-cpu-icelake.dll
| model                          |       size |     params | backend    | threads |            test |                  t/s |
| ------------------------------ | ---------: | ---------: | ---------- | ------: | --------------: | -------------------: |
| qwen3 1.7B F16                 |   3.78 GiB |     2.03 B | CPU        |       8 |           pp512 |        143.12 ± 6.36 |
| qwen3 1.7B F16                 |   3.78 GiB |     2.03 B | CPU        |       8 |           tg128 |          9.41 ± 0.19 |
| qwen3 1.7B Q8_0                |   2.01 GiB |     2.03 B | CPU        |       8 |           pp512 |        128.73 ± 1.97 |
| qwen3 1.7B Q8_0                |   2.01 GiB |     2.03 B | CPU        |       8 |           tg128 |         17.78 ± 0.57 |
| qwen3 1.7B Q4_K - Medium       |   1.19 GiB |     2.03 B | CPU        |       8 |           pp512 |        269.27 ± 5.37 |
| qwen3 1.7B Q4_K - Medium       |   1.19 GiB |     2.03 B | CPU        |       8 |           tg128 |         26.82 ± 2.98 |
| qwen3 1.7B Q4_K - Medium       |   1.19 GiB |     2.03 B | CPU        |       8 |           pp512 |        293.16 ± 2.08 |
| qwen3 1.7B Q4_K - Medium       |   1.19 GiB |     2.03 B | CPU        |       8 |           tg128 |         28.31 ± 1.18 |
| qwen3 1.7B Q4_K - Medium       |   1.40 GiB |     2.03 B | CPU        |       8 |           pp512 |       323.39 ± 10.82 |
| qwen3 1.7B Q4_K - Medium       |   1.40 GiB |     2.03 B | CPU        |       8 |           tg128 |         28.12 ± 0.37 |
| qwen3 1.7B Q5_K - Medium       |   1.37 GiB |     2.03 B | CPU        |       8 |           pp512 |        402.72 ± 6.33 |
| qwen3 1.7B Q5_K - Medium       |   1.37 GiB |     2.03 B | CPU        |       8 |           tg128 |         26.88 ± 0.13 |
| qwen3 1.7B Q4_K - Medium       |   1.05 GiB |     1.72 B | CPU        |       8 |           pp512 |        356.46 ± 1.25 |
| qwen3 1.7B Q4_K - Medium       |   1.05 GiB |     1.72 B | CPU        |       8 |           tg128 |         29.51 ± 0.35 |

build: e300919cc (12631)
