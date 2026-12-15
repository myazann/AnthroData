# Coding the interviews with an open-weight model on 2 x RTX 3090 or 4090

Written 2026-12-15. Sources read that day: the Hugging Face model cards of `Qwen/Qwen4-35B-A3B` and
`unsloth/Qwen4-35B-A3B-GGUF` (with its `engram/README.md` and file sizes), the vLLM recipe
(recipes.vllm.ai/Qwen/Qwen4-35B-A3B) and the SGLang cookbook page for the same model. Engine flags change
quickly; check each command against `--help` of the build you install.

## How the pieces fit

`./tai annotate` talks to any OpenAI-compatible chat server (`--backend openai`). The server holds the
model; the client sends one request per interview and codebook, with the codebook as the system message
and the output constrained to the codebook's JSON schema (`response_format`). `--base-url` takes one
address or several, comma-separated; with several, requests go round-robin, so one server per GPU works
without a load balancer. Raw replies go to `data/annotate/<run>/`, codes to `codings/<cb>/<run>.jsonl`, and
`./tai codes check` and `notes/anthropomorphism-agreement.py` work on them as on any coding file.

The client can run on the GPU server (copy the project folder, including `data/thoughts.duckdb`) or on
this Mac through an SSH tunnel: `ssh -N -L 8000:localhost:8000 -L 8001:localhost:8001 <server>`. A local run
needs no `anthropic` package and no API key.

## Hardware

Two cards of 24 GiB each: RTX 3090 (Ampere) or RTX 4090 (Ada). They do not pool memory; a model either
fits on one card or is split across both. The model's n-gram table stays in system RAM, so the server
needs about 11-20 GiB of free RAM for it on top of the usual.

## Model

`Qwen/Qwen4-35B-A3B` (Apache-2.0, December 2026) was the most used open model of this size on the Hub on
2026-12-15. Its card lists 35B parameters with 3B active per token (mixture of experts), a 20.5B-value
per-layer n-gram table, a multi-token-prediction module, hybrid linear and sparse attention (small memory
per running request), and thinking control through `reasoning_effort` or `enable_thinking`. It is a
candidate, not a verdict: the pilot below decides whether it codes well enough.

GPU memory for the weights of `unsloth/Qwen4-35B-A3B-GGUF` quants (file 1 of 2; file 2 is the n-gram table,
kept in system RAM with `-ot per_layer_token_embd=CPU`). The remainder of each card holds the context
cache and compute buffers.

| Quant | Bits | Weights on GPU | Table in RAM | Fits |
|---|---|---|---|---|
| `Q8_0` | 8 | 35.6 GiB | 20.3 GiB | both cards, split |
| `UD-Q6_K_XL` | 6 | 28.4 GiB | 20.3 GiB | both cards, split |
| `UD-Q5_K_XL` | 5 | 25.9 GiB | 14.3 GiB | both cards, split |
| `UD-Q4_K_XL` | 4 | 23.0 GiB | 10.7 GiB | not one card: too little room left |
| `UD-Q4_K_S` | 4 | 21.1 GiB | 10.7 GiB | one card, tight |
| `UD-IQ4_XS` | 4 | 19.1 GiB | 10.7 GiB | one card, about 5 GiB to spare |
| `UD-Q3_K_XL` | 3 | 18.0 GiB | 10.7 GiB | one card; 3 bits, expect more quality loss |

**Engine.** Use llama.cpp. The vLLM and SGLang recipes list only Hopper and Blackwell hardware (H100, H200,
B-series, RTX PRO 6000, RTX 5090, DGX Spark); this architecture's new attention kernels may not run on
Ampere or Ada yet, and the official FP8 checkpoint needs 39.7 GiB on the GPU. Community 4-bit checkpoints
for vLLM exist (for example `OpenTensorLab/Qwen4-35B-A3B-GPTQ`, `chrizzn/Qwen4-35B-A3B-RTX3090-GPTQ-INT4`),
with few downloads and no checks of ours. If vLLM later runs on these cards, the client works unchanged.

## Efficiency on this hardware

Quantization decides what fits and how much room is left for parallel requests. Speed comes from:

1. **Two copies instead of one split.** A model split across both cards runs each token through card 1 and
   then card 2, so it gains memory, not speed. A copy that fits one card can run on each card as its own
   server, which roughly doubles throughput. That is why `UD-IQ4_XS` matters here, if its codes hold up.
2. **Parallel slots.** `llama-server -np N` decodes N requests together. Raise N until the card's memory is
   full or throughput stops rising; the client's `--workers` should equal the total slots across servers.
3. **Prefix caching.** Every request starts with the same 2,500-4,500-token codebook; llama.cpp keeps a
   slot's processed prompt and reuses the shared start, so each request computes mostly its own transcript.
4. **Few active parameters.** With 3B active parameters, each token costs about as much as in a 3B dense
   model. A dense 32B model at 4 bits would need ten times the compute per token.
5. **No thinking.** Output tokens cost most of the time. With thinking off, output is the JSON itself
   (about 400 tokens for `anthro` and 1,200 for `affect` per interview, at agree-01 span rates).
6. **Speculative decoding.** The GGUF repo has an `MTP` folder for the model's prediction module; check
   its README for the llama.cpp flags. It helps most at few parallel requests.

## Server commands

The llama.cpp build needs Qwen4 support (`master`, December 2026). Download only what a set-up uses:

