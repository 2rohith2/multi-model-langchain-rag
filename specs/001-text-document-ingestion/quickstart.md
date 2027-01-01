# Quickstart: Text Document Ingestion

## Prerequisites

- Python 3.10 or newer.
- Package and test dependencies installed from the repository root.

```powershell
python -m venv mrag-env
.\mrag-env\Scripts\Activate.ps1
python -m pip install -e ".[test]"
```

Use the platform-appropriate virtual-environment activation command on non-Windows systems.

## Validate the Loader

From the repository root, run the test suite with pytest:

```bash
python -m pytest
```

The tests use temporary local files and make no network calls or model requests. They verify UTF-8 text and source metadata, deterministic matching of direct-child TXT files, missing-directory behavior, empty-file warnings, strict decoding failures, and continued loading of valid siblings.
The same `unittest.TestCase` suite can also be run with
`python -m unittest discover -s tests/loaders -v`.

Run the application entry point from the repository root:

```bash
python -m src.main
```

The application logs the loaded-document count, each source path, and a preview of at most 200
characters per document. An empty input directory is reported as a successful run with zero
documents; ingestion errors are logged and return a non-zero process status.

## Expected Outcomes

- Valid UTF-8 text appears in returned documents unchanged, with a source path in metadata.
- Missing input directories raise an actionable filesystem error.
- Empty or unreadable files produce source-specific warnings and no successful document.
- A directory containing no matching TXT files returns an empty collection.
