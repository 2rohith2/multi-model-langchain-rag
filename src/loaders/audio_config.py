from dataclasses import dataclass


@dataclass(frozen=True)
class AudioConfig:
    """Configuration for local Faster-Whisper transcription."""

    model_name: str = "small"
    device: str = "cpu"
    compute_type: str = "int8"
    language: str | None = None
    beam_size: int = 5

    def __post_init__(self) -> None:
        if not self.model_name.strip():
            raise ValueError("model_name must not be empty")
        if not self.device.strip():
            raise ValueError("device must not be empty")
        if not self.compute_type.strip():
            raise ValueError("compute_type must not be empty")
        if self.beam_size < 1:
            raise ValueError("beam_size must be at least 1")
