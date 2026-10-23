# threegates audit report

**Headline: 0 of 64 adjacent-rank pairs are design-resolvable at delta = 0.05.**

Audit status: **Qualified** · tool 0.1.0.dev0 · contract 1.0 · 2026-10-23T04:13:01.977167+00:00

## Audit summary — evidence coverage

| Evidence dimension | Status | How this report handles it |
|---|---|---|
| Task-level uncertainty | Supported | bootstrap intervals over the task universe; the released task set itself is a census (exact). Intervals are lower bounds under the stated task-population assumption |
| Run-to-run variability | Qualified | bounded by a single replicated configuration, not estimated across configurations |
| Representativeness for the target scenario | Qualified | declared scope only; cannot be established from a results file and is not extrapolated automatically |
| Judge / prompt / protocol sensitivity | Not Assessable | not measured — a single-protocol results file contains no variant experiments |

Coverage dimensions are evidence categories, not additive error components; they are never merged into a single reliability score.

## Gate 1 — Reliability of the score

Replication census: 1 of 65 configurations replicated. Median 95% interval width: 0.244. Gate status: **Qualified**.

| Config | Score | 95% interval | Width | Runs | Status |
|---|---|---|---|---|---|
| CORE-Agent \| claude-3-7-sonnet-20250219 \|  | 0.356 | [0.222, 0.489] | 0.267 | 1 | Supported |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=high | 0.244 | [0.133, 0.378] | 0.244 | 1 | Supported |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=low | 0.333 | [0.200, 0.467] | 0.267 | 1 | Supported |
| CORE-Agent \| gemini/gemini-2.0-flash \|  | 0.111 | [0.022, 0.200] | 0.178 | 1 | Supported |
| CORE-Agent \| gemini/gemini-2.5-pro-preview-03-25 \|  | 0.222 | [0.111, 0.356] | 0.244 | 1 | Supported |
| CORE-Agent \| gpt-4.1-2025-04-14 \|  | 0.333 | [0.200, 0.467] | 0.267 | 1 | Supported |
| CORE-Agent \| o3-2025-04-16 \|  | 0.244 | [0.133, 0.378] | 0.244 | 1 | Supported |
| CORE-Agent \| o3-mini-2025-01-31 \| reasoning_effort=medium | 0.156 | [0.067, 0.267] | 0.200 | 1 | Supported |
| CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=high | 0.267 | [0.133, 0.400] | 0.267 | 1 | Supported |
| CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=low | 0.178 | [0.067, 0.289] | 0.222 | 1 | Supported |
| CORE-Agent \| openai/gpt-5-2025-08-07 \|  | 0.267 | [0.133, 0.400] | 0.267 | 1 | Supported |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \|  | 0.511 | [0.356, 0.644] | 0.289 | 1 | Supported |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high | 0.422 | [0.289, 0.578] | 0.289 | 1 | Supported |
| CORE-Agent \| openrouter/openai/gpt-oss-120b \|  | 0.111 | [0.022, 0.200] | 0.178 | 1 | Supported |
| CORE-Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high | 0.111 | [0.022, 0.200] | 0.178 | 1 | Supported |
| CORE-Agent \| together_ai/deepseek-ai/DeepSeek-R1 \|  | 0.089 | [0.022, 0.178] | 0.156 | 1 | Supported |
| CORE-Agent \| together_ai/deepseek-ai/DeepSeek-V3 \|  | 0.178 | [0.067, 0.289] | 0.222 | 1 | Supported |
| CORE-Agent(Claude-
Sonnet-4-5) \| claude-sonnet-4-5 \| max_steps=40 | 0.378 | [0.244, 0.511] | 0.267 | 1 | Supported |
| CORE-Agent(Claude-Haiku-4-5) \| claude-haiku-4-5 \| max_steps=40 | 0.111 | [0.022, 0.200] | 0.178 | 1 | Supported |
| CORE-Agent(Claude-Sonnet-4) \| claude-sonnet-4-20250514 \| max_steps=40 | 0.289 | [0.156, 0.422] | 0.267 | 1 | Supported |
| CORE-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high | 0.444 | [0.289, 0.600] | 0.311 | 1 | Supported |
| CORE-Agent(Claude-Sonnet-4-high) \| claude-sonnet-4-20250514 \| max_steps=40,reasoning_effort=high | 0.333 | [0.200, 0.467] | 0.267 | 1 | Supported |
| CORE-Agent(Deepseek-V3.1) \| openrouter/deepseek/deepseek-chat-v3.1 \| max_steps=40 | 0.200 | [0.089, 0.333] | 0.244 | 1 | Supported |
| Claude Code (claude-opus-4-1) \| claude-opus-4-1 \|  | 0.422 | [0.289, 0.578] | 0.289 | 1 | Supported |
| Claude Code (claude-opus-4-5) \| claude-opus-4-5 \|  | 0.778 | [0.644, 0.889] | 0.244 | 1 | Supported |
| Claude Code (claude-sonnet-4-20250514) \| claude-sonnet-4-20250514 \|  | 0.467 | [0.311, 0.601] | 0.289 | 1 | Supported |
| Claude Code (claude-sonnet-4-5-20250929) \| claude-sonnet-4-5-20250929 \|  | 0.622 | [0.489, 0.756] | 0.267 | 1 | Supported |
| Core Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high | 0.422 | [0.289, 0.578] | 0.289 | 1 | Supported |
| Core Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | 0.422 | [0.289, 0.578] | 0.289 | 1 | Supported |
| Core Agent \| google/gemini-3-pro-preview \| max_steps=40 | 0.400 | [0.267, 0.533] | 0.267 | 1 | Supported |
| Core-Agent(Deepseek-R1) \| openrouter/deepseek/deepseek-r1 \| max_steps=40,openrouter_provider_only=fireworks/fp8 | 0.044 | [0.000, 0.111] | 0.111 | 1 | Supported |
| Coreagent(claude-opus-4-5) \| anthropic/claude-opus-4-5-20251101 \| max_steps=200 | 0.756 | [0.622, 0.867] | 0.244 | 1 | Supported |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10 | 0.222 | [0.111, 0.356] | 0.244 | 1 | Supported |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=high | 0.311 | [0.178, 0.444] | 0.267 | 1 | Supported |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=low | 0.267 | [0.133, 0.400] | 0.267 | 1 | Supported |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=4 | 0.044 | [0.011, 0.089] | 0.078 | 2 | Supported |
| HAL Generalist Agent \| gemini/gemini-2.0-flash \| budget=4 | 0.067 | [0.000, 0.156] | 0.156 | 1 | Supported |
| HAL Generalist Agent \| gemini/gemini-2.5-pro-preview-03-25 \| budget=4 | 0.044 | [0.000, 0.111] | 0.111 | 1 | Supported |
| HAL Generalist Agent \| google/gemini-3-pro-preview \| max_steps=40 | 0.356 | [0.222, 0.489] | 0.267 | 1 | Supported |
| HAL Generalist Agent \| gpt-4.1-2025-04-14 \| budget=4 | 0.133 | [0.044, 0.244] | 0.200 | 1 | Supported |
| HAL Generalist Agent \| o3-2025-04-16 \| budget=4 | 0.156 | [0.067, 0.267] | 0.200 | 1 | Supported |
| HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=high | 0.244 | [0.133, 0.378] | 0.244 | 1 | Supported |
| HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=low | 0.156 | [0.067, 0.267] | 0.200 | 1 | Supported |
| HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \|  | 0.356 | [0.222, 0.489] | 0.267 | 1 | Supported |
| HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high | 0.333 | [0.200, 0.467] | 0.267 | 1 | Supported |
| HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \|  | 0.089 | [0.022, 0.178] | 0.156 | 1 | Supported |
| HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high | 0.089 | [0.022, 0.178] | 0.156 | 1 | Supported |
| HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-R1 \| budget=4 | 0.067 | [0.000, 0.156] | 0.156 | 1 | Supported |
| HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-V3 \| budget=4 | 0.089 | [0.022, 0.178] | 0.156 | 1 | Supported |
| HAL Generalist Agent(Deepseek-R1-0528) \| openrouter/deepseek/deepseek-r1-0528 \| max_steps=40 | 0.089 | [0.022, 0.178] | 0.156 | 1 | Supported |
| HAL Generalist Agent(Deepseek-V3-0324) \| openrouter/deepseek/deepseek-chat-v3-0324 \| max_steps=40 | 0.089 | [0.022, 0.178] | 0.156 | 1 | Supported |
| HAL Generalist Agent(gpt-5-medium) \| gpt-5 \| max_steps=40,provider=openai,reasoning_effort=medium | 0.111 | [0.022, 0.200] | 0.178 | 1 | Supported |
| HAL Generalist Agent(gpt4.1) \| openai/gpt-4.1-2025-04-14 \| max_steps=40 | 0.222 | [0.111, 0.356] | 0.244 | 1 | Supported |
| HAL Generalist Agent(o3-medium) \| o3-2025-04-16 \| max_steps=40,reasoning_effort=medium | 0.222 | [0.111, 0.356] | 0.244 | 1 | Supported |
| HAL Generalist Agent(o4-mini-high) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=high | 0.356 | [0.222, 0.489] | 0.267 | 1 | Supported |
| HAL Generalist Agent(o4-mini-low) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=low | 0.156 | [0.067, 0.267] | 0.200 | 1 | Supported |
| HAL Generalist Agent(sonnet 3.7 high) \| openrouter/anthropic/claude-3.7-sonnet:thinking \| max_steps=40,reasoning_effort=high | 0.378 | [0.244, 0.533] | 0.289 | 1 | Supported |
| HAL Generalist Agent(sonnet 3.7) \| openrouter/anthropic/claude-3.7-sonnet \| max_steps=40 | 0.311 | [0.178, 0.444] | 0.267 | 1 | Supported |
| HAL-Generalist-Agent(Claude-Sonnet-4-5) \| anthropic/claude-sonnet-4-5 \| max_steps=40 | 0.333 | [0.200, 0.467] | 0.267 | 1 | Supported |
| HAL-Generalist-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high | 0.289 | [0.156, 0.422] | 0.267 | 1 | Supported |
| Hal Generalist Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high | 0.311 | [0.178, 0.444] | 0.267 | 1 | Supported |
| Hal Generalist Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | 0.333 | [0.200, 0.467] | 0.267 | 1 | Supported |
| Hal Generalist Agent(Deepseek-R1) \| openrouter/deepseek/deepseek-r1 \| max_steps=40,openrouter_provider_only=fireworks/fp8 | 0.022 | [0.000, 0.067] | 0.067 | 1 | Supported |
| Hal Generalist Agent(Gemini-2.0-flash) \| gemini/gemini-2.0-flash \| max_steps=40 | 0.044 | [0.000, 0.111] | 0.111 | 1 | Supported |
| coreagent \| openai/o3-mini-2025-01-31 \| reasoning_effort=low | 0.200 | [0.089, 0.333] | 0.244 | 1 | Supported |

