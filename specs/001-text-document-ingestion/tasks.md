# Tasks: Text Document Ingestion

**Input**: [Design documents](./)

**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [research.md](./research.md), [data-model.md](./data-model.md), [contracts/](./contracts/)

**Tests**: Unit tests are included because the feature specification explicitly requires them. Use standard-library `unittest` with temporary local files; no network services are needed.

**Organization**: Tasks are grouped by the prioritized user stories in the feature specification.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Tasks that touch different files and have no dependency on incomplete tasks can run in parallel.
- **[Story]**: User-story label corresponding to `spec.md`.
- Every task description names the exact file to create, change, or validate.

## Phase 1: Setup

**Purpose**: Configure the installable src-layout package and test discovery.

- [x] T001 Configure setuptools package discovery, runtime/test extras, and pytest's `src/` import path in `pyproject.toml`; add package initializers in `src/loaders/__init__.py`, `src/loaders/loaders/__init__.py`, `tests/__init__.py`, and `tests/loaders/__init__.py`, and place the existing entry point at `src/main.py`.

---

## Phase 2: Foundational

**Purpose**: Shared blocking prerequisites for user stories.

No separate foundational tasks are required. The feature uses the existing LangChain dependencies and filesystem layout; the core loader is implemented as the first story increment.

---

## Phase 3: User Story 1 - Ingest Text Files (Priority: P1) - MVP

**Goal**: Load direct-child TXT files as UTF-8 LangChain documents with original source identity.

**Independent Test**: With a temporary directory containing valid UTF-8 text files, verify unchanged text, preserved `metadata["source"]`, case-insensitive `.txt` matching, deterministic ordering, and exclusion of nested or unrelated files.

### Tests and Documentation

- [x] T002 [P] [US1] Add `unittest` cases for valid UTF-8 text, Unicode preservation, source metadata, case-insensitive TXT discovery, deterministic ordering, and direct-child-only discovery in `tests/loaders/test_text_loader.py`.
- [x] T003 [P] [US1] Document the reusable TXT ingestion capability, package import path, supported input location, UTF-8 behavior, source metadata, and test commands in `README.md`.

### Implementation

- [x] T004 [US1] Move the existing `load_text_files(directory=Path("data/text"))` implementation to `src/loaders/text_loader.py` without changing its behavior; follow `data-model.md` definitions for `Text Source.path` (direct-child TXT path), `Text Source.content` (strict UTF-8 text), and `Loaded Text Document.metadata.source` (originating path), and the interface in `contracts/text-loader.md`.
- [x] T008 [US1] Add mocked-loader unit tests for document count, source metadata, 200-character previews, empty results, and ingestion failures in `tests/loaders/test_main.py`.
- [x] T009 [US1] Implement `src/main.py` as logging-based application orchestration that calls `loaders.text_loader.load_text_files` for `data/text/` without duplicating loader logic; document the module command in `README.md` and `specs/001-text-document-ingestion/quickstart.md`.

**Checkpoint**: User Story 1 is independently verifiable with the valid-input unit tests.

---

## Phase 4: User Story 2 - Receive Clear Outcomes for Invalid Inputs (Priority: P2)

**Goal**: Report missing directories clearly and skip empty or unreadable individual sources without losing valid siblings.

**Independent Test**: With temporary inputs covering a missing directory, empty and whitespace-only files, invalid UTF-8, and mixed valid/invalid siblings, verify the specified exception, source-specific warnings, and returned valid documents.

### Tests

- [x] T005 [US2] Add `unittest` cases for missing directories, empty and whitespace-only files, strict decoding failures, source-specific warnings, and continued loading of valid siblings in `tests/loaders/test_text_loader.py`.

### Implementation

- [x] T006 [US2] Preserve the existing missing-directory, non-directory, blank-file, and per-file error handling in `src/loaders/text_loader.py`; ensure `Text Source.read outcome` and `Loaded Text Document.page_content` remain as defined in `data-model.md`.

**Checkpoint**: User Stories 1 and 2 pass their focused offline unit tests.

---

## Phase 5: Polish and Cross-Cutting Validation

**Purpose**: Verify the documented workflow and the complete feature test suite.

- [x] T007 Verify editable installation with `python -m pip install -e ".[test]"`, run `python -m pytest`, and run `python -m unittest discover -s tests/ingestion -v` as documented in `specs/001-text-document-ingestion/quickstart.md`.
- [x] T010 Run `python -m src.main` from the repository root and verify its loaded count, source/preview output, and empty-directory behavior as documented in `specs/001-text-document-ingestion/quickstart.md`.

## Dependencies and Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: T001 configures packaging, package initializers, and the source-root entry point; it blocks import-based story tasks.
- **Foundational (Phase 2)**: No tasks; no shared infrastructure is needed before the loader work.
- **User Story 1 (Phase 3)**: Starts after T001. T002 must precede T004 so the core behavior is tested before implementation; T003 is independent and can run alongside T002 or T004. T008 precedes T009; T010 follows T009.
- **User Story 2 (Phase 4)**: Depends on User Story 1 because it verifies the same reusable loader in `src/loaders/text_loader.py`. T005 precedes T006.
- **Polish (Phase 5)**: T007 verifies the loader package; T010 depends on T009.

### User Story Dependencies

- **User Story 1 (P1)**: Depends only on setup; delivers the MVP loader for valid files.
- **User Story 2 (P2)**: Builds on the User Story 1 loader interface; complete US1 first.

### Parallel Opportunities

- T002 and T003 can run in parallel because they touch separate files and neither depends on the other.
- T004 can begin after T002 is complete while T003 is still underway.
- No tasks within User Story 2 are parallelizable: its tests precede implementation in the same loader contract, and both tasks edit `tests/loaders/test_text_loader.py` or `src/loaders/text_loader.py` respectively.

## Parallel Example: User Story 1

```text
Task: T002 Add tests in tests/loaders/test_text_loader.py
Task: T003 Update README.md
```

After T002 is complete, T004 may begin; T003 can proceed independently.

## Implementation Strategy

### MVP First (User Story 1)

1. Complete T001 package setup.
2. Complete T002 and T003 in parallel.
3. Complete T004 and verify User Story 1 independently.
4. Stop at the MVP checkpoint if only valid text ingestion is needed.

### Incremental Delivery

1. Complete User Story 1 and validate successful text loading and source metadata.
2. Add User Story 2 error and empty-file behavior, then validate both stories.
3. Run T007 to verify editable installation and both test runners.

## Notes

- Every task follows the checklist format and names its affected files.
- Test tasks are included because the feature specification explicitly requests unit tests.
- Constrained data-model fields are cited at implementation tasks: `Text Source.path`, `Text Source.content`, `Text Source.read outcome`, `Loaded Text Document.page_content`, and `Loaded Text Document.metadata.source`.
- `pyproject.toml` declares the installable package's LangChain runtime dependencies and optional pytest dependency; `requirements.txt` remains unchanged for broader project dependencies.
