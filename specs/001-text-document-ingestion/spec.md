# Feature Specification: Text Document Ingestion

**Feature Branch**: `001-text-document-ingestion`

**Created**: 2026-12-31

**Status**: Draft

**Input**: User description: "Build a text document ingestion feature. Use LangChain Community TextLoader. Load TXT files from data/text/. Preserve source metadata. Handle missing and empty files. Support UTF-8 encoding. Include unit tests."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Ingest Text Files (Priority: P1)

A project user places UTF-8 text files in `data/text/` and runs ingestion so their content can be used by the document-processing workflow. Each loaded item remains traceable to its original file.

**Why this priority**: Loading the supported input is the feature's primary value; source traceability is needed to verify and use retrieved content responsibly.

**Independent Test**: Place one non-empty UTF-8 text file in the input folder, run ingestion, and verify its exact text and source identity are available.

**Acceptance Scenarios**:

1. **Given** a non-empty UTF-8 `.txt` file in `data/text/`, **When** ingestion runs, **Then** its text is loaded without alteration and its source metadata identifies the originating file.
2. **Given** a `.txt` file containing non-ASCII UTF-8 characters, **When** ingestion runs, **Then** those characters are preserved exactly.

---

### User Story 2 - Receive Clear Outcomes for Invalid Inputs (Priority: P2)

A project user needs to distinguish usable text from missing, empty, or unreadable sources so invalid content is not mistaken for successfully ingested data.

**Why this priority**: Clear per-source outcomes prevent silent data loss while allowing usable files to remain available.

**Independent Test**: Run ingestion against a missing input folder, an empty text file, and an invalid UTF-8 file; verify each outcome identifies the affected source and no invalid or empty content is returned as a successful document.

**Acceptance Scenarios**:

1. **Given** the input folder is missing, **When** ingestion runs, **Then** it reports an actionable not-found failure rather than reporting successful ingestion.
2. **Given** an empty `.txt` file and a valid `.txt` file are present, **When** ingestion runs, **Then** the empty file is excluded with a source-specific warning and the valid file is still loaded.
3. **Given** a `.txt` file contains invalid UTF-8, **When** ingestion runs, **Then** it reports a source-specific decoding failure and does not return corrupted text as successful content.

### Edge Cases

- The input folder exists but contains no `.txt` files.
- The folder contains non-text files or nested folders.
- A source becomes unavailable between discovery and reading.
- A folder contains both valid files and files that are empty or unreadable.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The feature MUST use LangChain Community `TextLoader` to load TXT file content with UTF-8 encoding.
- **FR-002**: The feature MUST discover regular `.txt` files directly within `data/text/`; it MUST NOT process nested folders or unrelated file types.
- **FR-003**: Each successfully loaded item MUST preserve source metadata that identifies its originating file.
- **FR-004**: If `data/text/` is missing, ingestion MUST report an actionable not-found failure and MUST NOT report successful ingestion.
- **FR-005**: Empty files MUST be excluded from successful results and reported with source-specific warnings; their presence MUST NOT prevent valid sibling files from loading.
- **FR-006**: Invalid UTF-8 input MUST produce a source-specific decoding failure; the feature MUST NOT silently replace invalid bytes or return corrupted text as successful content. Other valid files in the same folder MUST remain available.
- **FR-007**: The feature MUST include offline unit tests covering valid text, UTF-8 character preservation, source metadata, missing input, empty input, invalid encoding, and mixed valid and invalid files.

### Key Entities *(include if feature involves data)*

- **Text Source**: A regular `.txt` file in the input folder, identified by its source path and containing UTF-8 text.
- **Loaded Text Item**: The text obtained from one valid source together with metadata identifying that source.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of valid, non-empty UTF-8 text fixtures are returned with unchanged content and source identity.
- **SC-002**: 100% of missing, empty, and invalid-encoding test cases produce the specified source-specific outcome, with no empty or corrupted content reported as successfully loaded.
- **SC-003**: Every functional requirement listed above is covered by an offline unit test, and the focused test suite passes without live service credentials.
- **SC-004**: A project user can identify the originating file for every loaded text item without manually opening the source file.

## Assumptions

- Only regular `.txt` files directly inside `data/text/` are in scope; discovery is not recursive.
- File extension matching is case-insensitive.
- UTF-8 decoding is strict. A decoding failure excludes only that source; valid sibling files remain available.
- Empty files are skipped and surfaced as source-specific warnings rather than stopping the entire folder ingestion.
- This feature supplies ingestion for the existing document workflow; no command-line interface or user interface is requested.
- The use of LangChain Community `TextLoader` is an explicit user-mandated constraint, not an inferred design choice.
