# threegates audit report

**Headline: 0 of 64 adjacent-rank pairs are design-resolvable at delta = 0.05 (retrospective design-adequacy diagnostic; MDE vs delta does not decide practical licensing -- the interval does).**

Audit status: **Qualified** · tool 0.1.0 · contract 1.0 · 2026-12-30T04:09:12.747317+00:00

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

At δ = 0.05: 0 of 64 adjacent pairs design-resolvable (0 of 2080 pairs overall). Median MDE 0.199; median bootstrap rank interval spans 22 positions; median adjacent reversal probability 0.42. Gate status: **Supported**.

| Adjacent pair | Diff | 95% interval | Statistical | Practical | Licensed level | σ_d | Retrospective MDE | Resolvable | Reversal p |
|---|---|---|---|---|---|---|---|---|---|
| CORE-Agent \| claude-3-7-sonnet-20250219 \|  vs HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \|  | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| CORE-Agent \| claude-3-7-sonnet-20250219 \|  vs HAL Generalist Agent(sonnet 3.7 high) \| openrouter/anthropic/claude-3.7-sonnet:thinking \| max_steps=40,reasoning_effort=high | -0.022 | [-0.156, +0.133] | no | no | Observed | 0.499 | 0.209 | no | 0.31 |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=high vs CORE-Agent \| o3-2025-04-16 \|  | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.522 | 0.218 | no | 0.44 |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=high vs HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=high | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.522 | 0.218 | no | 0.45 |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=low vs CORE-Agent \| gpt-4.1-2025-04-14 \|  | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.522 | 0.218 | no | 0.44 |
| CORE-Agent \| claude-3-7-sonnet-20250219 \| reasoning_effort=low vs CORE-Agent(Claude-Sonnet-4-high) \| claude-sonnet-4-20250514 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.111, +0.133] | no | no | Observed | 0.426 | 0.178 | no | 0.43 |
| CORE-Agent \| gemini/gemini-2.0-flash \|  vs CORE-Agent \| openrouter/openai/gpt-oss-120b \|  | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| CORE-Agent \| gemini/gemini-2.0-flash \|  vs HAL Generalist Agent \| gpt-4.1-2025-04-14 \| budget=4 | -0.022 | [-0.133, +0.089] | no | no | Observed | 0.398 | 0.166 | no | 0.28 |
| CORE-Agent \| gemini/gemini-2.5-pro-preview-03-25 \|  vs HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10 | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| CORE-Agent \| gemini/gemini-2.5-pro-preview-03-25 \|  vs HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=high | -0.022 | [-0.156, +0.111] | no | no | Observed | 0.499 | 0.209 | no | 0.32 |
| CORE-Agent \| gpt-4.1-2025-04-14 \|  vs HAL Generalist Agent(o4-mini-high) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=high | -0.022 | [-0.156, +0.111] | no | no | Observed | 0.452 | 0.189 | no | 0.31 |
| CORE-Agent \| o3-2025-04-16 \|  vs HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=low | -0.022 | [-0.178, +0.133] | no | no | Observed | 0.543 | 0.227 | no | 0.35 |
| CORE-Agent \| o3-mini-2025-01-31 \| reasoning_effort=medium vs CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=low | -0.022 | [-0.156, +0.133] | no | no | Observed | 0.499 | 0.209 | no | 0.32 |
| CORE-Agent \| o3-mini-2025-01-31 \| reasoning_effort=medium vs HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=low | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=high vs CORE-Agent \| openai/gpt-5-2025-08-07 \|  | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=high vs HAL-Generalist-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high | -0.022 | [-0.178, +0.111] | no | no | Observed | 0.499 | 0.209 | no | 0.33 |
| CORE-Agent \| o4-mini-2025-04-16 \| reasoning_effort=low vs CORE-Agent \| together_ai/deepseek-ai/DeepSeek-V3 \|  | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.426 | 0.178 | no | 0.43 |
| CORE-Agent \| openai/gpt-5-2025-08-07 \|  vs HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=low | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.564 | 0.236 | no | 0.44 |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \|  vs Claude Code (claude-sonnet-4-20250514) \| claude-sonnet-4-20250514 \|  | +0.044 | [-0.089, +0.178] | no | no | Observed | 0.475 | 0.198 | no | 0.22 |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \|  vs Claude Code (claude-sonnet-4-5-20250929) \| claude-sonnet-4-5-20250929 \|  | -0.111 | [-0.222, +0.000] | no | no | Observed | 0.383 | 0.160 | no | 0.01 |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high vs Core Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.522 | 0.218 | no | 0.44 |
| CORE-Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high vs Core Agent \| google/gemini-3-pro-preview \| max_steps=40 | +0.022 | [-0.156, +0.200] | no | no | Observed | 0.621 | 0.259 | no | 0.36 |
| CORE-Agent \| openrouter/openai/gpt-oss-120b \|  vs CORE-Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high | +0.000 | [-0.111, +0.111] | no | no | Observed | 0.369 | 0.154 | no | 0.42 |
| CORE-Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high vs CORE-Agent(Claude-Haiku-4-5) \| claude-haiku-4-5 \| max_steps=40 | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| CORE-Agent \| together_ai/deepseek-ai/DeepSeek-R1 \|  vs HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-V3 \| budget=4 | +0.000 | [-0.111, +0.111] | no | no | Observed | 0.369 | 0.154 | no | 0.42 |
| CORE-Agent \| together_ai/deepseek-ai/DeepSeek-R1 \|  vs HAL Generalist Agent(gpt-5-medium) \| gpt-5 \| max_steps=40,provider=openai,reasoning_effort=medium | -0.022 | [-0.133, +0.089] | no | no | Observed | 0.398 | 0.166 | no | 0.28 |
| CORE-Agent \| together_ai/deepseek-ai/DeepSeek-V3 \|  vs CORE-Agent(Deepseek-V3.1) \| openrouter/deepseek/deepseek-chat-v3.1 \| max_steps=40 | -0.022 | [-0.156, +0.111] | no | no | Observed | 0.452 | 0.189 | no | 0.31 |
| CORE-Agent(Claude-
Sonnet-4-5) \| claude-sonnet-4-5 \| max_steps=40 vs Core Agent \| google/gemini-3-pro-preview \| max_steps=40 | -0.022 | [-0.222, +0.156] | no | no | Observed | 0.657 | 0.274 | no | 0.37 |
| CORE-Agent(Claude-
Sonnet-4-5) \| claude-sonnet-4-5 \| max_steps=40 vs HAL Generalist Agent(sonnet 3.7 high) \| openrouter/anthropic/claude-3.7-sonnet:thinking \| max_steps=40,reasoning_effort=high | +0.000 | [-0.200, +0.200] | no | no | Observed | 0.674 | 0.282 | no | 0.46 |
| CORE-Agent(Claude-Haiku-4-5) \| claude-haiku-4-5 \| max_steps=40 vs HAL Generalist Agent(gpt-5-medium) \| gpt-5 \| max_steps=40,provider=openai,reasoning_effort=medium | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| CORE-Agent(Claude-Sonnet-4) \| claude-sonnet-4-20250514 \| max_steps=40 vs HAL Generalist Agent(sonnet 3.7) \| openrouter/anthropic/claude-3.7-sonnet \| max_steps=40 | -0.022 | [-0.200, +0.133] | no | no | Observed | 0.583 | 0.244 | no | 0.34 |
| CORE-Agent(Claude-Sonnet-4) \| claude-sonnet-4-20250514 \| max_steps=40 vs HAL-Generalist-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.564 | 0.236 | no | 0.45 |
| CORE-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high vs Claude Code (claude-opus-4-1) \| claude-opus-4-1 \|  | +0.022 | [-0.111, +0.178] | no | no | Observed | 0.499 | 0.209 | no | 0.33 |
| CORE-Agent(Claude-Sonnet-4-5-high) \| anthropic/claude-sonnet-4-5 \| max_steps=40,reasoning_effort=high vs Claude Code (claude-sonnet-4-20250514) \| claude-sonnet-4-20250514 \|  | -0.022 | [-0.178, +0.133] | no | no | Observed | 0.543 | 0.227 | no | 0.33 |
| CORE-Agent(Claude-Sonnet-4-high) \| claude-sonnet-4-20250514 \| max_steps=40,reasoning_effort=high vs HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.43 |
| CORE-Agent(Deepseek-V3.1) \| openrouter/deepseek/deepseek-chat-v3.1 \| max_steps=40 vs coreagent \| openai/o3-mini-2025-01-31 \| reasoning_effort=low | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| Claude Code (claude-opus-4-1) \| claude-opus-4-1 \|  vs Core Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.522 | 0.218 | no | 0.44 |
| Claude Code (claude-opus-4-5) \| claude-opus-4-5 \|  vs Coreagent(claude-opus-4-5) \| anthropic/claude-opus-4-5-20251101 \| max_steps=200 | +0.022 | [-0.133, +0.178] | no | no | Observed | 0.499 | 0.209 | no | 0.32 |
| Claude Code (claude-sonnet-4-5-20250929) \| claude-sonnet-4-5-20250929 \|  vs Coreagent(claude-opus-4-5) \| anthropic/claude-opus-4-5-20251101 \| max_steps=200 | -0.133 | [-0.289, +0.022] | no | no | Observed | 0.548 | 0.229 | no | 0.04 |
| Core Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high vs Core Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.44 |
| Core-Agent(Deepseek-R1) \| openrouter/deepseek/deepseek-r1 \| max_steps=40,openrouter_provider_only=fireworks/fp8 vs HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=4 | +0.000 | [-0.067, +0.078] | no | no | Observed | 0.261 | 0.109 | no | 0.46 |
| Core-Agent(Deepseek-R1) \| openrouter/deepseek/deepseek-r1 \| max_steps=40,openrouter_provider_only=fireworks/fp8 vs HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-R1 \| budget=4 | -0.022 | [-0.089, +0.044] | no | no | Observed | 0.260 | 0.109 | no | 0.18 |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10 vs HAL Generalist Agent(gpt4.1) \| openai/gpt-4.1-2025-04-14 \| max_steps=40 | +0.000 | [-0.111, +0.133] | no | no | Observed | 0.426 | 0.178 | no | 0.44 |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=high vs HAL-Generalist-Agent(Claude-Sonnet-4-5) \| anthropic/claude-sonnet-4-5 \| max_steps=40 | -0.022 | [-0.178, +0.133] | no | no | Observed | 0.543 | 0.227 | no | 0.33 |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=10,reasoning_effort=high vs Hal Generalist Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.200, +0.200] | no | no | Observed | 0.674 | 0.282 | no | 0.46 |
| HAL Generalist Agent \| claude-3-7-sonnet-20250219 \| budget=4 vs HAL Generalist Agent \| gemini/gemini-2.5-pro-preview-03-25 \| budget=4 | +0.000 | [-0.067, +0.056] | no | no | Observed | 0.213 | 0.089 | no | 0.41 |
| HAL Generalist Agent \| gemini/gemini-2.0-flash \| budget=4 vs HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-R1 \| budget=4 | +0.000 | [-0.089, +0.089] | no | no | Observed | 0.302 | 0.126 | no | 0.40 |
| HAL Generalist Agent \| gemini/gemini-2.0-flash \| budget=4 vs HAL Generalist Agent(Deepseek-V3-0324) \| openrouter/deepseek/deepseek-chat-v3-0324 \| max_steps=40 | -0.022 | [-0.111, +0.067] | no | no | Observed | 0.336 | 0.140 | no | 0.25 |
| HAL Generalist Agent \| gemini/gemini-2.5-pro-preview-03-25 \| budget=4 vs Hal Generalist Agent(Gemini-2.0-flash) \| gemini/gemini-2.0-flash \| max_steps=40 | +0.000 | [-0.067, +0.067] | no | no | Observed | 0.213 | 0.089 | no | 0.35 |
| HAL Generalist Agent \| google/gemini-3-pro-preview \| max_steps=40 vs HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \|  | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.564 | 0.236 | no | 0.45 |
| HAL Generalist Agent \| google/gemini-3-pro-preview \| max_steps=40 vs HAL Generalist Agent(o4-mini-high) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.564 | 0.236 | no | 0.45 |
| HAL Generalist Agent \| gpt-4.1-2025-04-14 \| budget=4 vs HAL Generalist Agent(o4-mini-low) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=low | -0.022 | [-0.111, +0.067] | no | no | Observed | 0.336 | 0.140 | no | 0.25 |
| HAL Generalist Agent \| o3-2025-04-16 \| budget=4 vs HAL Generalist Agent \| o4-mini-2025-04-16 \| budget=4,reasoning_effort=low | +0.000 | [-0.089, +0.089] | no | no | Observed | 0.302 | 0.126 | no | 0.39 |
| HAL Generalist Agent \| o3-2025-04-16 \| budget=4 vs HAL Generalist Agent(o4-mini-low) \| openai/o4-mini-2025-04-16 \| max_steps=40,reasoning_effort=low | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.426 | 0.178 | no | 0.42 |
| HAL Generalist Agent \| openrouter/anthropic/claude-opus-4.1 \| reasoning_effort=high vs Hal Generalist Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.522 | 0.218 | no | 0.45 |
| HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \|  vs HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high | +0.000 | [-0.111, +0.111] | no | no | Observed | 0.369 | 0.154 | no | 0.42 |
| HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \|  vs HAL Generalist Agent \| together_ai/deepseek-ai/DeepSeek-V3 \| budget=4 | +0.000 | [-0.089, +0.089] | no | no | Observed | 0.302 | 0.126 | no | 0.39 |
| HAL Generalist Agent \| openrouter/openai/gpt-oss-120b \| reasoning_effort=high vs HAL Generalist Agent(Deepseek-R1-0528) \| openrouter/deepseek/deepseek-r1-0528 \| max_steps=40 | +0.000 | [-0.133, +0.112] | no | no | Observed | 0.426 | 0.178 | no | 0.43 |
| HAL Generalist Agent(Deepseek-R1-0528) \| openrouter/deepseek/deepseek-r1-0528 \| max_steps=40 vs HAL Generalist Agent(Deepseek-V3-0324) \| openrouter/deepseek/deepseek-chat-v3-0324 \| max_steps=40 | +0.000 | [-0.089, +0.089] | no | no | Observed | 0.302 | 0.126 | no | 0.40 |
| HAL Generalist Agent(gpt4.1) \| openai/gpt-4.1-2025-04-14 \| max_steps=40 vs HAL Generalist Agent(o3-medium) \| o3-2025-04-16 \| max_steps=40,reasoning_effort=medium | +0.000 | [-0.133, +0.133] | no | no | Observed | 0.477 | 0.199 | no | 0.43 |
| HAL Generalist Agent(o3-medium) \| o3-2025-04-16 \| max_steps=40,reasoning_effort=medium vs coreagent \| openai/o3-mini-2025-01-31 \| reasoning_effort=low | +0.022 | [-0.156, +0.200] | no | no | Observed | 0.583 | 0.244 | no | 0.34 |
| HAL Generalist Agent(sonnet 3.7) \| openrouter/anthropic/claude-3.7-sonnet \| max_steps=40 vs Hal Generalist Agent Opus 4.5 high \| claude-opus-4-5-20251101 \| max_steps=40,reasoning_effort=high | +0.000 | [-0.178, +0.178] | no | no | Observed | 0.603 | 0.252 | no | 0.45 |
| HAL-Generalist-Agent(Claude-Sonnet-4-5) \| anthropic/claude-sonnet-4-5 \| max_steps=40 vs Hal Generalist Agent Opus 4.5 \| claude-opus-4-5-20251101 \| max_steps=40 | +0.000 | [-0.156, +0.156] | no | no | Observed | 0.564 | 0.236 | no | 0.45 |
| Hal Generalist Agent(Deepseek-R1) \| openrouter/deepseek/deepseek-r1 \| max_steps=40,openrouter_provider_only=fireworks/fp8 vs Hal Generalist Agent(Gemini-2.0-flash) \| gemini/gemini-2.0-flash \| max_steps=40 | -0.022 | [-0.089, +0.044] | no | no | Observed | 0.260 | 0.109 | no | 0.18 |

