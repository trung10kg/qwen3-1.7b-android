load_backend: loaded RPC backend from D:\test_qwen3\tools\llama-bin\ggml-rpc.dll
load_backend: loaded CPU backend from D:\test_qwen3\tools\llama-bin\ggml-cpu-icelake.dll
| model                          |       size |     params | backend    | threads |            test |                  t/s |
| ------------------------------ | ---------: | ---------: | ---------- | ------: | --------------: | -------------------: |
| qwen3 1.7B Q5_K - Medium       |   1.37 GiB |     2.03 B | CPU        |       8 |           pp512 |        378.41 ± 2.25 |
| qwen3 1.7B Q5_K - Medium       |   1.37 GiB |     2.03 B | CPU        |       8 |           tg128 |         25.76 ± 0.36 |

build: e300919cc (12631)
