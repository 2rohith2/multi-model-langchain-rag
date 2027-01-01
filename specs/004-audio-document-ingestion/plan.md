# Implementation Plan: Audio Document Ingestion

**Branch**: `004-audio-document-ingestion` | **Date**: 2027-01-01 | **Spec**: [spec.md](./spec.md)

## Summary

Implement `src/loaders/audio_loader.py` for individual and batch audio ingestion. The loader will
validate regular files and supported extensions, use a separate `audio_config.py` dataclass, lazily
create Faster-Whisper engines, transcribe WAV/MP3/M4A/FLAC/OGG inputs, and return LangChain
`Document` objects with the complete required metadata. A batch will isolate missing, unsupported,
empty, unreadable/corrupt, initialization, and transcription failures while retaining successful
documents.

## Technical Context

**Language/Version**: Python 3.10+; current project environment uses Python 3.15.2

**Primary Dependencies**: LangChain Core `Document`, Faster-Whisper, Python `pathlib`, standard
library `logging`, and standard-library types/dataclasses

**Storage**: Local audio files under project-root `data/audio/`; no database or cache

**Testing**: pytest under `tests/`; mock Faster-Whisper model initialization, segments, metadata,
and exceptions. No model download or real audio decoding in unit tests.

**Target Platform**: Cross-platform Python; CPU and optional CUDA/GPU execution on supported hosts

**Project Type**: Reusable module under `src/loaders/`, plus a separate configuration module

**Performance Goals**: No throughput target; process batch files sequentially and share one model
instance when configuration is equivalent

**Constraints**: Supported extensions `.wav`, `.mp3`, `.m4a`, `.flac`, `.ogg`, case-insensitive;
configuration is separate; no external transcription API; all exceptions remain source-scoped in
batch mode; no embeddings or LLM providers

**Scale/Scope**: Individual files and direct-child batch discovery only; no recursive or remote audio
sources

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

- **Modular Architecture**: PASS. Keep configuration in `src/loaders/audio_config.py` and
  ingestion/transcription orchestration in `src/loaders/audio_loader.py`; existing loaders remain
  unchanged.
- **Maintainability and Simplicity**: PASS. Use a small dataclass, lazy model factory seam, and
  focused public loader functions; do not add an audio framework.
- **Explicit Error Handling**: PASS. Validate individual paths and batch roots; log and isolate
  unsupported, empty, corrupt, unreadable, and transcription failures.
- **Automated Testing**: PASS. Mock Faster-Whisper for deterministic success and failure tests.
- **Documentation**: PASS. Document configuration, metadata, and batch behavior in quickstart/README.
- **Technology Constraints**: PASS. Use Python and LangChain Core documents; Faster-Whisper is local
  and API-key free.

**Pre-Research Gate**: PASS. No constitutional conflicts identified.

## Project Structure

### Documentation (this feature)

```text
specs/004-audio-document-ingestion/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── audio-loader.md
└── tasks.md              # Created by /speckit-tasks
```

### Source Code (repository root)

```text
src/
├── main.py
└── loaders/
    ├── __init__.py
    ├── text_loader.py
    ├── pdf_loader.py
    ├── url_loader.py
    ├── audio_config.py
    └── audio_loader.py

data/
└── audio/
    └── sample.mp3

tests/
└── test_audio_loader.py

pyproject.toml
requirements.txt
```

**Structure Decision**: Follow the existing `src/loaders/` package and root `tests/` convention.
Add `audio_config.py` beside `audio_loader.py`, no src/ingestion nesting is introduced, and no
existing text/PDF/URL loader is changed.

## Complexity Tracking

No constitution violations identified; no complexity exception is required.

## Post-Design Constitution Check

**Post-Design Gate**: PASS. Configuration is isolated, batch failures are source-scoped, LangChain
Document metadata is explicit, unit tests use a mocked Faster-Whisper seam, and no embedding or LLM
behavior is introduced.
