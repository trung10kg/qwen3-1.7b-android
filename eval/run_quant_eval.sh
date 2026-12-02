#!/usr/bin/env bash
# Step 4: evaluate new quants one at a time with the same settings as the old run.
# Usage (from D:/test_qwen3): bash eval/run_quant_eval.sh
set -u
cd /d/test_qwen3
B=./tools/llama-bin
R=eval/results
declare -A MODELS=(
  [Q4_K_M-imat]=models/Qwen3-1.7B-Q4_K_M-imat.gguf
  [Q4_K_M-imat-q8emb]=models/Qwen3-1.7B-Q4_K_M-imat-q8emb.gguf
  [Q5_K_M-imat]=models/Qwen3-1.7B-Q5_K_M-imat.gguf
  [UD-Q4_K_XL]=models/unsloth/Qwen3-1.7B-UD-Q4_K_XL.gguf
)
ORDER="Q4_K_M-imat Q4_K_M-imat-q8emb Q5_K_M-imat UD-Q4_K_XL"

for t in $ORDER; do
  m=${MODELS[$t]}
  echo "== $t: kld"
  $B/llama-perplexity.exe -m "$m" -c 512 --chunks 50 -t 8 \
    --kl-divergence-base eval/kld_base_f16.bin --kl-divergence > "$R/kld_$t.log" 2>&1
  echo "   exit $?"
  echo "== $t: vi_qa"
  python -I -X utf8 eval/run_vi_qa.py "D:/test_qwen3/$m" "$t" 2>&1 | tail -1
  echo "== $t: bench"
  $B/llama-bench.exe -m "$m" -p 512 -n 128 -t 8 -r 3 > "$R/bench_laptop_$t.md" 2>&1
  grep -E '^\| qwen3' "$R/bench_laptop_$t.md"
done

for t in $ORDER; do
  m=${MODELS[$t]}
  $B/llama-perplexity.exe -m "$m" -f eval/data/hellaswag_val_full.txt --hellaswag --hellaswag-tasks 400 -c 512 -b 512 -t 8 > "$R/hellaswag_$t.log" 2>&1
  echo "hellaswag $t: $(grep -E '^400\s' "$R/hellaswag_$t.log" | tail -1)"
done
