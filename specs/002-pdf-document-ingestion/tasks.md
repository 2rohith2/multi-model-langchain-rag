# Tasks: PDF Document Ingestion

**Input**: [Design documents](./)

**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [research.md](./research.md), [data-model.md](./data-model.md), [contracts/](./contracts/), [quickstart.md](./quickstart.md)

**Tests**: pytest tests are included because the feature specification explicitly requires them. Test PDFs are generated locally; no network or model credentials are needed.

**Organization**: Tasks are grouped by the prioritized user stories in the feature specification.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Tasks that touch separate files and have no dependency on incomplete tasks can run in parallel.
- **[Story]**: User-story label corresponding to `spec.md`.
- Every task description includes the exact file path to create, update, or validate.

## Phase 1: Setup

**Purpose**: Make the `src/loaders` package installable and configure the requested pytest directory.

- [x] T001 Update `pyproject.toml` to declare `pymupdf` as a runtime dependency, include `loaders*` in setuptools package discovery without removing `ingestion*`, and configure pytest to search both `test/` and `tests/`.

---

## Phase 2: Foundational

**Purpose**: Shared blocking prerequisites.

No separate foundational tasks are required; T001 establishes the package and test discovery needed by both user stories.

---

## Phase 3: User Story 1 - Ingest PDF Pages (Priority: P1) - MVP

**Goal**: Load multiple direct-child PDF files and return page documents with source and original page metadata while ignoring non-PDF inputs.

**Independent Test**: Generate two valid PDFs with multiple pages in a temporary directory, include a non-PDF file and nested PDF, and verify all and only direct-child PDF pages are returned with exact page content, source identity, and unchanged zero-based page indexes.

### Tests and Documentation

- [x] T002 [P] [US1] Add pytest cases using locally generated multi-page PDF fixtures for combined multi-file results, page text, source/page metadata, case-insensitive `.pdf` matching, deterministic order, and exclusion of non-PDF/nested files in `test/loaders/test_pdf_loader.py`.
- [x] T003 [P] [US1] Document the PDF loader's input folder, page-level results and metadata, and test command in `README.md`.

### Implementation

- [x] T004 [US1] Implement `load_pdf_files(directory: Path = Path("data/pdf")) -> list[Document]` in `src/loaders/pdf_loader.py` using `Path` discovery and `PyMuPDFLoader` page mode; follow `data-model.md` definitions for `PDF Source.path`, `PDF Page Document.page_content`, `PDF Page Document.metadata.source`, and `PDF Page Document.metadata.page` without rewriting the source path or zero-based page index.

**Checkpoint**: User Story 1 is independently verifiable with valid PDFs and unrelated files.

---

## Phase 4: User Story 2 - Handle Unavailable or Unreadable PDF Inputs (Priority: P2)

**Goal**: Report missing folders clearly, treat empty folders as an empty result, and isolate corrupt files so valid sibling PDFs still load.

**Independent Test**: Verify a missing directory raises an actionable error, an existing empty directory returns `[]`, and a corrupt PDF alongside a valid PDF produces a source-specific warning while preserving the valid PDF's pages.

### Tests

- [x] T005 [US2] Add pytest cases for missing and empty directories, corrupt/empty PDF files, source-specific warnings, and continued loading of valid siblings in `test/loaders/test_pdf_loader.py`.

### Implementation

- [x] T006 [US2] Extend `load_pdf_files` in `src/loaders/pdf_loader.py` to raise `FileNotFoundError` for a missing directory, reject a non-directory path, return an empty list when there are no PDF candidates, and catch/log expected open or parse errors around each PDF's `load()` call before continuing; implement `PDF Source.load outcome` and preserve `PDF Source.page count` behavior as defined in `data-model.md`.

**Checkpoint**: User Stories 1 and 2 pass their focused pytest cases without changing `src/loaders/text_loader.py`.

---

## Phase 5: Polish and Cross-Cutting Validation

**Purpose**: Verify package installation, complete test discovery, and the documented workflow.

- [x] T007 Install the project with `python -m pip install -e ".[test]"`, run `python -m pytest`, and verify the PDF scenarios and expected outcomes in `specs/002-pdf-document-ingestion/quickstart.md`.

## Dependencies and Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: T001 configures the PDF runtime dependency, loader package inclusion, and test discovery.
- **Foundational (Phase 2)**: No separate tasks; depends on T001's package/test configuration.
- **User Story 1 (Phase 3)**: Starts after T001. T002 and T003 can run in parallel; T004 follows T002 and may overlap T003.
- **User Story 2 (Phase 4)**: Depends on the US1 loader interface. T005 precedes T006.
- **Polish (Phase 5)**: T007 depends on both user-story implementations.

### User Story Dependencies

- **User Story 1 (P1)**: Starts after setup and delivers the MVP for valid multi-PDF ingestion and page provenance.
- **User Story 2 (P2)**: Builds on the same loader API to add missing/empty/corrupt-input behavior; complete US1 first.

### Parallel Opportunities

- T002 and T003 can run in parallel because they update separate files and both depend only on T001.
- T004 can begin after T002's tests exist while T003 documentation is in progress.
- Within US2, T005 must finish before T006 because both modify behavior covered by the same PDF test suite.

## Parallel Example: User Story 1

```text
Task: T002 Add pytest PDF fixtures and success/provenance tests in test/loaders/test_pdf_loader.py
Task: T003 Document PDF ingestion usage in README.md
```

After T002 is complete, T004 can proceed while T003 continues independently.

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete T001 package and pytest setup.
2. Complete T002 and T003 in parallel.
3. Complete T004 and validate multi-file page extraction, source/page metadata, and non-PDF exclusion.
4. Stop at the MVP checkpoint if only valid PDF ingestion is needed.

### Incremental Delivery

1. Deliver US1 for valid multi-file PDF ingestion.
2. Add US2 missing/empty/corrupt handling and validate sibling continuation.
3. Complete T007 to verify editable installation and the full pytest suite.

## Notes

- Every task uses the required checkbox, sequential ID, optional parallel/story labels, and an explicit file path.
- Test tasks are included because pytest unit tests are explicitly required by the feature specification.
- Constrained data-model fields are cited in implementing tasks: `PDF Source.path`, `PDF Source.load outcome`, `PDF Source.page count`, `PDF Page Document.page_content`, `PDF Page Document.metadata.source`, and `PDF Page Document.metadata.page`.
- The existing text loader implementation in `src/loaders/text_loader.py` is out of scope and MUST remain unchanged.
