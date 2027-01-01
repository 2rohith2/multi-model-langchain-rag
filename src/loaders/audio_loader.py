import logging
from collections.abc import Iterable
from pathlib import Path
from typing import Protocol

from langchain_core.documents import Document

from .audio_config import AudioConfig

logger = logging.getLogger(__name__)
SUPPORTED_AUDIO_EXTENSIONS = {".wav", ".mp3", ".m4a", ".flac", ".ogg"}


class _WhisperSegment(Protocol):
    text: str
    language: str | None


def _create_whisper_model(config: AudioConfig):
    """Create a Faster-Whisper model lazily so unit tests need no model download."""
    from faster_whisper import WhisperModel

    return WhisperModel(
        config.model_name,
        device=config.device,
        compute_type=config.compute_type,
    )


def _validate_audio_file(file_path: Path) -> None:
    if not file_path.exists():
        raise FileNotFoundError(f"Audio file does not exist: {file_path}")
    if not file_path.is_file():
        raise ValueError(f"Audio path is not a file: {file_path}")

    file_type = file_path.suffix.lower()
    if file_type not in SUPPORTED_AUDIO_EXTENSIONS:
        raise ValueError(f"Unsupported audio format: {file_path.suffix}")
    if file_path.stat().st_size == 0:
        raise ValueError(f"Audio file is empty: {file_path}")


def _resolved_language(
    config: AudioConfig,
    segments: Iterable[_WhisperSegment],
    info: object,
) -> str:
    if config.language:
        return config.language

    for segment in segments:
        language = getattr(segment, "language", None)
        if language:
            return str(language)

    language = getattr(info, "language", None)
    return str(language) if language else "unknown"


def load_audio_file(
    file_path: Path,
    config: AudioConfig | None = None,
) -> Document:
    """Transcribe one local audio file and return a LangChain Document."""
    config = config or AudioConfig()
    file_path = Path(file_path)
    _validate_audio_file(file_path)

    model = _create_whisper_model(config)
    segments, info = model.transcribe(
        str(file_path),
        language=config.language,
        beam_size=config.beam_size,
    )

    segment_list = list(segments)
    transcript = " ".join(
        text.strip()
        for text in (getattr(segment, "text", "") for segment in segment_list)
        if text.strip()
    )

    language = _resolved_language(config, segment_list, info)
    file_type = file_path.suffix.lower().lstrip(".")

    return Document(
        page_content=transcript,
        metadata={
            "source": str(file_path),
            "filename": file_path.name,
            "file_type": file_type,
            "file_size": file_path.stat().st_size,
            "transcription_model": config.model_name,
            "language": language,
            "source_type": "audio",
        },
    )


def load_audio_files(
    directory: Path = Path("data/audio"),
    config: AudioConfig | None = None,
) -> list[Document]:
    """Transcribe eligible direct-child audio files and isolate per-file failures."""
    config = config or AudioConfig()
    directory = Path(directory)
    if not directory.exists():
        raise FileNotFoundError(f"Audio directory does not exist: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"Audio path is not a directory: {directory}")

    documents = []
    for file_path in sorted(directory.iterdir(), key=lambda path: path.name.lower()):
        if not file_path.is_file():
            continue
        if file_path.suffix.lower() not in SUPPORTED_AUDIO_EXTENSIONS:
            logger.warning("Skipping unsupported audio format: %s", file_path)
            continue

        try:
            documents.append(load_audio_file(file_path, config))
            logger.info("Transcribed audio file %s", file_path)
        except Exception as error:
            logger.error(
                "Failed to transcribe audio file %s: %s", file_path, str(error)
            )

    return documents
