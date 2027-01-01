# Tasks: Audio Document Ingestion

**Input**: [Design documents](./)

**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [research.md](./research.md), [data-model.md](./data-model.md), [contracts/](./contracts/), [quickstart.md](./quickstart.md)

**Tests**: pytest unit tests are included because the feature specification explicitly requires them. Faster-Whisper initialization and transcription MUST be mocked; unit tests MUST NOT download models or call external APIs.

**Organization**: Tasks are grouped by the prioritized user stories in the feature specification.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Tasks that touch separate files and have no dependency on incomplete tasks can run in parallel.
- **[Story]**: User-story label corresponding to `spec.md`.
- Every task includes an exact file path.

## Phase 1: Setup

**Purpose**: Add Faster-Whisper and audio configuration dependencies without changing existing loaders.

- [x] T001 Update `pyproject.toml` and `requirements.txt` to declare Faster-Whisper as a runtime dependency and keep pytest as the test extra.
- [x] T002 [P] Create `src/loaders/audio_config.py` with typed defaults for model name, device, compute type, language, and beam size, plus validation.

---

## Phase 2: Foundational

**Purpose**: Establish the lazy Faster-Whisper factory seam and shared audio validation primitives.

- [x] T003 Create a lazy Faster-Whisper model factory and supported-extension/size/path validation helpers in `src/loaders/audio_loader.py`; do not modify existing text, PDF, or URL loaders.

**Checkpoint**: Configuration and test seams are ready before individual/batch transcription tasks begin.

---

## Phase 3: User Story 1 - Transcribe an Individual Audio File (Priority: P1) - MVP

**Goal**: Transcribe one supported local audio file and return a standard LangChain document with all required metadata.

**Independent Test**: Mock Faster-Whisper segments and model initialization for a temporary supported WAV/MP3 fixture; verify transcript text, detected/configured language, and every required metadata field.

### Tests

- [x] T004 [P] [US1] Add pytest cases for successful transcription, LangChain Document creation, automatic language, explicit language, metadata, and CPU/GPU/compute settings in `tests/test_audio_loader.py`.

### Implementation

- [x] T005 [US1] Implement `load_audio_file(file_path: Path, config: AudioConfig) -> Document` in `src/loaders/audio_loader.py`; construct `Audio Source.path`, `Audio Source.filename`, `Audio Source.file_type`, `Audio Source.file_size`, and `Transcribed Audio Document.metadata.*` fields cited from `data-model.md`.
- [x] T006 [US1] Assemble transcript text from mocked Faster-Whisper segments and record `Transcribed Audio Document.metadata.language`, `metadata.transcription_model`, and `metadata.source_type` as defined in `data-model.md`.

**Checkpoint**: US1 independently transcribes one mocked audio file into a standard LangChain document.

---

## Phase 4: User Story 2 - Ingest a Batch Without Losing Valid Files (Priority: P2)

**Goal**: Process eligible direct-child audio files and preserve valid documents while isolating failures per source.

**Independent Test**: Create a temporary mixed batch with valid, unsupported, empty, corrupt, missing, and transcription-failure entries; verify successful documents remain and all failures are source-specific.

### Tests

- [x] T007 [P] [US2] Add pytest cases for missing batch directory, unsupported/empty/corrupt/unreadable files, transcription failures, and mixed-batch continuation in `tests/test_audio_loader.py`.

### Implementation

- [x] T008 [US2] Implement `load_audio_files(directory: Path = Path("data/audio"), config: AudioConfig = AudioConfig()) -> list[Document]` in `src/loaders/audio_loader.py`; use direct-child discovery and deterministic filename sorting.
- [x] T009 [US2] Isolate unsupported, empty, unreadable/corrupt, model-initialization, and transcription failures in `src/loaders/audio_loader.py`; implement `Audio Source.load outcome` and continue valid siblings as defined in `data-model.md`.

**Checkpoint**: US2 returns valid batch documents and logs source-specific failures without stopping later files.

---

## Phase 5: User Story 3 - Configure Local Transcription Runtime (Priority: P3)

**Goal**: Let callers configure model, device, compute type, language, and beam size without changing loader code.

