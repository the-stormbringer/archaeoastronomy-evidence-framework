# Archaeoastronomy Evidence Framework

A public code-development workspace for reusable evidence-processing and validation utilities. It is under development, not a scientifically validated framework.

This repository contains reusable code, synthetic tests, technical requirements and contributor instructions. Research datasets, findings, scientific roadmaps, source dossiers, manuscripts, figures, publication plans and private discussions are not distributed here. See [the public/private boundary](docs/PUBLIC_PRIVATE_BOUNDARY.md).

## Current implementation

`framework/comparison.py` provides CSV comparison with explicit per-table/per-column absolute tolerances. Its tests use invented values. It is a software primitive, not an archaeological uncertainty model or complete analysis engine. Private case pipelines have not been converted into a general public runner; see the [technical backlog](docs/TECHNICAL_BACKLOG.md).

## Development

Python 3.13; current utilities use only the standard library.

```sh
python scripts/check_public_boundary.py
python -m unittest discover -s tests -v
```

Start with [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), and [the handoff template](docs/templates/TASK_HANDOFF.md). No private inputs are needed for these checks. Public code tests do not validate any research case.

See [RIGHTS.md](RIGHTS.md) for licence scope. No blanket software licence is granted by this repository.
