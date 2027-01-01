# Research: Audio Document Ingestion

## Decisions

### Transcription engine

- **Decision**: Use Faster-Whisper through a lazy model factory, keep it out of the configuration module, and isolate construction/transcription exceptions per source.
- **Rationale**: Faster-Whisper is not currently installed, and unit tests must not download models. Lazy import/factory construction keeps tests deterministic and allows CPU/GPU configuration without embedding model state in the loader.
- **Alternatives considered**: Importing Faster-Whisper at module import or initializing one model globally. Both add startup/model-cost coupling and make mocked tests harder to isolate.

### Audio file discovery

- **Decision**: Individual ingestion accepts one exact file path. Batch ingestion processes regular direct-child files under `data/audio/`, sorted by filename, matching `.wav`, `.mp3`, `.m4a`, `.flac`, or `.ogg` case-insensitively.
- **Rationale**: This matches individual and batch requirements, avoids recursive discovery, and makes batch output deterministic.
- **Alternatives considered**: Recursive discovery or accepting all files and delegating format checks to Whisper. Recursive discovery exceeds scope; delegating before validation weakens format and logging behavior.

### Corruption and empty handling

- **Decision**: Raise for a missing individual file or missing batch directory; reject a path that is not a file/directory. Skip zero-byte files, unsupported formats, unreadable/corrupt files, and transcription exceptions as source-specific batch outcomes. Individual mode returns no document or raises an actionable source-specific error.
- **Rationale**: Size and extension checks catch simple failures without an extra decoder dependency. Faster-Whisper remains the actual decode/transcription authority and its exceptions are caught at the per-file boundary.
- **Alternatives considered**: ffprobe or an audio decoder as a mandatory prevalidation dependency. It would add complexity and duplicate decode validation before Faster-Whisper.

### Configuration

- **Decision**: Define `AudioConfig` separately with `model_name`, `device`, `compute_type`, `language`, and optional transcription kwargs. Defaults use a small/common Whisper model name, `device="cpu"`, `compute_type="int8"`, and `language=None` for automatic detection.
- **Rationale**: Separate configuration makes CPU/GPU and language choices testable and avoids modifying loader code for runtime settings.
- **Alternatives considered**: Loader constructor parameters for every setting or global environment variables. A dataclass is explicit and reusable, while globals are harder to test and pass safely.

### Language metadata

- **Decision**: Return the configured language when a language is explicitly set. Otherwise derive the language from Faster-Whisper segment-level information or the first segment's language field when available; otherwise record `unknown` rather than inventing a language.
- **Rationale**: Faster-Whisper supports automatic detection and segment objects can expose language information. The data model requires a resolved value, and `unknown` is explicit when detection yields none.
- **Alternatives considered**: Omitting language metadata or using the configured value even for auto mode. Both fail the required metadata contract or misrepresent actual detection.

### Transcript assembly

- **Decision**: Iterate Faster-Whisper segments, strip whitespace, omit blank segments, join text with single spaces, and return one `Document` per successful audio file.
- **Rationale**: This produces a standard document with the complete transcription and avoids one document per segment unless a future feature requests segment-level documents.
- **Alternatives considered**: Returning one document per segment or concatenating raw segment text without separators. Segment-by-segment documents duplicate the file-level contract, and raw concatenation can alter readability.

### Unit testing

- **Decision**: Mock the model factory and Faster-Whisper segments in pytest. Generate tiny placeholder files for path/size/extension checks, but never call Whisper or download models.
- **Rationale**: Tests can cover construction, metadata, mixed batches, and failure isolation without external processing or live audio.
- **Alternatives considered**: Live audio fixtures or network model downloads. Neither is suitable for deterministic unit tests.

## Repository Evidence

- Existing loaders live in `src/loaders/`; text and PDF loaders expose reusable functions and Python type hints.
- Tests currently live in `tests/`; PDF and URL tests use pytest mocks and temporary files.
- `pyproject.toml` discovers `loaders*` and `ingestion*`, so adding `audio_config.py` and `audio_loader.py` under `src/loaders/` is package-compatible.
- Faster-Whisper is not installed in `mrag-env` and does not need to be imported during unit test collection.
- `requirements.txt` does not yet declare Faster-Whisper; it must be added for runtime installation and may remain absent from unit-test-only dependency mocks.

## Unresolved Items

None. Model defaults are a design choice with a documented default, and the user did not require a specific model name or default compute policy beyond configurability.