**Independent Test**: Instantiate custom `AudioConfig` values and assert mocked Faster-Whisper receives model/device/compute/language/beam settings and metadata records the configuration.

### Tests

- [x] T010 [P] [US3] Add pytest cases for default configuration, custom CPU settings, custom GPU settings, explicit language, and automatic language fallback in `tests/test_audio_loader.py`.

### Implementation

- [x] T011 [US3] Complete `src/loaders/audio_config.py` validation and pass its fields through the lazy Faster-Whisper model factory and transcription call in `src/loaders/audio_loader.py`.

**Checkpoint**: US3 proves configuration can change runtime behavior independently of loader implementation.

---

## Phase 6: Polish and Cross-Cutting Validation

**Purpose**: Verify documentation, package setup, unit isolation, and compatibility with existing loaders.

- [x] T012 Update `README.md` and `specs/004-audio-document-ingestion/quickstart.md` with supported formats, Faster-Whisper configuration, metadata, and the offline pytest command.
- [x] T013 Export public audio configuration and loader APIs from `src/loaders/__init__.py` without removing existing text/PDF/URL exports.
- [ ] T014 Run `python -m pip install -e ".[test]"`, run `python -m pytest tests/test_audio_loader.py -v`, and run `python -m pytest` to confirm existing loader suites remain passing. Note: editable installation is currently blocked on Python 3.15.2 while resolving Faster-Whisper's `av` dependency because `av` fails to compile; mocked tests and full pytest suite pass.

## Dependencies and Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: T001 and T002 establish dependencies/configuration; T002 can run alongside T001.
- **Foundational (Phase 2)**: T003 depends on T002 and package setup T001.
- **User Story 1 (Phase 3)**: T004 precedes T005; T006 follows T005.
- **User Story 2 (Phase 4)**: T007 precedes T008; T009 completes after T008 and shared T003/T006 behavior.
- **User Story 3 (Phase 5)**: T010 precedes T011 and depends on T002/T003.
- **Polish (Phase 6)**: T012-T014 depend on all user-story implementation tasks.

### User Story Dependencies

- **User Story 1 (P1)**: No dependency on US2/US3 beyond setup/foundation; delivers the MVP.
- **User Story 2 (P2)**: Reuses US1 individual transcription and data-model metadata; adds batch isolation.
- **User Story 3 (P3)**: Reuses US1/US2 and validates configuration separation.

### Parallel Opportunities

- T001 and T002 can run in parallel because they modify separate files.
- T004 and T012 can run in parallel in their respective implementation/documentation areas after setup/foundation.
- T007 and T010 can run in parallel because they add separate test sections in the same test file only by coordinated merges; T013 is independent.
- T005/T006 and T008/T009 remain sequential within each story because they affect the same loader module.

## Parallel Example: User Story 1

```text
Task: T004 Add mocked individual audio pytest cases in tests/test_audio_loader.py
Task: T012 Update README and quickstart documentation
```

T005 begins after T004; T006 follows T005.

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete T001-T003 setup/foundation.
2. Complete T004 test, then T005 and T006 implementation.
3. Stop at the US1 checkpoint and validate individual audio transcription.

### Incremental Delivery

1. Add US2 batch failure isolation and validate mixed outcomes.
2. Add US3 configuration behavior and CPU/GPU cases.
3. Complete T012-T014 documentation, exports, and full test validation.

## Notes

- Every task follows the required checkbox, sequential ID, optional parallel/story label, and exact file path format.
- T014 is the only incomplete task: real Faster-Whisper installation is blocked in the current Python 3.15.2 environment by an incompatible `av` build; mocked unit tests remain valid and pass.
- Test tasks mock Faster-Whisper and must not call live models or external APIs.
- Implementing tasks cite `Audio Configuration.model_name/device/compute_type/language/beam_size`, `Audio Source.path/filename/file_type/file_size/load outcome`, and `Transcribed Audio Document.page_content/metadata.*` from `data-model.md`.
- Existing text, PDF, URL, and main orchestration implementations are out of scope unless T013 export compatibility requires an additive change.
