# Quickstart: Audio Document Ingestion

## Prerequisites

- Python 3.10 or newer.
- Project dependencies and Faster-Whisper installed for real transcription.
- A local Faster-Whisper model available or permitted to download for runtime use.

```powershell
python -m pip install -e ".[test]"
python -m pip install faster-whisper
```

## Run Unit Tests

Unit tests mock Faster-Whisper and do not download models:

```bash
python -m pytest tests/test_audio_loader.py -v
```

## Expected Outcomes

- A valid supported audio file produces one LangChain `Document` with transcript text and all required
  metadata.
- A valid batch returns documents for successful files and continues after unsupported, empty,
  corrupt, unreadable, or transcription-failed siblings.
- Missing individual files/directories raise actionable input errors.
- CPU and GPU/compute-type settings are passed to the configured transcription runtime.
- Automatic language detection records the detected language; explicit language configuration records
  the configured value.
