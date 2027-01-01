# Implementation Plan: Text Document Ingestion

**Branch**: `001-text-document-ingestion` | **Date**: 2026-12-31 | **Spec**: [spec.md](./spec.md)

## Summary

Provide a reusable loader for direct-child TXT files in `data/text/`, plus a focused `src/main.py`
application entry point that orchestrates loading and reports document counts, source metadata, and
content previews. The loader uses LangChain Community `TextLoader` with strict UTF-8 decoding,
preserves source metadata, skips empty files with source-specific warnings, and continues past
individual file read failures. A missing input directory raises an actionable `FileNotFoundError`.

## Technical Context

**Language/Version**: Python 3.10+; current project environment is Python 3.15.2

**Primary Dependencies**: `langchain-community` (`TextLoader`), `langchain-core` (`Document`);
both are already declared in `requirements.txt` without version pins

**Storage**: Local filesystem; input directory is `data/text/`

**Testing**: `pytest` with `unittest.TestCase` tests and temporary directories; no external services

**Packaging**: Setuptools src-layout package discovery via `pyproject.toml`; editable installs use
`python -m pip install -e ".[test]"`

**Target Platform**: Cross-platform Python; development environment is Windows

**Project Type**: Installable Python project with a `src/` source root and an `ingestion` package

**Performance Goals**: No throughput target is specified; process files sequentially and avoid loading files outside the configured directory

**Constraints**: Use LangChain Community `TextLoader`; UTF-8 decoding is strict; discover only
direct-child `.txt` files; retain source metadata; report empty and unreadable files without losing
valid sibling documents

**Scale/Scope**: One configured input directory and its direct child text files; no recursive scan,
interactive CLI, UI, other ingestion formats, chunking, embeddings, vector stores, or RAG processing

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

- **Modular Architecture**: PASS. Keep filesystem discovery and per-file loading behind one reusable
  loader module; return LangChain `Document` objects through an explicit function contract.
- **Maintainability and Simplicity**: PASS. Use standard path handling and a focused function; do
  not add a new runtime dependency or general ingestion framework.
- **Explicit Error Handling**: PASS. Raise for a missing input directory; include each failing
  source in a warning and continue processing valid sibling files. Strict UTF-8 errors are not
  silently replaced.
- **Automated Testing**: PASS. Use deterministic offline unit tests for success, metadata, empty
  input, missing directory, decoding failure, and mixed inputs.
- **Documentation**: PASS. Document the public loader contract and provide a runnable quickstart.
- **Technology Constraints**: PASS. Use Python, LangChain Community, and LangChain Core as required.

**Pre-Research Gate**: PASS. No conflicts with constitutional requirements identified.

## Project Structure

### Documentation (this feature)

```text
specs/001-text-document-ingestion/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── text-loader.md
└── tasks.md             # Created by /speckit-tasks, not this command
```

### Source Code (repository root)

```text
src/
├── main.py
└── ingestion/
│   ├── __init__.py
│   └── loaders/
│       ├── __init__.py
│       └── text_loader.py  # Reusable directory-level loader
└── main.py                 # Application orchestration entry point
tests/
├── __init__.py
└── ingestion/
    ├── __init__.py
    ├── test_main.py
    └── test_text_loader.py
data/
└── text/                   # Existing input directory
pyproject.toml              # Setuptools package discovery and pytest configuration
requirements.txt            # Existing broader project dependencies
```

**Structure Decision**: Treat `src/` as the source root, not as an importable package. Install and import the reusable loader as `loaders.text_loader`; keep the entry point at `src/main.py`, tests under `tests/loaders/`, and inputs under the root-level `data/text/`. Setuptools discovers only the `loaders*` packages from `src/`, while pytest adds `src/` to its import path. Other source modules are not moved or changed by this feature.

## Complexity Tracking

No constitution violations identified; no complexity exception is required.

## Post-Design Constitution Check

**Post-Design Gate**: PASS. The data model and loader contract preserve the modular boundary, strict
UTF-8 behavior and source-aware warnings satisfy explicit error handling, the quickstart defines
offline verification, and no runtime dependency beyond the required LangChain packages is added.
