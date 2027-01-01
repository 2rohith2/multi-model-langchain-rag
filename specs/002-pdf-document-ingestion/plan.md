# Implementation Plan: PDF Document Ingestion

**Branch**: `002-pdf-document-ingestion` | **Date**: 2027-01-01 | **Spec**: [spec.md](./spec.md)

## Summary

Add `load_pdf_files()` in `src/loaders/pdf_loader.py` to discover direct-child PDF files under
`data/pdf/`, load each PDF with LangChain Community `PyMuPDFLoader` in page mode, and return the
combined page `Document` objects with the loader's source and page metadata intact. Isolate failures
per PDF so missing input directories fail clearly, empty directories return no documents, and a
corrupt PDF does not prevent valid siblings from loading.

## Technical Context

**Language/Version**: Python 3.10+; project virtual environment uses Python 3.15.2

**Primary Dependencies**: `langchain-community` (`PyMuPDFLoader`), PyMuPDF (`pymupdf`), and
`langchain-core` (`Document`). `requirements.txt` already includes PyMuPDF; `pyproject.toml` must
declare it as a runtime dependency for package installation.

**Storage**: Local filesystem; input directory is project-root `data/pdf/`

**Testing**: pytest; PDF fixtures are generated locally with PyMuPDF. Add coverage in the
user-requested `test/loaders/test_pdf_loader.py`; configure pytest discovery to include `test/` as
well as the existing `tests/` directory.

**Target Platform**: Cross-platform Python; development environment is Windows

**Project Type**: Installable Python project with a `src/` layout and top-level `loaders` package

**Performance Goals**: No throughput target is specified; process PDF files sequentially and one
file at a time to bound open document resources

**Constraints**: Use `PyMuPDFLoader` and PyMuPDF; load only direct-child `.pdf` files, case
insensitively; use page mode; preserve `source` and zero-based `page` metadata; isolate corrupt-file
failures; do not modify text ingestion or add other formats, embeddings, vector stores, or RAG
behavior

**Scale/Scope**: Multiple local PDF files in one directory; no recursive discovery or remote services

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

- **Modular Architecture**: PASS. Keep PDF discovery and per-file loading in the existing
  `src/loaders/` package; do not alter the text loader.
- **Maintainability and Simplicity**: PASS. Reuse one focused directory loader and the existing
  LangChain/PyMuPDF stack; no new abstraction or general ingestion framework is needed.
- **Explicit Error Handling**: PASS. Raise a useful error for a missing directory, return an empty
  collection for an existing directory with no PDFs, and log source-specific failures per file.
- **Automated Testing**: PASS. Use local generated PDF fixtures to cover page metadata and invalid
  input without network or model calls.
- **Documentation**: PASS. Provide a runnable quickstart for installation and pytest validation.
- **Technology Constraints**: PASS. Use Python, LangChain Community `PyMuPDFLoader`, and PyMuPDF as
  required.

**Pre-Research Gate**: PASS. No constitutional conflicts identified.

## Project Structure

### Documentation (this feature)

```text
specs/002-pdf-document-ingestion/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── tasks.md              # Created by /speckit-tasks, not this command
```

### Source Code (repository root)

```text
src/
└── loaders/
    ├── __init__.py
    ├── text_loader.py          # Existing; unchanged
    └── pdf_loader.py           # New PDF directory loader
test/
└── loaders/
    └── test_pdf_loader.py      # New pytest suite, as requested
data/
└── pdf/                        # Existing input directory
pyproject.toml                  # Add PyMuPDF runtime dependency, loaders discovery, test path
requirements.txt                # Already declares pymupdf
```

**Structure Decision**: Follow the existing `src/loaders/` package and leave the text loader
unchanged. Place PDF-specific tests at the explicitly requested `test/loaders/test_pdf_loader.py`;
extend pytest's configured test paths to include both `test/` and the existing `tests/` tree. Extend
setuptools discovery to package `loaders*` without removing the existing `ingestion*` pattern.

## Complexity Tracking

No constitution violations identified; no complexity exception is required.

## Post-Design Constitution Check

**Post-Design Gate**: PASS. Per-file PDF loading preserves the existing loader boundary, source and
page metadata remain unchanged, corrupt-file handling is source-scoped, and the plan adds no
unrequested formats or downstream RAG processing.
