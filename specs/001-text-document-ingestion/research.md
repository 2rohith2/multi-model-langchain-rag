# Research: Text Document Ingestion

## Decisions

### Loader boundary

- **Decision**: Place the reusable `load_text_files(directory=Path("data/text"))` function in `src/loaders/text_loader.py` and return `list[Document]`.
- **Rationale**: The project now uses a `src/` source root and installable `loaders` package; LangChain Core `Document` is the downstream document abstraction. A directory-level function isolates discovery and per-file handling from callers.
- **Alternatives considered**: A class-based loader or a generic multi-format framework. Neither is needed for one input format and one operation.

### File discovery

- **Decision**: Inspect only regular direct children of the selected directory, filter suffixes case-insensitively for `.txt`, and process paths in sorted order.
- **Rationale**: This matches the feature scope, avoids unexpectedly ingesting nested or unrelated files, and makes output order deterministic.
- **Alternatives considered**: Recursive discovery or filesystem iteration order. Recursive discovery exceeds scope; iteration order is not guaranteed.

### Encoding and source metadata

- **Decision**: Construct LangChain Community `TextLoader` for each file with `encoding="utf-8"` and `autodetect_encoding=False`; retain the returned `Document` and its `metadata["source"]` value.
- **Rationale**: The installed `TextLoader` defaults to the system encoding when no encoding is specified. With autodetection disabled, decode failures raise `RuntimeError` chained from `UnicodeDecodeError`. The loader sets the source metadata to the path passed to it.
- **Alternatives considered**: Automatic encoding detection or manual text reading. Detection would violate strict UTF-8 behavior; manual reading would bypass the explicitly required loader.

### Empty and unreadable files

- **Decision**: Treat empty and whitespace-only document content as empty, log a source-specific warning, and omit that document. Log a source-specific warning for a per-file read/decode failure and continue with sibling files. Raise `FileNotFoundError` when the configured input directory does not exist; let directory-enumeration errors surface with their original context.
- **Rationale**: Empty or blank documents have no useful text, while one bad source must not discard valid sibling documents. A missing required directory is a configuration/input failure, not a successful empty ingestion.
- **Alternatives considered**: Stop the entire batch on any bad file, silently skip failures, or return a custom result type. Batch failure conflicts with mixed-input behavior; silent skipping hides failures; a custom result type adds API complexity when source-specific warnings and returned documents satisfy the current contract.

### Unit testing

- **Decision**: Use Python's standard-library `unittest` and temporary directories with real local files; do not add a test-framework dependency.
- **Rationale**: The repository has no existing test framework or test configuration, and the feature can be fully verified offline with standard-library temporary-file and log assertions.
- **Alternatives considered**: `pytest` would offer convenient fixtures but is not installed or declared in the target environment; adding it is unnecessary for this focused test suite.

## Repository Evidence

- The repository keeps `data/text/` at its root and stores the text loader under `src/loaders/`. Tests for ingestion live under `tests/loaders/`.
- `requirements.txt` already declares `langchain-community`, `langchain-core`, and `langchain-text-splitters`, without version pins.
- The target `mrag-env` is Python 3.15.2 and currently contains pip but not the project requirements. The project does not declare a minimum Python version.
- A separate workspace environment has LangChain Community 0.4.2 and LangChain Core 1.9.4 installed. The inspected Community package declares Python >=3.10.
- The inspected `TextLoader` accepts a `str` or `Path`, supports explicit `encoding` and `autodetect_encoding`, raises `RuntimeError` chained from decode/read exceptions, returns one `Document`, and sets metadata to `{"source": str(file_path)}`. It returns a document for an empty file, so the wrapper must filter empty content.

## Unresolved Items

None. Scope and failure outcomes are defined in the feature specification and the decisions above; no clarification marker remains.