```bash
hf download unsloth/Qwen4-35B-A3B-GGUF --include "Q8_0/*" --local-dir models/Qwen4-35B-A3B-GGUF       # set-up A
hf download unsloth/Qwen4-35B-A3B-GGUF --include "UD-IQ4_XS/*" --local-dir models/Qwen4-35B-A3B-GGUF  # set-up B
```

**Set-up A: 8-bit, split across both cards, one server.** The quality reference.

```bash
llama-server -m models/Qwen4-35B-A3B-GGUF/Q8_0/Qwen4-35B-A3B-Q8_0-00001-of-00002.gguf \
    -ngl 999 -fa on --jinja -ot per_layer_token_embd=CPU \
    --split-mode layer --tensor-split 1,1 \
    -c 65536 -np 4 --port 8000
```

**Set-up B: 4-bit, one copy per card, two servers.** About twice the throughput of A.

```bash
CUDA_VISIBLE_DEVICES=0 llama-server -m models/Qwen4-35B-A3B-GGUF/UD-IQ4_XS/Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf \
    -ngl 999 -fa on --jinja -ot per_layer_token_embd=CPU -c 65536 -np 4 --port 8000 &
CUDA_VISIBLE_DEVICES=1 llama-server -m models/Qwen4-35B-A3B-GGUF/UD-IQ4_XS/Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf \
    -ngl 999 -fa on --jinja -ot per_layer_token_embd=CPU -c 65536 -np 4 --port 8001 &
```

In builds that split `-c` across the `-np` slots, both set-ups give 16k tokens per request (check
`llama-server --help` for `--kv-unified`, which pools the context instead). A request needs about 3-5k
tokens of codebook, 1.5-5k of transcript for most interviews and 1-3k of output. Watch `nvidia-smi` and
raise `-np` and `-c` together while memory allows. llama.cpp memory-maps model files by default, so the two
set-up B servers should share the table's pages in RAM; check free memory after both start.

## Pilot: does the local model code like the Opus coders?

Run agree-01 (20 interviews) on each set-up and compare with the first Opus agent coder. Two Opus runs
agreed at span F1 0.93 (`anthro`) and 0.92 (`affect`), family kappa 0.96 and valence kappa 0.96: that is
the bar to approach.

```bash
# set-up A, thinking off (portable switch from the model card)
./tai annotate run --run agree-01-qwen4-q8 --codebook anthro,affect --frame codings/anthro/agree-01-frame.jsonl \
    --backend openai --base-url http://localhost:8000/v1 --model qwen4 --temperature 0 \
    --extra-body '{"chat_template_kwargs": {"enable_thinking": false}}' --workers 4
./tai annotate parse --run agree-01-qwen4-q8
.venv/bin/python -I notes/anthropomorphism-agreement.py agree-01 anthro,affect agree-01-c1 agree-01-qwen4-q8

# set-up B, thinking off, both servers
./tai annotate run --run agree-01-qwen4-iq4 --codebook anthro,affect --frame codings/anthro/agree-01-frame.jsonl \
    --backend openai --base-url http://localhost:8000/v1,http://localhost:8001/v1 --model qwen4 --temperature 0 \
    --extra-body '{"chat_template_kwargs": {"enable_thinking": false}}' --workers 8
./tai annotate parse --run agree-01-qwen4-iq4
.venv/bin/python -I notes/anthropomorphism-agreement.py agree-01 anthro,affect agree-01-c1 agree-01-qwen4-iq4
```

Then repeat the better set-up with thinking on at low effort (`--run agree-01-qwen4-...-think --extra-body
'{"chat_template_kwargs": {"reasoning_effort": "low"}}'`). Each run prints interviews per hour and output
tokens per second, which gives the time for the full corpus directly.

Choosing: take set-up B if its F1 and kappas come within a few hundredths of set-up A; otherwise take A.
Take thinking on only if it gains clearly, since it multiplies the output tokens.

Things to look at in the pilot:

- **Structured output.** If the server rejects or ignores `response_format`, rerun with
  `--schema-mode none`: the prompt still describes the JSON, and replies that do not parse count as
  `bad_json`.
- **Repetition.** With `--temperature 0` some models loop until `max_tokens`; those show up as failures with
  `finish_reason=length`. If they appear, use the card's non-thinking sampling (temperature 0.7, top_p 0.8,
  top_k 20 through `--extra-body`), without its presence penalty, which would fight the JSON.
- **Spans.** `parse` counts repaired, moved and dropped spans; a high drop rate means the model paraphrases
  instead of copying.

## Full English run

```bash
./tai annotate run --run full-en-qwen4-r1 --codebook anthro,affect --lang en \
    --backend openai --base-url http://localhost:8000/v1,http://localhost:8001/v1 --model qwen4 --temperature 0 \
    --extra-body '{"chat_template_kwargs": {"enable_thinking": false}}' --workers 8 --max-chars 30000
./tai annotate parse --run full-en-qwen4-r1
```

Use the base URL, workers and `--extra-body` of the set-up the pilot chose. The run resumes where it
stopped if interrupted: rerun the same command (inside `tmux` or `screen` on the server). `--max-chars
30000` skips interviews too long for 16k slots and marks them `too_long`: 149 of 93,372 English interviews
are longer (11 exceed 60,000 characters; the longest has 116,189). To code them, restart one server with a
longer context and fewer slots and rerun the same command with a larger `--max-chars`. Settings that change
the codes (model, temperature, `--extra-body`, codebook) are locked to the run name; a change needs a new
run name.