## Gate 2 — Robustness of the ranking

At δ = 0.05: 0 of 64 adjacent pairs design-resolvable (0 of 2080 pairs overall). Median MDE 0.199; median bootstrap rank interval spans 24 positions; median adjacent reversal probability 0.42. Gate status: **Supported**.

| Adjacent pair | Diff | 95% interval | P(A>B) tasks | σ_d | MDE | Resolvable | Reversal p | Status |
|---|---|---|---|---|---|---|---|---|
| CORE-Agent \| claude-3-7-sonnet-20250219 \|  vs HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \|  | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| CORE-Agent \| claude-3-7-sonnet-20250219 \|  vs HAL Generalist Agent(sonnet 3.7 high) \| openrouter/anthropic/claude-3.7-sonnet:thinking \| max_steps=40,reasoning_effort=high | -0.022 | [-0.156, +0.133] | 0.11 | 0.499 | 0.209 | no | 0.31 | Supported |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=high vs CORE-Agent \| o3-2025-04-16 \|  | +0.000 | [-0.156, +0.156] | 0.13 | 0.522 | 0.218 | no | 0.44 | Supported |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=high vs HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=high | +0.000 | [-0.156, +0.156] | 0.13 | 0.522 | 0.218 | no | 0.45 | Supported |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=low vs CORE-Agent \| gpt-4.1-2025-04-14 \|  | +0.000 | [-0.156, +0.156] | 0.13 | 0.522 | 0.218 | no | 0.44 | Supported |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=low vs CORE-Agent(Claude-Sonnet-4-high) \| claude-sonnet-4-20250514 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.111, +0.133] | 0.09 | 0.426 | 0.178 | no | 0.43 | Supported |
| CORE-Agent \| gemini/gemini-2.0-flash \|  vs CORE-Agent \| openrouter/openai/gpt-oss-120b \|  | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| CORE-Agent \| gemini/gemini-2.0-flash \|  vs HAL Generalist Agent \| gpt-4.1-2025-04-14 \| budget=4 | -0.022 | [-0.133, +0.089] | 0.07 | 0.398 | 0.166 | no | 0.28 | Supported |
| CORE-Agent \| gemini/gemini-2.5-pro-preview-03-25 \|  vs HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10 | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| CORE-Agent \| gemini/gemini-2.5-pro-preview-03-25 \|  vs HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=high | -0.022 | [-0.156, +0.111] | 0.11 | 0.499 | 0.209 | no | 0.32 | Supported |
| CORE-Agent \| gpt-4.1-2025-04-14 \|  vs HAL Generalist Agent(o4-mini-high) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=high | -0.022 | [-0.156, +0.111] | 0.09 | 0.452 | 0.189 | no | 0.31 | Supported |
| CORE-Agent \| o3-2025-04-16 \|  vs HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=low | -0.022 | [-0.178, +0.133] | 0.13 | 0.543 | 0.227 | no | 0.35 | Supported |
| CORE-Agent \| o3-mini-2025-01-31 \| reasoning_effort=medium vs CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=low | -0.022 | [-0.156, +0.133] | 0.11 | 0.499 | 0.209 | no | 0.32 | Supported |
| CORE-Agent \| o3-mini-2025-01-31 \| reasoning_effort=medium vs HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=low | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=high vs CORE-Agent \| openai/gpt-5-2025-08-07 \|  | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=high vs HAL-Generalist-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high | -0.022 | [-0.178, +0.111] | 0.11 | 0.499 | 0.209 | no | 0.33 | Supported |
| CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=low vs CORE-Agent \| together_ai/deepseek-ai/DeepSeek-V3 \|  | +0.000 | [-0.133, +0.133] | 0.09 | 0.426 | 0.178 | no | 0.43 | Supported |
| CORE-Agent \| openai/gpt-5-2025-08-07 \|  vs HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=low | +0.000 | [-0.156, +0.156] | 0.16 | 0.564 | 0.236 | no | 0.44 | Supported |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \|  vs Claude Code (claude-sonnet-4-20250514) \| claude-sonnet-4-20250514 \|  | +0.044 | [-0.089, +0.178] | 0.13 | 0.475 | 0.198 | no | 0.22 | Supported |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \|  vs Claude Code (claude-sonnet-4-5-20250929) \| claude-sonnet-4-5-20250929 \|  | -0.111 | [-0.222, +0.000] | 0.02 | 0.383 | 0.160 | no | 0.01 | Supported |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high vs Core Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.156, +0.156] | 0.13 | 0.522 | 0.218 | no | 0.44 | Supported |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high vs Core Agent \| google/gemini-3-pro-preview \| max_steps=40 | +0.022 | [-0.156, +0.200] | 0.20 | 0.621 | 0.259 | no | 0.36 | Supported |
| CORE-Agent \| openrouter/openai/gpt-oss-120b \|  vs CORE-Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high | +0.000 | [-0.111, +0.111] | 0.07 | 0.369 | 0.154 | no | 0.42 | Supported |
| CORE-Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high vs CORE-Agent(Claude-Haiku-4-5) \| claude-haiku-4-5 \| max_steps=40 | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| CORE-Agent \| together_ai/deepseek-ai/DeepSeek-R1 \|  vs HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-V3 \| budget=4 | +0.000 | [-0.111, +0.111] | 0.07 | 0.369 | 0.154 | no | 0.42 | Supported |
| CORE-Agent \| together_ai/deepseek-ai/DeepSeek-R1 \|  vs HAL Generalist Agent(gpt-5-medium) \| gpt-5 \| max_steps=40,provider=openai,reasoning_effort=medium | -0.022 | [-0.133, +0.089] | 0.07 | 0.398 | 0.166 | no | 0.28 | Supported |
| CORE-Agent \| together_ai/deepseek-ai/DeepSeek-V3 \|  vs CORE-Agent(Deepseek-V3.1) \| openrouter/deepseek/deepseek-chat-v3.1 \| max_steps=40 | -0.022 | [-0.156, +0.111] | 0.09 | 0.452 | 0.189 | no | 0.31 | Supported |
| CORE-Agent(Claude-
Sonnet-4-5) \| claude-sonnet-4-5 \| max_steps=40 vs Core Agent \| google/gemini-3-pro-preview \| max_steps=40 | -0.022 | [-0.222, +0.156] | 0.20 | 0.657 | 0.274 | no | 0.37 | Supported |
| CORE-Agent(Claude-
Sonnet-4-5) \| claude-sonnet-4-5 \| max_steps=40 vs HAL Generalist Agent(sonnet 3.7 high) \| openrouter/anthropic/claude-3.7-sonnet:thinking \| max_steps=40,reasoning_effort=high | +0.000 | [-0.200, +0.200] | 0.22 | 0.674 | 0.282 | no | 0.46 | Supported |
| CORE-Agent(Claude-Haiku-4-5) \| claude-haiku-4-5 \| max_steps=40 vs HAL Generalist Agent(gpt-5-medium) \| gpt-5 \| max_steps=40,provider=openai,reasoning_effort=medium | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| CORE-Agent(Claude-Sonnet-4) \| claude-sonnet-4-20250514 \| max_steps=40 vs HAL Generalist Agent(sonnet 3.7) \| openrouter/anthropic/claude-3.7-sonnet \| max_steps=40 | -0.022 | [-0.200, +0.133] | 0.16 | 0.583 | 0.244 | no | 0.34 | Supported |
| CORE-Agent(Claude-Sonnet-4) \| claude-sonnet-4-20250514 \| max_steps=40 vs HAL-Generalist-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.156, +0.156] | 0.16 | 0.564 | 0.236 | no | 0.45 | Supported |
| CORE-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high vs Claude Code (claude-opus-4-1) \| claude-opus-4-1 \|  | +0.022 | [-0.111, +0.178] | 0.13 | 0.499 | 0.209 | no | 0.33 | Supported |
| CORE-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high vs Claude Code (claude-sonnet-4-20250514) \| claude-sonnet-4-20250514 \|  | -0.022 | [-0.178, +0.133] | 0.13 | 0.543 | 0.227 | no | 0.33 | Supported |
| CORE-Agent(Claude-Sonnet-4-high) \| claude-sonnet-4-20250514 \| max_steps=40,reasoning_effort=high vs HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.43 | Supported |
| CORE-Agent(Deepseek-V3.1) \| openrouter/deepseek/deepseek-chat-v3.1 \| max_steps=40 vs coreagent \| openai/o3-mini-2025-01-31 \| reasoning_effort=low | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| Claude Code (claude-opus-4-1) \| claude-opus-4-1 \|  vs Core Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | +0.000 | [-0.156, +0.156] | 0.13 | 0.522 | 0.218 | no | 0.44 | Supported |
| Claude Code (claude-opus-4-5) \| claude-opus-4-5 \|  vs Coreagent(claude-opus-4-5) \| anthropic/claude-opus-4-5-20251101 \| max_steps=200 | +0.022 | [-0.133, +0.178] | 0.13 | 0.499 | 0.209 | no | 0.32 | Supported |
| Claude Code (claude-sonnet-4-5-20250929) \| claude-sonnet-4-5-20250929 \|  vs Coreagent(claude-opus-4-5) \| anthropic/claude-opus-4-5-20251101 \| max_steps=200 | -0.133 | [-0.289, +0.022] | 0.09 | 0.548 | 0.229 | no | 0.04 | Supported |
| Core Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high vs Core Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.44 | Supported |
| Core-Agent(Deepseek-R1) \| openrouter/deepseek/deepseek-r1 \| max_steps=40,openrouter_provider_only=fireworks/fp8 vs HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=4 | +0.000 | [-0.067, +0.078] | 0.04 | 0.261 | 0.109 | no | 0.46 | Supported |
| Core-Agent(Deepseek-R1) \| openrouter/deepseek/deepseek-r1 \| max_steps=40,openrouter_provider_only=fireworks/fp8 vs HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-R1 \| budget=4 | -0.022 | [-0.089, +0.044] | 0.02 | 0.260 | 0.109 | no | 0.18 | Supported |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10 vs HAL Generalist Agent(gpt4.1) \| openai/gpt-4.1-2025-04-14 \| max_steps=40 | +0.000 | [-0.111, +0.133] | 0.09 | 0.426 | 0.178 | no | 0.44 | Supported |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=high vs HAL-Generalist-Agent(Claude-Sonnet-4-5) \| anthropic/claude-sonnet-4-5 \| max_steps=40 | -0.022 | [-0.178, +0.133] | 0.13 | 0.543 | 0.227 | no | 0.33 | Supported |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=high vs Hal Generalist Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.200, +0.200] | 0.22 | 0.674 | 0.282 | no | 0.46 | Supported |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=4 vs HAL Generalist Agent \| gemini/gemini-2.5-pro-preview-03-25 \| budget=4 | +0.000 | [-0.067, +0.056] | 0.07 | 0.213 | 0.089 | no | 0.41 | Supported |
| HAL Generalist Agent \| gemini/gemini-2.0-flash \| budget=4 vs HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-R1 \| budget=4 | +0.000 | [-0.089, +0.089] | 0.04 | 0.302 | 0.126 | no | 0.40 | Supported |
| HAL Generalist Agent \| gemini/gemini-2.0-flash \| budget=4 vs HAL Generalist Agent(Deepseek-V3-0324) \| openrouter/deepseek/deepseek-chat-v3-0324 \| max_steps=40 | -0.022 | [-0.111, +0.067] | 0.04 | 0.336 | 0.140 | no | 0.25 | Supported |
| HAL Generalist Agent \| gemini/gemini-2.5-pro-preview-03-25 \| budget=4 vs Hal Generalist Agent(Gemini-2.0-flash) \| gemini/gemini-2.0-flash \| max_steps=40 | +0.000 | [-0.067, +0.067] | 0.02 | 0.213 | 0.089 | no | 0.35 | Supported |
| HAL Generalist Agent \| google/gemini-3-pro-preview \| max_steps=40 vs HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \|  | +0.000 | [-0.156, +0.156] | 0.16 | 0.564 | 0.236 | no | 0.45 | Supported |
| HAL Generalist Agent \| google/gemini-3-pro-preview \| max_steps=40 vs HAL Generalist Agent(o4-mini-high) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.156, +0.156] | 0.16 | 0.564 | 0.236 | no | 0.45 | Supported |
| HAL Generalist Agent \| gpt-4.1-2025-04-14 \| budget=4 vs HAL Generalist Agent(o4-mini-low) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=low | -0.022 | [-0.111, +0.067] | 0.04 | 0.336 | 0.140 | no | 0.25 | Supported |
| HAL Generalist Agent \| o3-2025-04-16 \| budget=4 vs HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=low | +0.000 | [-0.089, +0.089] | 0.04 | 0.302 | 0.126 | no | 0.39 | Supported |
| HAL Generalist Agent \| o3-2025-04-16 \| budget=4 vs HAL Generalist Agent(o4-mini-low) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=low | +0.000 | [-0.133, +0.133] | 0.09 | 0.426 | 0.178 | no | 0.42 | Supported |
| HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high vs Hal Generalist Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | +0.000 | [-0.156, +0.156] | 0.13 | 0.522 | 0.218 | no | 0.45 | Supported |
| HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \|  vs HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high | +0.000 | [-0.111, +0.111] | 0.07 | 0.369 | 0.154 | no | 0.42 | Supported |
| HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \|  vs HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-V3 \| budget=4 | +0.000 | [-0.089, +0.089] | 0.04 | 0.302 | 0.126 | no | 0.39 | Supported |
| HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high vs HAL Generalist Agent(Deepseek-R1-0528) \| openrouter/deepseek/deepseek-r1-0528 \| max_steps=40 | +0.000 | [-0.133, +0.112] | 0.09 | 0.426 | 0.178 | no | 0.43 | Supported |
| HAL Generalist Agent(Deepseek-R1-0528) \| openrouter/deepseek/deepseek-r1-0528 \| max_steps=40 vs HAL Generalist Agent(Deepseek-V3-0324) \| openrouter/deepseek/deepseek-chat-v3-0324 \| max_steps=40 | +0.000 | [-0.089, +0.089] | 0.04 | 0.302 | 0.126 | no | 0.40 | Supported |
| HAL Generalist Agent(gpt4.1) \| openai/gpt-4.1-2025-04-14 \| max_steps=40 vs HAL Generalist Agent(o3-medium) \| o3-2025-04-16 \| max_steps=40,reasoning_effort=medium | +0.000 | [-0.133, +0.133] | 0.11 | 0.477 | 0.199 | no | 0.43 | Supported |
| HAL Generalist Agent(o3-medium) \| o3-2025-04-16 \| max_steps=40,reasoning_effort=medium vs coreagent \| openai/o3-mini-2025-01-31 \| reasoning_effort=low | +0.022 | [-0.156, +0.200] | 0.18 | 0.583 | 0.244 | no | 0.34 | Supported |
| HAL Generalist Agent(sonnet 3.7) \| openrouter/anthropic/claude-3.7-sonnet \| max_steps=40 vs Hal Generalist Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.178, +0.178] | 0.18 | 0.603 | 0.252 | no | 0.45 | Supported |
| HAL-Generalist-Agent(Claude-Sonnet-4-5) \| anthropic/claude-sonnet-4-5 \| max_steps=40 vs Hal Generalist Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | +0.000 | [-0.156, +0.156] | 0.16 | 0.564 | 0.236 | no | 0.45 | Supported |
| Hal Generalist Agent(Deepseek-R1) \| openrouter/deepseek/deepseek-r1 \| max_steps=40,openrouter_provider_only=fireworks/fp8 vs Hal Generalist Agent(Gemini-2.0-flash) \| gemini/gemini-2.0-flash \| max_steps=40 | -0.022 | [-0.089, +0.044] | 0.02 | 0.260 | 0.109 | no | 0.18 | Supported |

