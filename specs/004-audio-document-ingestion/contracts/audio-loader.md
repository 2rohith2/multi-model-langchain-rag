# Audio Loader Contract

## Configuration

`AudioConfig(model_name: str = "small", device: str = "cpu", compute_type: str = "int8", language: str | None = None, beam_size: int = 5)`

The dataclass belongs in `src/loaders/audio_config.py`. It is passed to loader operations without
embedding settings in loader control flow.

## Entry Points

- `load_audio_file(file_path: Path, config: AudioConfig = AudioConfig()) -> Document`
- `load_audio_files(directory: Path = Path("data/audio"), config: AudioConfig = AudioConfig()) -> list[Document]`

The functions belong in `src/loaders/audio_loader.py`.

## Individual File Input

- `file_path` must be an existing regular file.
- Extension must be one of `.wav`, `.mp3`, `.m4a`, `.flac`, or `.ogg`, case-insensitively.
- File size must be greater than zero.
- Missing, unsupported, empty, unreadable/corrupt, or transcription-failed sources raise a
  source-specific exception rather than returning a successful document.

## Batch Input

- `directory` must exist and be a directory.
- Batch discovery is direct-child and non-recursive.
- Only regular supported files are eligible. Unsupported files are warned and skipped.
- Empty, unreadable/corrupt, and transcription-failed files are warned and skipped.
- Valid documents remain in sorted filename order and failed files do not stop later files.

## Successful Result

Each result is a LangChain Core `Document` with:

- `page_content`: whitespace-cleaned, joined transcript text.
- `metadata["source"]`: original file path.
- `metadata["filename"]`: basename.
- `metadata["file_type"]`: lowercase extension.
- `metadata["file_size"]`: bytes.
- `metadata["transcription_model"]`: `model_name`.
- `metadata["language"]`: explicit language or detected language, or `unknown`.
- `metadata["source_type"]`: `audio`.

## Logging

Successful transcription logs an info-level source result. Unsupported and empty files log warnings.
Unreadable/corrupt, initialization, and transcription failures log error-level source context.

## Side Effects

The loader reads local files and may initialize/download a configured Faster-Whisper model only during
real execution. Unit tests mock the model factory and perform no live model download or network API
call. The loader does not perform embedding, vector storage, or LLM generation.
