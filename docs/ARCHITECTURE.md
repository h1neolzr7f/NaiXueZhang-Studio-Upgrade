# System Architecture (`NaiXueZhang-Studio-Upgrade`)

```mermaid
flowchart LR
    subgraph Client["Web / Desktop Workspace (React + TypeScript)"]
        UI["Gallery Browser · Prompt Studio · Batch Queue · Post-Process"]
    end

    subgraph Backend["Local FastAPI Server (server.py · 127.0.0.1:8797)"]
        API["REST & SSE Routes"] --> CORE["aitag_core (prompt · recipe · recognition · draft_store · studio)"]
        API --> QUEUE["Durable Task Queue (SQLite · Freeze Params · No Retry on Unknown Charge)"]
        API --> POST["Optional Local Post-Pipeline (Upscale / Mosaic / Metadata Scrub)"]
    end

    subgraph Data["Local Persistence"]
        DB["SQLite Gallery & Task Index"]
        FS["Local Image Vault & Draft Store (TTL Pruned)"]
    end

    UI <-->|HTTP / SSE| API
    CORE --> DB
    CORE --> FS
    QUEUE --> DB
```

## Key Reliability & Engineering Guarantees

- **Paid-Generation Safety**: Parameters are frozen at enqueue time; tasks whose billing outcome is ambiguous are never blindly retried (see `PRODUCT.md` and contract tests).
- **Modular `aitag_core` Domain Layer**: Prompt tokenization (`aitag_core.prompt`), character-candidate remixing (`aitag_core.recipe`), TTL-pruned draft persistence (`aitag_core.draft_store`), and storage adapters are isolated from HTTP routing and verified by 160+ test modules.
- **Cross-Platform Packaging**: Supports both Windows one-click portable bundles (`START_GALLERY.bat`) and Linux/Docker deployment (`make docker-up`). Reproducible core benchmarks live in [BENCHMARKS.md](BENCHMARKS.md).
