# Reproducible Core Benchmarks (`NaiXueZhang-Studio-Upgrade`)

Run locally with zero external API keys:

```bash
python3 scripts/bench_core.py   # or: make bench
```

## Measured Baseline (`Python 3.13.16 · Linux x86_64`)

| Subsystem | Workload | Measured Result |
| --- | --- | --- |
| `aitag_core.prompt.tokenize_prompt` | 5,000 weighted NAI/Danbooru prompts (46,667 tokens) | **63.07 µs/prompt** (**15,856 prompts/s**) |
| `aitag_core.prompt.normalize_tag` | 50,000 tag normalizations | **4,025,616 ops/s** |
| `aitag_core.draft_store` | 20 TTL-pruned JSON draft saves / reads | **1,608 saves/s** / **19,046 reads/s** |
