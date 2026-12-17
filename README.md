# RSInferSkill

**Turn LLM inference benchmarks into versioned optimization skills that engineers and agents can reuse.**

A faster benchmark leaves a harder question unanswered. When can you trust that configuration again? RSInferSkill links every recommendation to the GPU, model revision, engine, workload and baseline that produced its evidence. Teams can trace why a setting earned promotion, see which regression retired it and export a plan for the next experiment.

![Performance overview with synthetic benchmark data](overview.png)

*The dashboard uses synthetic data. The displayed gains illustrate the workflow.*

## Try the decision loop

Open [index.html](index.html) locally in a modern browser or serve the repository with `python -m http.server 3000 --bind 127.0.0.1` and visit http://127.0.0.1:3000. The app has no runtime dependencies.

1. In **Demo data**, open **Skill history** and inspect run **EXP-1013**. Decode throughput rose 35%, yet the version was retired because correctness failed.
2. Compare **EXP-1015** and **EXP-1016**. Two passing runs promoted a Prefill configuration with a chunk size of 4096.
3. Open **Skills → Prefill → Generate plan**. Export the JSON to inspect the parameters, baseline and supporting run IDs.
4. Use **Import runs** to evaluate your own paired measurements. Use **Experiments → Export runs** to back up the selected environment.

## What the nine skills do

| Layer | Decision |
| --- | --- |
| Diagnose | Prioritize memory pressure, time to first token or time per output token from baseline measurements. |
| Prefill and Decode | Plan chunk size and sequence concurrency experiments for long prompts and sustained generation. |
| KV Cache and Parallelism | Compare cache capacity, precision and layout choices or tensor, expert, pipeline and data parallel settings. |
| Speculative and Hardware | Record draft model, lookahead and GPU precision choices in reproducible plans. |
| Validation | Reject speedups that compromise correctness, long-context stability or secondary performance metrics. |
| Meta-Skill | Replay ordered trials, identify repeated parameter sets and maintain a version history for each skill. |

## Promotion policy

A run must improve throughput by **at least 3%**. Time to first token, time per output token, GPU memory utilization and startup time may each increase by **at most 5%**. Correctness and long-context stability must both pass.

Two passing trials of the same configuration activate a version and archive its predecessor. A single failure retires that version. A later retest starts a new version. Promotion compares against the declared baseline, so the newest active version is not necessarily the fastest. Two trials are a screening rule and do not establish statistical significance.

## Bring your own benchmark runner

Paste a JSON object or an array in chronological order. The import dialog includes a template. Supply a unique `id`, the `gpu`, `model`, `engine`, `load` and `baseline` strings, a tuning `skill` from the six planning skills above, a nonempty `params` object and boolean `correct` and `longStable` results.

Both `before` and `after` require positive numeric values for `tps` (tokens/s), `ttft` (ms), `tpot` (ms), `memory` (percent up to 100) and `start` (seconds). Environment fields and all baseline metrics must match exactly for trials to share evidence. Use a consistent reference baseline across repetitions.

The browser stores measured runs locally and keeps built-in examples separate. Export before clearing browser storage. Avoid importing secrets. Environment labels and test outcomes come from the operator.

## Scope and verification

RSInferSkill explores recursive self-improvement at the level of configuration selection. Its rules are fixed. An external runner must map generic parameters to engine flags, run the workload and verify outputs. The app does not launch GPU jobs, deploy changes or rewrite its own algorithms.

To verify navigation, all nine skill actions, version transitions, environment isolation, persistence and mobile layout, run the browser checks with Python and Playwright.

```sh
python -m pip install playwright
python -m playwright install chromium
python smoke.py
```
