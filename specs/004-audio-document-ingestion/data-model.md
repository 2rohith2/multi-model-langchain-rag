# Data Model: Audio Document Ingestion

## Audio Configuration

Defines reusable Faster-Whisper transcription settings.

- `model_name`: Faster-Whisper model identifier, default `small`.
- `device`: Runtime device, default `cpu`; valid choices include `cpu` and `cuda`/GPU names supported by Faster-Whisper.
- `compute_type`: Computation precision, default `int8`.
- `language`: Optional ISO language code. `None` requests automatic detection.
- `beam_size`: Optional transcription beam size; default `5`.

Validation and behavior:

- `model_name` must be non-empty.
- `device` must be non-empty.
- `compute_type` must be non-empty.
- `language` is optional and preserves its explicit value in successful document metadata.

## Audio Source

Represents one direct child or explicitly selected audio file.

- `path`: Absolute or project-relative path to the source.
- `filename`: Base filename without path.
- `file_type`: Lowercase extension without the dot; one of `wav`, `mp3`, `m4a`, `flac`, or `ogg`.
- `file_size`: Number of bytes in the file.
- `readable`: Whether basic file checks and Faster-Whisper transcription succeed.
- `load outcome`: Loaded, missing, unsupported, empty, unreadable/corrupt, or transcription failed.

## Transcribed Audio Document

Represents one successful transcription.

- `page_content`: Joined nonblank transcript segment text.
- `metadata.source`: Original audio file path.
- `metadata.filename`: Original base filename.
- `metadata.file_type`: Lowercase audio format.
- `metadata.file_size`: File size in bytes.
- `metadata.transcription_model`: `Audio Configuration.model_name` used for transcription.
- `metadata.language`: Explicit configured language or detected language; `unknown` if detection yields no value.
- `metadata.source_type`: Literal `audio`.

Relationship: one successfully transcribed `Audio Source` produces one `Transcribed Audio Document`. Invalid, empty, unreadable/corrupt, or failed sources produce none.

## Ingestion Lifecycle

`path validation -> format/size validation -> model resolution -> transcription -> segment assembly -> Document metadata construction`

Missing individual files raise `FileNotFoundError`; missing batch directories raise `FileNotFoundError`. Unsupported or empty sources are skipped with warnings. Initialization and transcription failures are source-scoped and logged. Batch mode continues after any source failure.
