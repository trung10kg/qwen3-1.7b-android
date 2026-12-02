load_backend: loaded RPC backend from D:\test_qwen3\tools\llama-bin\ggml-rpc.dll
load_backend: loaded CPU backend from D:\test_qwen3\tools\llama-bin\ggml-cpu-icelake.dll
| model                          |       size |     params | backend    | threads |            test |                  t/s |
| ------------------------------ | ---------: | ---------: | ---------- | ------: | --------------: | -------------------: |
| qwen3 1.7B Q4_K - Medium       |   1.05 GiB |     1.72 B | CPU        |       8 |           pp512 |        327.88 ± 4.01 |
| qwen3 1.7B Q4_K - Medium       |   1.05 GiB |     1.72 B | CPU        |       8 |           tg128 |         28.73 ± 0.70 |

build: e300919cc (12631)