Descriptive anchor groups (paper §7; not equivalence classes, not simultaneous confidence sets; a boundary does not establish that every cross-group pair differs): group 1: Claude Code (claude-opus-4-5) | claude-opus-4-5 | , Coreagent(claude-opus-4-5) | anthropic/claude-opus-4-5-20251101 | max_steps=200; group 2: Claude Code (claude-sonnet-4-5-20250929) | claude-sonnet-4-5-20250929 | , CORE-Agent | openrouter/anthropic/claude-opus-4.1 | ; group 3: Claude Code (claude-sonnet-4-20250514) | claude-sonnet-4-20250514 | , CORE-Agent(Claude-Sonnet-4-5-high) | anthropic/claude-sonnet-4-5 | max_steps=40,reasoning_effort=high, Claude Code (claude-opus-4-1) | claude-opus-4-1 | , Core Agent Opus 4.5 | claude-opus-4-5-20251101 | max_steps=40, Core Agent Opus 4.5 high | claude-opus-4-5-20251101 | max_steps=40,reasoning_effort=high, CORE-Agent | openrouter/anthropic/claude-opus-4.1 | reasoning_effort=high, Core Agent | google/gemini-3-pro-preview | max_steps=40, CORE-Agent(Claude-
Sonnet-4-5) | claude-sonnet-4-5 | max_steps=40, HAL Generalist Agent(sonnet 3.7 high) | openrouter/anthropic/claude-3.7-sonnet:thinking | max_steps=40,reasoning_effort=high, CORE-Agent | claude-3-7-sonnet-20250219 | , HAL Generalist Agent | openrouter/anthropic/claude-opus-4.1 | , HAL Generalist Agent | google/gemini-3-pro-preview | max_steps=40, HAL Generalist Agent(o4-mini-high) | openai/o4-mini-2025-04-16 | max_steps=40,reasoning_effort=high, CORE-Agent | gpt-4.1-2025-04-14 | , CORE-Agent | claude-3-7-sonnet-20250219 | reasoning_effort=low, CORE-Agent(Claude-Sonnet-4-high) | claude-sonnet-4-20250514 | max_steps=40,reasoning_effort=high, HAL Generalist Agent | openrouter/anthropic/claude-opus-4.1 | reasoning_effort=high, Hal Generalist Agent Opus 4.5 | claude-opus-4-5-20251101 | max_steps=40, HAL-Generalist-Agent(Claude-Sonnet-4-5) | anthropic/claude-sonnet-4-5 | max_steps=40, HAL Generalist Agent | claude-3-7-sonnet-20250219 | budget=10,reasoning_effort=high, Hal Generalist Agent Opus 4.5 high | claude-opus-4-5-20251101 | max_steps=40,reasoning_effort=high, HAL Generalist Agent(sonnet 3.7) | openrouter/anthropic/claude-3.7-sonnet | max_steps=40; group 4: CORE-Agent(Claude-Sonnet-4) | claude-sonnet-4-20250514 | max_steps=40, HAL-Generalist-Agent(Claude-Sonnet-4-5-high) | anthropic/claude-sonnet-4-5 | max_steps=40,reasoning_effort=high, CORE-Agent | o4-mini-2025-04-16 | reasoning_effort=high, CORE-Agent | openai/gpt-5-2025-08-07 | , HAL Generalist Agent | claude-3-7-sonnet-20250219 | budget=10,reasoning_effort=low, CORE-Agent | o3-2025-04-16 | , CORE-Agent | claude-3-7-sonnet-20250219 | reasoning_effort=high, HAL Generalist Agent | o4-mini-2025-04-16 | budget=4,reasoning_effort=high, CORE-Agent | gemini/gemini-2.5-pro-preview-03-25 | , HAL Generalist Agent | claude-3-7-sonnet-20250219 | budget=10, HAL Generalist Agent(gpt4.1) | openai/gpt-4.1-2025-04-14 | max_steps=40, HAL Generalist Agent(o3-medium) | o3-2025-04-16 | max_steps=40,reasoning_effort=medium, coreagent | openai/o3-mini-2025-01-31 | reasoning_effort=low, CORE-Agent(Deepseek-V3.1) | openrouter/deepseek/deepseek-chat-v3.1 | max_steps=40, CORE-Agent | together_ai/deepseek-ai/DeepSeek-V3 | , CORE-Agent | o4-mini-2025-04-16 | reasoning_effort=low, CORE-Agent | o3-mini-2025-01-31 | reasoning_effort=medium, HAL Generalist Agent | o4-mini-2025-04-16 | budget=4,reasoning_effort=low, HAL Generalist Agent | o3-2025-04-16 | budget=4, HAL Generalist Agent(o4-mini-low) | openai/o4-mini-2025-04-16 | max_steps=40,reasoning_effort=low; group 5: HAL Generalist Agent | gpt-4.1-2025-04-14 | budget=4, CORE-Agent | gemini/gemini-2.0-flash | , CORE-Agent | openrouter/openai/gpt-oss-120b | , CORE-Agent | openrouter/openai/gpt-oss-120b | reasoning_effort=high, CORE-Agent(Claude-Haiku-4-5) | claude-haiku-4-5 | max_steps=40, HAL Generalist Agent(gpt-5-medium) | gpt-5 | max_steps=40,provider=openai,reasoning_effort=medium, CORE-Agent | together_ai/deepseek-ai/DeepSeek-R1 | , HAL Generalist Agent | together_ai/deepseek-ai/DeepSeek-V3 | budget=4, HAL Generalist Agent | openrouter/openai/gpt-oss-120b | , HAL Generalist Agent | openrouter/openai/gpt-oss-120b | reasoning_effort=high, HAL Generalist Agent(Deepseek-R1-0528) | openrouter/deepseek/deepseek-r1-0528 | max_steps=40, HAL Generalist Agent(Deepseek-V3-0324) | openrouter/deepseek/deepseek-chat-v3-0324 | max_steps=40, HAL Generalist Agent | gemini/gemini-2.0-flash | budget=4, HAL Generalist Agent | together_ai/deepseek-ai/DeepSeek-R1 | budget=4, Core-Agent(Deepseek-R1) | openrouter/deepseek/deepseek-r1 | max_steps=40,openrouter_provider_only=fireworks/fp8, HAL Generalist Agent | claude-3-7-sonnet-20250219 | budget=4, HAL Generalist Agent | gemini/gemini-2.5-pro-preview-03-25 | budget=4; group 6: Hal Generalist Agent(Gemini-2.0-flash) | gemini/gemini-2.0-flash | max_steps=40, Hal Generalist Agent(Deepseek-R1) | openrouter/deepseek/deepseek-r1 | max_steps=40,openrouter_provider_only=fireworks/fp8.

