# Tasks: URL Document Ingestion

**Input**: [Design documents](./)

**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [research.md](./research.md), [data-model.md](./data-model.md), [contracts/](./contracts/), [quickstart.md](./quickstart.md)

**Tests**: pytest unit tests are included because the feature specification explicitly requires them. Tests mock WebBaseLoader and network behavior and do not use live websites.

**Organization**: Tasks are grouped by the prioritized user stories in the feature specification.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Tasks that touch separate files and have no dependency on incomplete tasks can run in parallel.
- **[Story]**: User-story label corresponding to `spec.md`.
- Every task includes an exact file path.

## Phase 1: Setup

**Purpose**: Verify the shared URL-loading dependencies and project structure.

- [ ] T001 Verify `beautifulsoup4` is declared for WebBaseLoader HTML parsing and ensure pytest discovers `tests/` in `pyproject.toml` and `requirements.txt`.

---

## Phase 2: Foundational

**Purpose**: Establish shared URL-list and loader prerequisites.

No separate foundational implementation is required. T001 provides the dependencies and test configuration shared by all URL-ingestion stories.

---

## Phase 3: User Story 1 - Ingest Web Pages from the URL List (Priority: P1) - MVP

**Goal**: Read one link per nonblank line from `data/web/urls.txt` and return mocked web documents with URL source metadata.

**Independent Test**: Use a temporary UTF-8 URL list containing one or multiple addresses, mock `WebBaseLoader` results, and verify listed order, page content, source metadata, and that no other files are read.

### Tests and Documentation

- [ ] T002 [P] [US1] Add pytest unit tests for strict UTF-8 reading, blank-line filtering, single and multiple HTTP(S) lines, duplicate address processing, and source metadata in `tests/loaders/test_url_loader.py`.
- [ ] T003 [P] [US1] Document the single `data/web/urls.txt` input, one-link-per-line format, source metadata, and mocked pytest command in `README.md`.

### Implementation

- [ ] T004 [US1] Implement `load_url_documents(url_file: Path = Path("data/web/urls.txt")) -> list[Document]` in `src/loaders/url_loader.py`; validate `URL List.path`, strict UTF-8 `URL List.encoding`, ordered `URL List.entries`, and `Web Page Document.metadata.source` from `data-model.md`, and preserve loader-provided metadata.

**Checkpoint**: User Story 1 independently loads valid listed URLs with source provenance.

---

## Phase 4: User Story 2 - Handle Missing or Empty URL Lists (Priority: P2)

**Goal**: Report missing files, return no work for empty files, and isolate malformed or unreachable addresses without stopping valid siblings.

**Independent Test**: Verify a missing file raises `FileNotFoundError`, an empty or blank-only file makes no loader call, malformed lines are logged and skipped, and a failed URL does not prevent later valid URLs from loading.

### Tests

- [ ] T005 [US2] Add pytest unit tests for missing files, empty and whitespace-only files, strict UTF-8 failure, malformed lines, failed loader calls, and continuation with later valid URLs in `tests/loaders/test_url_loader.py`.

### Implementation

- [ ] T006 [US2] Extend `load_url_documents` in `src/loaders/url_loader.py` to raise `FileNotFoundError` for a missing file, return an empty list for blank-only files, log and skip malformed addresses, and catch/log per-address `WebBaseLoader` failures; implement `URL List.load outcome` and retain `Web Page Document.page_content` and `Web Page Document.metadata.source` as defined in `data-model.md`.

**Checkpoint**: User Stories 1 and 2 pass their offline pytest cases without affecting text or PDF loaders.

---

## Phase 5: Polish and Cross-Cutting Validation

**Purpose**: Verify the complete URL loader workflow and existing loader suite remains unaffected.

- [ ] T007 Run `python -m pip install -e ".[test]"`, run `python -m pytest tests/loaders/test_url_loader.py -v`, and run `python -m pytest` to verify existing loader coverage in `specs/003-url-document-ingestion/quickstart.md`.

## Dependencies and Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: T001 declares/configures shared HTML parsing and test discovery before URL implementation.
- **Foundational (Phase 2)**: No separate tasks; T001 satisfies the shared prerequisite.
- **User Story 1 (Phase 3)**: T002 precedes T004; T003 may run in parallel with T002 and T004.
- **User Story 2 (Phase 4)**: T005 precedes T006 and builds on the US1 loader contract.
- **Polish (Phase 5)**: T007 depends on T004 and T006.

### User Story Dependencies

- **User Story 1 (P1)**: Independent after setup and serves as the MVP.
- **User Story 2 (P2)**: Depends on the US1 URL-list and loader contract, then adds failure behavior.

### Parallel Opportunities

- T002 and T003 can run in parallel because they modify separate files.
- T004 can proceed after T002 while T003 continues.
- US2 tests precede implementation and should remain sequential because both affect `tests/loaders/test_url_loader.py` and `src/loaders/url_loader.py`.

## Parallel Example: User Story 1

```text
Task: T002 Add mocked URL loader tests in tests/loaders/test_url_loader.py
Task: T003 Update README.md
```

After T002 is complete, T004 may begin while T003 remains independent.

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete T001 setup and dependency verification.
2. Complete T002 and T003 in parallel.
3. Complete T004 and validate valid single/multiple URL behavior independently.
4. Stop at the MVP checkpoint if only successful URL loading is needed.

### Incremental Delivery

1. Deliver US1 valid URL-list loading and source metadata.
2. Add US2 missing/empty/malformed/failure behavior.
3. Complete T007 for package and full pytest validation.

## Notes

- Every task follows the required checkbox, sequential ID, optional parallel/story label, and exact file path format.
- Test tasks are included because unit tests are explicitly required.
- Implementing tasks cite `URL List.path`, `URL List.encoding`, `URL List.entries`, `URL List.load outcome`, `Web Page Document.page_content`, and `Web Page Document.metadata.source` from `data-model.md`.
- Existing text and PDF loaders in `src/loaders/` are out of scope and MUST remain unchanged.
