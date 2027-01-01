# Research: URL Document Ingestion

## Decisions

### URL source file

- **Decision**: Read exactly `data/web/urls.txt`, decode it as strict UTF-8, ignore blank lines, and treat one nonblank line as one URL.
- **Rationale**: This implements the user's single-file constraint and keeps URL-list parsing independent from web fetching.
- **Alternatives considered**: Discovering any file under `data/web/` or supporting comma-separated URLs would violate the single-file contract.

### Address validation

- **Decision**: Require an absolute HTTP or HTTPS URL with a nonempty host. Strip surrounding whitespace from each line, preserve the original address for loader and metadata use after validation, and log malformed lines without stopping later entries.
- **Rationale**: `WebBaseLoader` does not need a pre-loader parser for network behavior, but URL syntax validation prevents clearly malformed entries from triggering requests. Duplicate addresses remain separate entries and preserve list order.
- **Alternatives considered**: Passing arbitrary strings directly into `WebBaseLoader` or deduplicating addresses. The former shifts validation into network code; deduplicating changes the user's listed processing semantics.

### Loader boundary

- **Decision**: For each validated URL, construct `WebBaseLoader(web_paths=[url], continue_on_failure=False, raise_for_status=True, show_progress=False)` and call `load()` inside an individual exception boundary.
- **Rationale**: This uses LangChain Community `WebBaseLoader`, keeps each address isolated, preserves the loader's page metadata, and makes HTTP status failures visible instead of silently continuing.
- **Alternatives considered**: Passing the full list to one loader. That would make success/failure behavior less explicit and harder to isolate by source URL.

### Source metadata

- **Decision**: Preserve each document returned by `WebBaseLoader`; do not rewrite `metadata`. `WebBaseLoader` constructs `metadata["source"]` from the requested URL.
- **Rationale**: The implementation evidence confirms the loader already uses the URL as source metadata and may add title, description, or language metadata.
- **Alternatives considered**: Replacing metadata with a local source would reduce provenance and duplicate loader behavior.

### Missing and empty files

- **Decision**: Raise `FileNotFoundError` if `data/web/urls.txt` is absent. If strict UTF-8 decoding fails, raise a source-specific `UnicodeDecodeError`/related read error. For an existing file with no nonblank lines, return an empty list without constructing or invoking a loader.
- **Rationale**: A missing required file is configuration failure, while an empty list is a valid no-work result. Strict decoding avoids silently replacing text.
- **Alternatives considered**: Returning an empty list for a missing file would hide a required configuration problem; replacing invalid UTF-8 bytes would violate strict text handling.

### Unit testing

- **Decision**: Use pytest mocks for `loaders.url_loader.WebBaseLoader`, generate temporary UTF-8 URL-list files, and never make live HTTP requests.
- **Rationale**: Unit tests can verify URL parsing, missing/empty files, source metadata, malformed lines, and per-URL continuation deterministically.
- **Alternatives considered**: Live integration tests would make routine validation depend on external availability and violate offline unit-test requirements.

## Repository Evidence

- `src/loaders/` contains text and PDF loader modules and `src/loaders/__init__.py`.
- Tests live under `tests/loaders/`, and pytest already discovers `tests/`.
- `beautifulsoup4` is declared in `requirements.txt`, but Pytest research in the project environment must install it before live `WebBaseLoader` parsing. Tests mock the loader and do not need BeautifulSoup at runtime.
- The inspected `WebBaseLoader` constructor accepts `web_paths`, `raise_for_status`, `continue_on_failure`, and `show_progress`; `lazy_load()` scrapes each path and `_build_metadata()` sets `metadata["source"]` to that URL.

## Unresolved Items

None. Scope, one-link-per-line parsing, missing/empty behavior, and per-address error isolation are defined.