Licensed fallback (first adjacent pair; all pairs in pairs.csv/audit.json): Inconclusive: CORE-Agent | claude-3-7-sonnet-20250219 |  scored above HAL Generalist Agent | openrouter/anthropic/claude-opus-4.1 |  in this run, but the paired interval includes zero; report the observed scores conditional on the stated protocol, not a ranking.

Statistical evidence (interval excludes zero) and practical superiority (LCB95 > δ) are judged separately; an interval excluding zero with LCB95 ≤ δ — entirely below δ or crossing it — licenses only a design-conditional nonzero difference. Win shares are shares of shared tasks; the bootstrap share (in audit.json) is the fraction of resamples in which the first configuration's mean exceeds the second's — a bootstrap share, not a posterior probability. Design-resolvability is a property of the design at α = 0.05 and 80% power (retrospective design-resolvability diagnostic at realized variance, not prospective power analysis), not a guarantee about the realized data.

## Gate 3 — Validity for the decision

**answer_type** (status Supported): re-declaring the estimand as the stratum-macro average reorders 58 configurations (max shift 17; 170 discordant pairs). Leave-one-stratum-out moves the median configuration's score across a range of 0.086 and reverses 37 adjacent pairs under some single exclusion. No weighting is privileged as correct; the sensitivity is the finding.

## Planning — conditional pricing of resolution (scenario analysis)

Resolving δ = 0.05 at 80% power requires ≈714 tasks at the median adjacent-pair σ_d (0.477; IQR 0.398–0.527).
Costs are **Not Assessable** from this input (see planning notes in audit.json); task counts only, no figure fabricated.

Assumptions: conditional on realized sigma_d structure unchanged as tasks are added (task-resampling estimand); future tasks are comparable to the pilot's task population; costs extrapolate at the declared unit price (order-of-magnitude only); task dependence is not severe enough to break the normal-approximation calculation.

## Methods & assumptions

Task-level cluster bootstrap (tasks resampled, all runs of a task carried together), percentile intervals, seed and resample count recorded in manifest.json. Intervals concern the task universe; the released task set itself is a census. Full statement: docs/statistical-contract.md and docs/assumptions.md. This report's manifest (audit.json) records input hash, versions, parameters and data summary — hashes and metadata only, no raw results.