Win shares are shares of shared tasks; the bootstrap share (in audit.json) is the fraction of resamples in which the first configuration's mean exceeds the second's — a bootstrap share, not a posterior probability. Design-resolvability is a property of the design at α = 0.05 and 80% power, not a guarantee about the realized data.

## Gate 3 — Validity for the decision

**answer_type** (status Supported): re-declaring the estimand as the stratum-macro average reorders 58 configurations (max shift 17; 170 discordant pairs). Leave-one-stratum-out moves the median configuration's score across a range of 0.086 and reverses 37 adjacent pairs under some single exclusion. No weighting is privileged as correct; the sensitivity is the finding.

## Planning — the cost of resolution (scenario analysis)

Resolving δ = 0.05 at 80% power requires ≈714 tasks at the median adjacent-pair σ_d (0.477; IQR 0.398–0.527).
At the declared unit cost: ≈$56,161 total (≈$52,619 incremental beyond the current design), order-of-magnitude only.

Assumptions: sigma_d is estimable from the pilot's paired differences and carries to future tasks; future tasks are comparable to the pilot's task population; costs extrapolate at the declared unit price (order-of-magnitude only); task dependence is not severe enough to break the normal-approximation calculation.

## Methods & assumptions

Task-level cluster bootstrap (tasks resampled, all runs of a task carried together), percentile intervals, seed and resample count recorded in manifest.json. Intervals concern the task universe; the released task set itself is a census. Full statement: docs/statistical-contract.md and docs/assumptions.md. This report's manifest (audit.json) records input hash, versions, parameters and data summary — hashes and metadata only, no raw results.
