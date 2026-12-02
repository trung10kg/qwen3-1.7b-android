load_backend: loaded RPC backend from D:\test_qwen3\tools\llama-bin\ggml-rpc.dll
load_backend: loaded CPU backend from D:\test_qwen3\tools\llama-bin\ggml-cpu-icelake.dll
| model                          |       size |     params | backend    | threads |            test |                  t/s |
| ------------------------------ | ---------: | ---------: | ---------- | ------: | --------------: | -------------------: |
| qwen3 1.7B F16                 |   3.78 GiB |     2.03 B | CPU        |       8 |           pp512 |        144.62 ± 2.08 |
| qwen3 1.7B F16                 |   3.78 GiB |     2.03 B | CPU        |       8 |           tg128 |          8.74 ± 0.07 |
| qwen3 1.7B Q8_0                |   2.01 GiB |     2.03 B | CPU        |       8 |           pp512 |        123.53 ± 0.73 |
| qwen3 1.7B Q8_0                |   2.01 GiB |     2.03 B | CPU        |       8 |           tg128 |         16.22 ± 0.06 |
| qwen3 1.7B Q4_K - Medium       |   1.19 GiB |     2.03 B | CPU        |       8 |           pp512 |        275.45 ± 1.69 |
| qwen3 1.7B Q4_K - Medium       |   1.19 GiB |     2.03 B | CPU        |       8 |           tg128 |         26.28 ± 0.14 |

build: e300919cc (12631)
