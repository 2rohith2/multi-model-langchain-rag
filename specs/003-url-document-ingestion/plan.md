# Implementation Plan: URL Document Ingestion

**Branch**: `003-url-document-ingestion` | **Date**: 2027-01-01 | **Spec**: [spec.md](./spec.md)

## Summary

Add a reusable `load_url_documents()` function in `src/loaders/url_loader.py`. It will read only
`data/web/urls.txt` as strict UTF-8, ignore blank lines, validate HTTP(S) addresses, and pass each
URL independently to LangChain Community `WebBaseLoader`. Returned documents will retain the loader's
source metadata. Missing files, empty lists, malformed lines, and fetch failures will be handled
without silently claiming success or preventing later valid URLs from loading.

## Technical Context

**Language/Version**: Python 3.10+; current project environment uses Python 3.15.2

**Primary Dependencies**: LangChain Community `WebBaseLoader`, LangChain Core `Document`,
`beautifulsoup4`/BeautifulSoup parsing support, `requests`, and Python standard-library `pathlib`

**Storage**: UTF-8 text file at project-root `data/web/urls.txt`; no database or cache

**Testing**: pytest under `tests/`; unit tests mock `WebBaseLoader` or network behavior and use
local temporary files

**Target Platform**: Cross-platform Python application; development environment is Windows

**Project Type**: Reusable module in the existing `src/loaders/` package with offline unit tests

**Performance Goals**: No throughput target; process each URL sequentially and preserve list order

**Constraints**: Read only `data/web/urls.txt`; one link per nonblank line; strict UTF-8; one
network request/loader call per listed URL; isolate malformed, unreachable, or failed URLs

**Scale/Scope**: Small local URL list; no URL discovery, crawling, retries policy, embedding, vector
storage, or RAG orchestration

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

- **Modular Architecture**: PASS. Keep URL-list parsing and page loading behind
  `src/loaders/url_loader.py`; leave text and PDF loaders unchanged.
- **Maintainability and Simplicity**: PASS. Use a small function, standard `pathlib`, and existing
  LangChain Community integration; do not add a crawler or framework abstraction.
- **Explicit Error Handling**: PASS. Raise for a missing file, return an empty list for an empty
  file, and log malformed URLs or per-address loader failures while continuing.
- **Automated Testing**: PASS. Mock `WebBaseLoader` and filesystem/network boundaries in pytest.
- **Documentation**: PASS. Add a runnable quickstart and update only the supported-loader documentation.
- **Technology Constraints**: PASS. Use Python and LangChain Community as required.

**Pre-Research Gate**: PASS. No constitutional conflicts identified.

## Project Structure

### Documentation (this feature)

```text
specs/003-url-document-ingestion/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── url-loader.md
└── tasks.md              # Created by /speckit-tasks
```

### Source Code (repository root)

```text
src/
├── main.py
└── loaders/
    ├── __init__.py
    ├── text_loader.py
    ├── pdf_loader.py
    └── url_loader.py

data/
└── web/
    └── urls.txt

tests/
└── loaders/
    ├── test_text_loader.py
    ├── test_pdf_loader.py
    └── test_url_loader.py

pyproject.toml
requirements.txt
```

**Structure Decision**: Follow the existing `src/loaders/` package and `tests/loaders/` test area. Add
one `url_loader.py` module and one URL test module. Do not modify text/PDF loaders or application
RAG components.

## Complexity Tracking

No constitution violations identified; no complexity exception is required.

## Post-Design Constitution Check

**Post-Design Gate**: PASS. The URL contract keeps one loader module, preserves source metadata,
isolates malformed or unreachable addresses, uses mocked offline tests, and adds no downstream RAG
behavior. BeautifulSoup support must remain an explicit project dependency for real web parsing.
