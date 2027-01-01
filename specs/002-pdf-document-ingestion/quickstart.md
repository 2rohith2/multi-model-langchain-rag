# Quickstart: PDF Document Ingestion

## Prerequisites

- Python 3.10 or newer.
- Project runtime and test dependencies installed from the repository root.

```powershell
python -m venv mrag-env
.\mrag-env\Scripts\Activate.ps1
python -m pip install -e ".[test]"
```

## Validate the Loader

From the repository root, run the PDF pytest suite:

```bash
python -m pytest test/loaders/test_pdf_loader.py -v
```

The suite should create local PDFs with known page text, multiple-page documents, a corrupt PDF, and non-PDF files. It should not make network calls or use model credentials.

## Expected Outcomes

- Each readable page from every valid PDF is returned with its page text, source path, and original page index.
- Non-PDF files and nested folders are ignored.
- A missing input directory raises an actionable filesystem error; an existing empty directory returns an empty collection.
- A corrupt PDF is logged and skipped without preventing valid sibling PDFs from loading.
- Existing text-loader tests and implementation remain unaffected.
