# Research: PDF Document Ingestion

## Decisions

### Loader location and API

- **Decision**: Implement `load_pdf_files(directory=Path("data/pdf")) -> list[Document]` in `src/loaders/pdf_loader.py`.
- **Rationale**: The repository already groups loaders in `src/loaders/`, and the requested function returns the existing LangChain Core `Document` abstraction. A dedicated PDF module keeps the text loader unchanged and makes the new capability reusable.
- **Alternatives considered**: A generic multi-format loader or placing the PDF function in the text-loader module. Both mix unrelated responsibilities and violate the requested module boundary.

### Discovery and ordering

- **Decision**: Validate the input directory, enumerate only direct-child regular files, match `.pdf` case-insensitively, and sort candidates before processing.
- **Rationale**: This meets the bounded `data/pdf/` scope, ignores unrelated and nested sources, and makes returned document order deterministic.
- **Alternatives considered**: Recursive traversal or raw filesystem iteration order. Recursion exceeds the stated scope, and iteration order is not a stable contract.

### Page extraction and provenance

- **Decision**: Use `PyMuPDFLoader` in page mode, call `load()` per PDF, and append the returned page documents to one combined list without rewriting their metadata.
- **Rationale**: The inspected LangChain Community 0.4.2 implementation returns one document per page in page mode. It sets `metadata["source"]` and `metadata["page"]`; the page number is the PyMuPDF zero-based page index. Preserving it avoids off-by-one changes and retains the requested provenance.
- **Alternatives considered**: Whole-document mode loses page-level document boundaries; renumbering page metadata risks altering the original index; manual parsing bypasses the explicitly required loader.

### Per-file failures

- **Decision**: Wrap construction and `load()` for each candidate PDF in an individual exception boundary. Log the source and error for a corrupt/unreadable file, skip that PDF as a unit, and continue to its siblings. Raise `FileNotFoundError` if the input directory is absent; return an empty list when it exists but has no matching PDFs.
- **Rationale**: PyMuPDF raises `FileDataError` (a `RuntimeError`) for corrupt documents and `EmptyFileError` for empty files. Catching around each `load()` isolates a failed PDF while preserving atomic per-file behavior; `load()` does not return partial pages if a later page fails.
- **Alternatives considered**: Catching around the whole directory batch would discard later valid files; keeping pages yielded before a late error would make a corrupt source partially ingested. Both conflict with clear per-file outcomes.

### Test and package configuration

- **Decision**: Add pytest coverage at the user-requested `test/loaders/test_pdf_loader.py`, add `test/` to pytest's configured search paths, include `loaders*` in setuptools package discovery, and declare PyMuPDF in `pyproject.toml` runtime dependencies.
- **Rationale**: Existing pytest configuration only discovers `tests/`, and existing setuptools discovery includes `ingestion*` but not the actual `src/loaders` package. `requirements.txt` already lists `pymupdf`, but editable/build installs use `pyproject.toml` metadata.
- **Alternatives considered**: Move tests to `tests/loaders/` or rely on local `PYTHONPATH`. The requested test path is kept, and explicit package/test discovery makes both installation and pytest collection reproducible.

## Repository Evidence

- The live source tree contains `src/loaders/text_loader.py` and `src/loaders/__init__.py`; no PDF loader exists. The text loader remains unchanged.
- Existing tests are under `tests/loaders/`; the user explicitly requests the new PDF suite under `test/loaders/`.
- `pyproject.toml` uses setuptools with `src/` as the package root, but currently includes only `ingestion*` and pytest searches only `tests/`.
- `requirements.txt` already declares `pymupdf` and `langchain-community`; `pyproject.toml` does not yet declare `pymupdf` as a project dependency.
- The active project virtual environment has LangChain Community but not PyMuPDF installed. The inspected adjacent environment has LangChain Community 0.4.2 and PyMuPDF 1.28.2.
- In the inspected loader, page mode preserves source metadata and `page` as a zero-based index. PyMuPDF reports corrupt/empty inputs through `FileDataError`/`EmptyFileError`, both covered by a per-file failure boundary.

## Unresolved Items

None. The requested behavior, page-number convention, input boundary, error isolation, test path, and package/test discovery changes are defined above.
