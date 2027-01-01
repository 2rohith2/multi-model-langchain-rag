# Quickstart: URL Document Ingestion

## Prerequisites

- Python 3.10 or newer.
- Project dependencies installed from the repository root.

```powershell
python -m venv mrag-env
.\mrag-env\Scripts\Activate.ps1
python -m pip install -e ".[test]"
```

The URL loader requires LangChain Community, BeautifulSoup support, and the requests stack declared
by the project dependencies.

## Validate the Loader

From the repository root, run the URL unit tests:

```bash
python -m pytest tests/loaders/test_url_loader.py -v
```

Tests mock `WebBaseLoader` and network behavior. They use temporary UTF-8 URL-list files and do not
require live websites or model credentials.

## Expected Outcomes

- A valid one-line list returns documents with source metadata matching the listed URL.
- A multi-line list processes listed addresses in order, including duplicate entries separately.
- Blank lines are ignored and an empty list returns no documents without loader/network calls.
- A missing file raises an actionable filesystem error.
- Malformed or failed addresses are logged and do not prevent later addresses from loading.
