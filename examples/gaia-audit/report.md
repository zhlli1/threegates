# threegates audit report

**Headline: 0 of 35 adjacent-rank pairs are design-resolvable at delta = 0.05.**

Audit status: **Qualified** · tool 0.1.0.dev0 · contract 1.0 · 2026-10-23T03:45:31.127051+00:00

## Audit summary — evidence coverage

| Evidence dimension | Status | How this report handles it |
|---|---|---|
| Task-level uncertainty | Supported | bootstrap intervals over the task universe; the released task set itself is a census (exact). Intervals are lower bounds under the stated task-population assumption |
| Run-to-run variability | Qualified | bounded by a single replicated configuration, not estimated across configurations |
| Representativeness for the target scenario | Qualified | declared scope only; cannot be established from a results file and is not extrapolated automatically |
| Judge / prompt / protocol sensitivity | Not Assessable | not measured — a single-protocol results file contains no variant experiments |

Coverage dimensions are evidence categories, not additive error components; they are never merged into a single reliability score.

## Gate 1 — Reliability of the score

Replication census: 1 of 36 configurations replicated. Median 95% interval width: 0.145. Gate status: **Qualified**.

| Config | Score | 95% interval | Width | Runs | Status |
|---|---|---|---|---|---|
| HAL Generalist Agent (Claude-Haiku-4-5) \| claude-haiku-4-5 \| max_steps=40 | 0.564 | [0.485, 0.636] | 0.152 | 1 | Supported |
| HAL Generalist Agent (DeepSeek-V3) \| together_ai/deepseek-ai/DeepSeek-V3 \|  | 0.364 | [0.291, 0.436] | 0.145 | 1 | Supported |
| HAL Generalist Agent (claude-3-7-sonnet-20250219 high) \| claude-3-7-sonnet-20250219 \| budget=99999,reasoning_effort=high | 0.642 | [0.570, 0.715] | 0.145 | 1 | Supported |
| HAL Generalist Agent (claude-3-7-sonnet-20250219) \| claude-3-7-sonnet-20250219 \| budget=99999 | 0.564 | [0.485, 0.636] | 0.152 | 1 | Supported |
| HAL Generalist Agent (claude-opus-4-20250514) \| claude-opus-4-20250514 \| budget=99999,provider=anthropic | 0.303 | [0.236, 0.376] | 0.139 | 1 | Supported |
| HAL Generalist Agent (claude-opus-4-20250514) \| claude-opus-4-20250514 \| budget=99999,provider=anthropic,reasoning_effort=high | 0.648 | [0.576, 0.721] | 0.145 | 1 | Supported |
| HAL Generalist Agent (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic | 0.642 | [0.570, 0.715] | 0.145 | 1 | Supported |
| HAL Generalist Agent (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic,reasoning_effort=high | 0.685 | [0.612, 0.752] | 0.139 | 1 | Supported |
| HAL Generalist Agent (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999,provider=anthropic | 0.745 | [0.685, 0.803] | 0.118 | 2 | Supported |
| HAL Generalist Agent (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999,provider=anthropic,reasoning_effort=high | 0.709 | [0.636, 0.776] | 0.139 | 1 | Supported |
| HAL Generalist Agent (deepseek-ai/DeepSeek-R1) \| together_ai/deepseek-ai/DeepSeek-R1 \|  | 0.303 | [0.236, 0.376] | 0.139 | 1 | Supported |
| HAL Generalist Agent (deepseek-chat-v3-0324) \| openrouter/deepseek/deepseek-chat-v3-0324 \| budget=99999,provider=deepseek | 0.224 | [0.164, 0.291] | 0.127 | 1 | Supported |
| HAL Generalist Agent (gemini-2.0-flash) \| gemini/gemini-2.0-flash \|  | 0.327 | [0.255, 0.400] | 0.145 | 1 | Supported |
| HAL Generalist Agent (gpt-4.1-2025-04-14) \| openai/gpt-4.1-2025-04-14 \|  | 0.497 | [0.418, 0.570] | 0.152 | 1 | Supported |
| HAL Generalist Agent (gpt-5-2025-08-07) \| gpt-5-2025-08-07 \| budget=99999 | 0.594 | [0.515, 0.667] | 0.152 | 1 | Supported |
| HAL Generalist Agent (o3-2025-04-16) \| o3-2025-04-16 \| budget=99999,reasoning_effort=medium | 0.285 | [0.218, 0.352] | 0.133 | 1 | Supported |
| HAL Generalist Agent (o3-mini-2025-01-31 high) \| o3-mini-2025-01-31 \| reasoning_effort=high | 0.467 | [0.394, 0.545] | 0.152 | 1 | Supported |
| HAL Generalist Agent (o3-mini-2025-01-31 low) \| o3-mini-2025-01-31 \| reasoning_effort=low | 0.339 | [0.267, 0.412] | 0.145 | 1 | Supported |
| HAL Generalist Agent (o4-mini-2025-04-16 high) \| o4-mini-2025-04-16 \| reasoning_effort=high | 0.545 | [0.467, 0.618] | 0.152 | 1 | Supported |
| HAL Generalist Agent (o4-mini-2025-04-16 low) \| o4-mini-2025-04-16 \| budget=99999,reasoning_effort=low | 0.582 | [0.509, 0.655] | 0.145 | 1 | Supported |
| HF Open Deep Research (claude-3-7-sonnet-20250219 high) \| claude-3-7-sonnet-20250219 \| reasoning_effort=high | 0.358 | [0.285, 0.430] | 0.145 | 1 | Supported |
| HF Open Deep Research (claude-3-7-sonnet-20250219) \| claude-3-7-sonnet-20250219 \|  | 0.370 | [0.297, 0.442] | 0.145 | 1 | Supported |
| HF Open Deep Research (claude-opus-4) \| openrouter/anthropic/claude-opus-4 \| budget=99999 | 0.576 | [0.503, 0.648] | 0.145 | 1 | Supported |
| HF Open Deep Research (claude-opus-4.1 high) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic,reasoning={'max_tokens': 4096} | 0.255 | [0.188, 0.321] | 0.133 | 1 | Supported |
| HF Open Deep Research (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999 | 0.285 | [0.218, 0.358] | 0.139 | 1 | Supported |
| HF Open Deep Research (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999 | 0.309 | [0.236, 0.382] | 0.145 | 1 | Supported |
| HF Open Deep Research (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999,reasoning_effort=high | 0.309 | [0.236, 0.382] | 0.145 | 1 | Supported |
| HF Open Deep Research (deepseek-ai/DeepSeek-R1) \| together_ai/deepseek-ai/DeepSeek-R1 \|  | 0.248 | [0.182, 0.315] | 0.133 | 1 | Supported |
| HF Open Deep Research (deepseek-ai/DeepSeek-V3) \| together_ai/deepseek-ai/DeepSeek-V3 \|  | 0.285 | [0.218, 0.358] | 0.139 | 1 | Supported |
| HF Open Deep Research (gemini-2.0-flash) \| gemini/gemini-2.0-flash \|  | 0.194 | [0.133, 0.255] | 0.121 | 1 | Supported |
| HF Open Deep Research (gpt-4.1-2025-04-14) \| gpt-4.1-2025-04-14 \|  | 0.503 | [0.424, 0.582] | 0.158 | 1 | Supported |
| HF Open Deep Research (gpt-5-2025-08-07) \| gpt-5-2025-08-07 \| budget=99999 | 0.628 | [0.555, 0.701] | 0.146 | 1 | Supported |
| HF Open Deep Research (o3-2025-04-16) \| o3-2025-04-16 \|  | 0.327 | [0.255, 0.400] | 0.145 | 1 | Supported |
| HF Open Deep Research (o3-mini-2025-01-31 high) \| o3-mini-2025-01-31 \| reasoning_effort=high | 0.182 | [0.127, 0.242] | 0.115 | 1 | Supported |
| HF Open Deep Research (o4-mini-2025-04-16 high) \| o4-mini-2025-04-16 \| reasoning_effort=high | 0.558 | [0.485, 0.630] | 0.145 | 1 | Supported |
| HF Open Deep Research (o4-mini-2025-04-16 low) \| o4-mini-2025-04-16 \| reasoning_effort=low | 0.479 | [0.400, 0.558] | 0.158 | 1 | Supported |

## Gate 2 — Robustness of the ranking

At δ = 0.05: 0 of 35 adjacent pairs design-resolvable (0 of 630 pairs overall). Median MDE 0.123; median bootstrap rank interval spans 9 positions; median adjacent reversal probability 0.37. Gate status: **Supported**.

| Adjacent pair | Diff | 95% interval | P(A>B) tasks | σ_d | MDE | Resolvable | Reversal p | Status |
|---|---|---|---|---|---|---|---|---|
| HAL Generalist Agent (Claude-Haiku-4-5) \| claude-haiku-4-5 \| max_steps=40 vs HAL Generalist Agent (claude-3-7-sonnet-20250219) \| claude-3-7-sonnet-20250219 \| budget=99999 | +0.000 | [-0.091, +0.091] | 0.18 | 0.605 | 0.132 | no | 0.47 | Supported |
| HAL Generalist Agent (Claude-Haiku-4-5) \| claude-haiku-4-5 \| max_steps=40 vs HF Open Deep Research (o4-mini-2025-04-16 high) \| o4-mini-2025-04-16 \| reasoning_effort=high | +0.006 | [-0.097, +0.103] | 0.22 | 0.658 | 0.143 | no | 0.44 | Supported |
| HAL Generalist Agent (DeepSeek-V3) \| together_ai/deepseek-ai/DeepSeek-V3 \|  vs HF Open Deep Research (claude-3-7-sonnet-20250219 high) \| claude-3-7-sonnet-20250219 \| reasoning_effort=high | +0.006 | [-0.085, +0.091] | 0.17 | 0.579 | 0.126 | no | 0.43 | Supported |
| HAL Generalist Agent (DeepSeek-V3) \| together_ai/deepseek-ai/DeepSeek-V3 \|  vs HF Open Deep Research (claude-3-7-sonnet-20250219) \| claude-3-7-sonnet-20250219 \|  | -0.006 | [-0.097, +0.085] | 0.17 | 0.590 | 0.129 | no | 0.43 | Supported |
| HAL Generalist Agent (claude-3-7-sonnet-20250219 high) \| claude-3-7-sonnet-20250219 \| budget=99999,reasoning_effort=high vs HAL Generalist Agent (claude-opus-4-20250514) \| claude-opus-4-20250514 \| budget=99999,provider=anthropic,reasoning_effort=high | -0.006 | [-0.091, +0.079] | 0.16 | 0.568 | 0.124 | no | 0.42 | Supported |
| HAL Generalist Agent (claude-3-7-sonnet-20250219 high) \| claude-3-7-sonnet-20250219 \| budget=99999,reasoning_effort=high vs HAL Generalist Agent (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic | +0.000 | [-0.097, +0.097] | 0.19 | 0.625 | 0.136 | no | 0.47 | Supported |
| HAL Generalist Agent (claude-3-7-sonnet-20250219) \| claude-3-7-sonnet-20250219 \| budget=99999 vs HF Open Deep Research (claude-opus-4) \| openrouter/anthropic/claude-opus-4 \| budget=99999 | -0.012 | [-0.097, +0.073] | 0.15 | 0.552 | 0.120 | no | 0.37 | Supported |
| HAL Generalist Agent (claude-opus-4-20250514) \| claude-opus-4-20250514 \| budget=99999,provider=anthropic vs HAL Generalist Agent (deepseek-ai/DeepSeek-R1) \| together_ai/deepseek-ai/DeepSeek-R1 \|  | +0.000 | [-0.091, +0.091] | 0.18 | 0.605 | 0.132 | no | 0.47 | Supported |
| HAL Generalist Agent (claude-opus-4-20250514) \| claude-opus-4-20250514 \| budget=99999,provider=anthropic vs HF Open Deep Research (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999 | -0.006 | [-0.103, +0.091] | 0.19 | 0.620 | 0.135 | no | 0.42 | Supported |
| HAL Generalist Agent (claude-opus-4-20250514) \| claude-opus-4-20250514 \| budget=99999,provider=anthropic,reasoning_effort=high vs HAL Generalist Agent (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic,reasoning_effort=high | -0.036 | [-0.109, +0.030] | 0.09 | 0.467 | 0.102 | no | 0.13 | Supported |
| HAL Generalist Agent (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic vs HF Open Deep Research (gpt-5-2025-08-07) \| gpt-5-2025-08-07 \| budget=99999 | +0.018 | [-0.055, +0.091] | 0.13 | 0.489 | 0.107 | no | 0.34 | Supported |
| HAL Generalist Agent (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic,reasoning_effort=high vs HAL Generalist Agent (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999,provider=anthropic,reasoning_effort=high | -0.024 | [-0.097, +0.048] | 0.10 | 0.481 | 0.105 | no | 0.24 | Supported |
| HAL Generalist Agent (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999,provider=anthropic vs HAL Generalist Agent (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999,provider=anthropic,reasoning_effort=high | +0.036 | [-0.015, +0.088] | 0.15 | 0.343 | 0.075 | no | 0.08 | Supported |
| HAL Generalist Agent (deepseek-ai/DeepSeek-R1) \| together_ai/deepseek-ai/DeepSeek-R1 \|  vs HAL Generalist Agent (o3-2025-04-16) \| o3-2025-04-16 \| budget=99999,reasoning_effort=medium | +0.018 | [-0.061, +0.103] | 0.16 | 0.546 | 0.119 | no | 0.30 | Supported |
| HAL Generalist Agent (deepseek-chat-v3-0324) \| openrouter/deepseek/deepseek-chat-v3-0324 \| budget=99999,provider=deepseek vs HF Open Deep Research (deepseek-ai/DeepSeek-R1) \| together_ai/deepseek-ai/DeepSeek-R1 \|  | -0.024 | [-0.091, +0.042] | 0.08 | 0.441 | 0.096 | no | 0.22 | Supported |
| HAL Generalist Agent (deepseek-chat-v3-0324) \| openrouter/deepseek/deepseek-chat-v3-0324 \| budget=99999,provider=deepseek vs HF Open Deep Research (gemini-2.0-flash) \| gemini/gemini-2.0-flash \|  | +0.030 | [-0.048, +0.109] | 0.15 | 0.511 | 0.111 | no | 0.20 | Supported |
| HAL Generalist Agent (gemini-2.0-flash) \| gemini/gemini-2.0-flash \|  vs HAL Generalist Agent (o3-mini-2025-01-31 low) \| o3-mini-2025-01-31 \| reasoning_effort=low | -0.012 | [-0.097, +0.073] | 0.15 | 0.563 | 0.123 | no | 0.37 | Supported |
| HAL Generalist Agent (gemini-2.0-flash) \| gemini/gemini-2.0-flash \|  vs HF Open Deep Research (o3-2025-04-16) \| o3-2025-04-16 \|  | +0.000 | [-0.091, +0.091] | 0.18 | 0.605 | 0.132 | no | 0.47 | Supported |
| HAL Generalist Agent (gpt-4.1-2025-04-14) \| openai/gpt-4.1-2025-04-14 \|  vs HF Open Deep Research (gpt-4.1-2025-04-14) \| gpt-4.1-2025-04-14 \|  | -0.006 | [-0.091, +0.079] | 0.15 | 0.547 | 0.119 | no | 0.41 | Supported |
| HAL Generalist Agent (gpt-4.1-2025-04-14) \| openai/gpt-4.1-2025-04-14 \|  vs HF Open Deep Research (o4-mini-2025-04-16 low) \| o4-mini-2025-04-16 \| reasoning_effort=low | +0.018 | [-0.079, +0.115] | 0.20 | 0.620 | 0.135 | no | 0.33 | Supported |
| HAL Generalist Agent (gpt-5-2025-08-07) \| gpt-5-2025-08-07 \| budget=99999 vs HAL Generalist Agent (o4-mini-2025-04-16 low) \| o4-mini-2025-04-16 \| budget=99999,reasoning_effort=low | +0.012 | [-0.073, +0.103] | 0.18 | 0.584 | 0.127 | no | 0.37 | Supported |
| HAL Generalist Agent (gpt-5-2025-08-07) \| gpt-5-2025-08-07 \| budget=99999 vs HF Open Deep Research (gpt-5-2025-08-07) \| gpt-5-2025-08-07 \| budget=99999 | -0.030 | [-0.110, +0.049] | 0.12 | 0.525 | 0.115 | no | 0.20 | Supported |
| HAL Generalist Agent (o3-2025-04-16) \| o3-2025-04-16 \| budget=99999,reasoning_effort=medium vs HF Open Deep Research (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999 | +0.000 | [-0.073, +0.073] | 0.12 | 0.481 | 0.105 | no | 0.47 | Supported |
| HAL Generalist Agent (o3-mini-2025-01-31 high) \| o3-mini-2025-01-31 \| reasoning_effort=high vs HF Open Deep Research (claude-3-7-sonnet-20250219) \| claude-3-7-sonnet-20250219 \|  | +0.097 | [-0.012, +0.200] | 0.29 | 0.692 | 0.151 | no | 0.03 | Supported |
| HAL Generalist Agent (o3-mini-2025-01-31 high) \| o3-mini-2025-01-31 \| reasoning_effort=high vs HF Open Deep Research (o4-mini-2025-04-16 low) \| o4-mini-2025-04-16 \| reasoning_effort=low | -0.012 | [-0.103, +0.079] | 0.17 | 0.595 | 0.130 | no | 0.37 | Supported |
| HAL Generalist Agent (o3-mini-2025-01-31 low) \| o3-mini-2025-01-31 \| reasoning_effort=low vs HF Open Deep Research (claude-3-7-sonnet-20250219 high) \| claude-3-7-sonnet-20250219 \| reasoning_effort=high | -0.018 | [-0.115, +0.079] | 0.19 | 0.639 | 0.139 | no | 0.33 | Supported |
| HAL Generalist Agent (o4-mini-2025-04-16 high) \| o4-mini-2025-04-16 \| reasoning_effort=high vs HF Open Deep Research (gpt-4.1-2025-04-14) \| gpt-4.1-2025-04-14 \|  | +0.042 | [-0.055, +0.139] | 0.23 | 0.647 | 0.141 | no | 0.19 | Supported |
| HAL Generalist Agent (o4-mini-2025-04-16 high) \| o4-mini-2025-04-16 \| reasoning_effort=high vs HF Open Deep Research (o4-mini-2025-04-16 high) \| o4-mini-2025-04-16 \| reasoning_effort=high | -0.012 | [-0.103, +0.079] | 0.17 | 0.595 | 0.130 | no | 0.36 | Supported |
| HAL Generalist Agent (o4-mini-2025-04-16 low) \| o4-mini-2025-04-16 \| budget=99999,reasoning_effort=low vs HF Open Deep Research (claude-opus-4) \| openrouter/anthropic/claude-opus-4 \| budget=99999 | +0.006 | [-0.091, +0.103] | 0.21 | 0.639 | 0.139 | no | 0.43 | Supported |
| HF Open Deep Research (claude-opus-4.1 high) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic,reasoning={'max_tokens': 4096} vs HF Open Deep Research (deepseek-ai/DeepSeek-R1) \| together_ai/deepseek-ai/DeepSeek-R1 \|  | +0.006 | [-0.061, +0.073] | 0.10 | 0.435 | 0.095 | no | 0.39 | Supported |
| HF Open Deep Research (claude-opus-4.1 high) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999,provider=anthropic,reasoning={'max_tokens': 4096} vs HF Open Deep Research (deepseek-ai/DeepSeek-V3) \| together_ai/deepseek-ai/DeepSeek-V3 \|  | -0.030 | [-0.115, +0.055] | 0.13 | 0.546 | 0.119 | no | 0.21 | Supported |
| HF Open Deep Research (claude-opus-4.1) \| openrouter/anthropic/claude-opus-4.1 \| budget=99999 vs HF Open Deep Research (deepseek-ai/DeepSeek-V3) \| together_ai/deepseek-ai/DeepSeek-V3 \|  | +0.000 | [-0.079, +0.079] | 0.13 | 0.518 | 0.113 | no | 0.47 | Supported |
| HF Open Deep Research (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999 vs HF Open Deep Research (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999,reasoning_effort=high | +0.000 | [-0.061, +0.061] | 0.08 | 0.413 | 0.090 | no | 0.47 | Supported |
| HF Open Deep Research (claude-sonnet-4.5) \| openrouter/anthropic/claude-sonnet-4.5 \| budget=99999,reasoning_effort=high vs HF Open Deep Research (o3-2025-04-16) \| o3-2025-04-16 \|  | -0.018 | [-0.103, +0.067] | 0.14 | 0.546 | 0.119 | no | 0.31 | Supported |
| HF Open Deep Research (gemini-2.0-flash) \| gemini/gemini-2.0-flash \|  vs HF Open Deep Research (o3-mini-2025-01-31 high) \| o3-mini-2025-01-31 \| reasoning_effort=high | +0.012 | [-0.055, +0.079] | 0.10 | 0.442 | 0.096 | no | 0.33 | Supported |

Win shares are shares of shared tasks; the bootstrap share (in audit.json) is the fraction of resamples in which the first configuration's mean exceeds the second's — a bootstrap share, not a posterior probability. Design-resolvability is a property of the design at α = 0.05 and 80% power, not a guarantee about the realized data.

## Gate 3 — Validity for the decision

**difficulty** (status Supported): re-declaring the estimand as the stratum-macro average reorders 7 configurations (max shift 2; 4 discordant pairs). Leave-one-stratum-out moves the median configuration's score across a range of 0.301 and reverses 25 adjacent pairs under some single exclusion. No weighting is privileged as correct; the sensitivity is the finding.

## Planning — the cost of resolution (scenario analysis)

Resolving δ = 0.05 at 80% power requires ≈995 tasks at the median adjacent-pair σ_d (0.563; IQR 0.500–0.605).
At the declared unit cost: ≈$28,370 total (≈$23,665 incremental beyond the current design), order-of-magnitude only.

Assumptions: sigma_d is estimable from the pilot's paired differences and carries to future tasks; future tasks are comparable to the pilot's task population; costs extrapolate at the declared unit price (order-of-magnitude only); task dependence is not severe enough to break the normal-approximation calculation.

## Methods & assumptions

Task-level cluster bootstrap (tasks resampled, all runs of a task carried together), percentile intervals, seed and resample count recorded in manifest.json. Intervals concern the task universe; the released task set itself is a census. Full statement: docs/statistical-contract.md and docs/assumptions.md. This report's manifest (audit.json) records input hash, versions, parameters and data summary — hashes and metadata only, no raw results.
