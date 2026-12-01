#!/usr/bin/env python3
"""Reproducible local core benchmark for NaiXueZhang-Studio-Upgrade (zero API keys)."""
from __future__ import annotations

import json
import platform
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from aitag_core.draft_store import get_studio_draft, save_studio_draft
from aitag_core.prompt.tokenizer import normalize_tag, tokenize_prompt


SAMPLE_PROMPTS = [
    "1girl, solo, {best quality}, [[amazing quality]], 2::cinematic lighting::, silver hair, school uniform, sunset rooftop, depth of field, very aesthetic",
    "2girls, multiple girls, (blue hair:1.2), (white dress:0.9), holding hands, flower field, dappled sunlight, lens flare, painterly anime",
    "1girl, witch hat, glowing lantern, night library, floating books, volumetric rays, intricate details, 1.5::masterpiece::, sharp focus",
]


def main() -> None:
    # 1. Prompt tokenizer throughput
    for p in SAMPLE_PROMPTS:
        tokenize_prompt(p)
    tok_iters = 5000
    t0 = time.perf_counter()
    total_tokens = 0
    for i in range(tok_iters):
        toks = tokenize_prompt(SAMPLE_PROMPTS[i % len(SAMPLE_PROMPTS)])
        total_tokens += len(toks)
    tok_s = time.perf_counter() - t0

    # 2. Tag normalizer throughput
    raw_tags = ["  Silver_Hair  ", "School Uniform (Blue)", "cinematic_lighting", "VERY AESTHETIC"]
    norm_iters = 50000
    t0 = time.perf_counter()
    for i in range(norm_iters):
        normalize_tag(raw_tags[i % len(raw_tags)])
    norm_s = time.perf_counter() - t0

    # 3. Studio draft store persistence (save + read)
    with tempfile.TemporaryDirectory(prefix="nxz-bench-") as tmp:
        draft_iters = 20
        ids: list[str] = []
        t0 = time.perf_counter()
        for i in range(draft_iters):
            rec = save_studio_draft(
                {"draft": {"prompt": SAMPLE_PROMPTS[i % len(SAMPLE_PROMPTS)], "seed": 1000 + i, "width": 832, "height": 1216}},
                root=tmp,
            )
            ids.append(rec["draft_id"])
        save_s = time.perf_counter() - t0

        t0 = time.perf_counter()
        for did in ids:
            got = get_studio_draft(did, root=tmp)
            assert got is not None
        read_s = time.perf_counter() - t0

    print(json.dumps({
        "runtime": f"Python {platform.python_version()} ({platform.system()}/{platform.machine()})",
        "prompt_tokenize": {
            "iterations": tok_iters,
            "total_tokens": total_tokens,
            "avg_us": round((tok_s * 1e6) / tok_iters, 2),
            "prompts_per_sec": round(tok_iters / tok_s, 1),
        },
        "tag_normalize": {
            "iterations": norm_iters,
            "ops_per_sec": round(norm_iters / norm_s, 1),
        },
        "draft_store_io": {
            "count": draft_iters,
            "save_ops_sec": round(draft_iters / save_s, 1),
            "read_ops_sec": round(draft_iters / read_s, 1),
        },
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
