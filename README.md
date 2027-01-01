# Multi-Model LangChain RAG

A multi-modal Retrieval-Augmented Generation (RAG) project built using Python, LangChain Core, and LangChain Community integrations.

This project explores how to ingest, process, and retrieve information from multiple file formats, including text, PDF, Web, audio, and video, using LangChain document loaders.

The extracted content is converted into LangChain Documents, processed into chunks, embedded into vector representations, and stored in a vector database for semantic search and Retrieval-Augmented Generation.

## 🚧 Development Approach

This project follows **Spec-Driven Development (SDD)** using GitHub Spec Kit and GitHub Copilot.

Features are developed through a structured workflow:

- Constitution – Establish project principles, coding standards, and architectural guidelines.
- Specify – Define feature requirements and expected behavior.
- Plan – Design the technical implementation and architecture.
- Tasks – Break implementation into smaller, actionable tasks.
- Implement – Use GitHub Copilot to implement features based on the specifications and tasks.

This approach promotes architectural consistency, clear requirements, modular code, and testable implementations.

Feature specifications and implementation plans are maintained in the specs/ directory, while Spec Kit configuration and workflow resources are maintained in .specify/.

## 🚀 Features

- **Text Ingestion:** Load `.txt` files using `TextLoader`.
- **PDF Ingestion:** Extract PDF content using `PyMuPDFLoader`.
- **Web Ingestion:** Extract content from URL using `WebBaseLoader`
- **Audio Ingestion:** Transcribe audio locally using `Faster-Whisper`.
- **Video Processing:** Extract audio and video frames using custom processing.
- **Document Loading:** Use LangChain Community document loaders.
- **Document Splitting:** Split large documents into smaller chunks.
- **Metadata Management:** Preserve source information and page metadata.
- **Embedding Generation:** Convert document chunks into vector embeddings.
- **Vector Storage:** Store embeddings in a vector database.
- **Semantic Search:** Retrieve relevant information based on user queries.
- **RAG Pipeline:** Generate contextual answers using retrieved documents.

## 🛠️ Tech Stack

| Technology               | Purpose                             |
| ------------------------ | ----------------------------------- |
| Python                   | Programming language                |
| uv                       | uv Python and dependency management |
| Faster-Whisper           | Local audio transcription           |
| PyAV                     | Audio decoding                      |
| BeautifulSoup4           | HTML parsing                        |
| LangChain Community      | Document loaders and integrations   |
| LangChain Core           | Document abstractions               |
| PyMuPDF                  | PDF processing and text extraction  |
| FFmpeg                   | Audio/video extraction              |
| OpenCV                   | Video frame extraction              |
| LangChain Text Splitters | Document chunking                   |
| Embedding Models         | Vector generation                   |
| Vector Database          | Vector storage and retrieval        |
| LLMs                     | Answer generation                   |

## 📂 Project Structure

```text
multi-model-langchain-rag/
│
├── .github/
│   └── (GitHub Copilot instructions and prompts)
│
├── .specify/
│   ├── memory/
│   │   └── constitution.md
│   │
│   ├── templates/
│   │   ├── spec-template.md
│   │   ├── plan-template.md
│   │   └── tasks-template.md
│   │
│   └── scripts/
│       └── (Spec Kit generated scripts)
│
├── specs/
│   ├── 001-text-ingestion/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   ├── tasks.md
│   │   └── research.md
│   │
│   ├── 002-pdf-ingestion/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   └── tasks.md
│   │
│   ├── 003-web-ingestion/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   └── tasks.md
│   │
│   ├── 004-audio-ingestion/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   └── tasks.md
│   │
│   ├── 005-video-ingestion/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   └── tasks.md
│   │
│   ├── 006-document-processing/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   └── tasks.md
│   │
│   ├── 007-embedding-vectorstore/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   └── tasks.md
│   │
│   └── 008-rag-pipeline/
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
│
├── data/
│   ├── text/
│   │   └── sample.txt
│   ├── pdf/
│   │   └── sample.pdf
│   ├── web/
│   │   └── urls.txt
│   ├── audio/
│   │   └── sample.mp3
│   └── video/
│       └── sample.mp4
│
├── src/
│   ├── main.py
│   │
│   ├── loaders/
│   │   ├── text_loader.py
│   │   ├── pdf_loader.py
│   │   ├── audio_loader.py
│   │   └── video_loader.py
│   │
│   ├── processing/
│   │   ├── document_splitter.py
│   │   └── video_processor.py
│   │
│   ├── embeddings/
│   │   └── embedding_model.py
│   │
│   ├── vectorstore/
│   │   └── vector_database.py
│   │
│   ├── retrieval/
│   │   └── retriever.py
│   │
│   └── chains/
│       └── rag_pipeline.py
│
├── tests/
│   ├── loaders/
│   │   ├── test_text_loader.py
│   │   ├── test_pdf_loader.py
│   │   ├── test_web_loader.py
│   │   └── test_audio_loader.py
│   ├── processing/
│   ├── embeddings/
│   ├── vectorstores/
│   ├── retrieval/
│   └── chains/
│
├── .python-version       # Python version (3.12)
├── pyproject.toml        # Project configuration and dependencies
├── requirements.txt      # Dependency list
├── .env                  # Environment variables (not committed)
├── .gitignore            # Git ignore rules
├── README.md             # Project documentation
└── mrag-env/             # Python virtual environment (not committed)

```

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/2rohith2/multi-model-langchain-rag.git

cd multi-model-langchain-rag
```

### 2. Create a virtual environment

```bash
uv python install 3.12
uv python pin 3.12
uv venv --python 3.12 mrag-env
```

### 3. Activate the environment:

**Windows**

```bash
mrag-env\Scripts\activate
```

**Linux / macOS**

```bash
source mrag-env/bin/activate
```

### 4. Install dependencies

Create a `requirements.txt` file:

```text
langchain-community
langchain-core
langchain-text-splitters
pymupdf
beautifulsoup4
faster-whisper==1.2.1
av==18.1.1
ffmpeg-python
opencv-python
```

Install:

```bash
uv pip install -r requirements.txt
```

### 5. To run

```bash
python src/main.py
```

**OR**

```bash
uv run --active python -m src.main
```

### 5. Deactivate

```bash
deactivate
```

Additional system dependencies may be required for Unstructured audio processing and FFmpeg.

## 📄 Supported Document Loaders

### Text Files

Place `.txt` files directly in `data/text/`. The reusable `load_text_files` function from `loaders.text_loader` (source: `src/loaders/text_loader.py`) reads them as strict UTF-8 using LangChain Community `TextLoader` and returns LangChain `Document` objects with `metadata["source"]` identifying each original file. Nested folders and non-TXT files are not ingested. Run tests with `python -m pytest` or `python -m unittest discover -s tests/ingestion -v`.

Run the application from the repository root with `python -m src.main`; it logs the document count, source paths, and previews up to 200 characters for each document.

### PDF Files

Place PDF files directly in `data/pdf/`. The reusable `load_pdf_files` function from `loaders.pdf_loader` (source: `src/loaders/pdf_loader.py`) returns one LangChain `Document` per readable page and preserves `metadata["source"]` and the zero-based `metadata["page"]` value.

Nested folders and non-PDF files are ignored. Validate with `python -m pytest test/loaders/test_pdf_loader.py -v`.

### URL Files

Place one HTTP(S) address per line in `data/web/urls.txt`. The reusable `load_url_documents` function from `loaders.url_loader` reads only that UTF-8 file, loads each address with LangChain Community `WebBaseLoader`, and preserves the loader's source metadata. Blank lines are ignored missing, malformed, empty, and unreachable inputs are reported without silently succeeding.

Unit tests are mock-only and run with `python -m pytest tests/loaders/test_url_loader.py -v`.

### Audio Files

Place WAV, MP3, M4A, FLAC, or OGG files in `data/audio/`. `load_audio_file` transcribes one
supported file, and `load_audio_files` processes direct-child audio files as a batch. Faster-Whisper
runs locally with configurable model, device, compute type, language, and beam size. Successful
documents preserve source, filename, format, byte size, model, resolved language, and source type.
Unit tests mock Faster-Whisper and run with `python -m pytest tests/test_audio_loader.py -v`.

### Video Processing

Video files require custom processing to extract meaningful content.

Recommended approach:

1. Extract audio using FFmpeg.
2. Extract video frames using OpenCV.
3. Transcribe audio into text.
4. Generate descriptions of video frames using a vision model.
5. Convert extracted content into LangChain Documents.

Video processing is handled separately because there is no single general-purpose LangChain Community loader that performs complete audio transcription and visual understanding.

## 🔄 RAG Architecture

```mermaid

flowchart TD
    A["DATA SOURCES"]

    A --> TXT["TXT Files"]
    A --> PDF["PDF Files"]
    A --> WEB["Web Pages"]
    A --> AV["Audio / Video"]

    TXT --> TL["TextLoader"]
    PDF --> PL["PyMuPDFLoader"]
    WEB --> WL["WebBaseLoader"]
    AV --> AL["Audio Loader / Video Processing"]

    TL --> DOC["LangChain Documents"]
    PL --> DOC
    WL --> DOC
    AL --> DOC

    DOC --> SPLIT["Text Splitter"]
    SPLIT --> EMB["Embedding Model"]
    EMB --> VDB[("Vector Database")]

    VDB --> RET["Retriever"]

    QUERY["User Query"] --> RET
    RET --> CTX["Retrieved Context"]
    CTX --> LLM["Large Language Model (LLM)"]
    LLM --> ANSWER["Final Answer"]

    classDef source fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef loader fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef process fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef storage fill:#f3e8ff,stroke:#9333ea,color:#581c87
    classDef output fill:#ccfbf1,stroke:#0d9488,color:#134e4a

    class A,TXT,PDF,WEB,AV source
    class TL,PL,WL,AL loader
    class DOC,SPLIT,EMB,RET,QUERY,CTX process
    class VDB storage
    class LLM,ANSWER output

```

## 🧠 Key LangChain Concepts

| Component        | Description                              |
| ---------------- | ---------------------------------------- |
| Document Loaders | Load data from different file formats    |
| Document         | Stores page content and metadata         |
| Text Splitters   | Divide documents into smaller chunks     |
| Embeddings       | Convert text into numerical vectors      |
| Vector Stores    | Store and search embeddings              |
| Retrievers       | Retrieve relevant document chunks        |
| LLM              | Generate answers using retrieved context |

## 🗺️ Roadmap

### Data Ingestion

- [x] Text file loading using TextLoader
- [x] PDF loading using PyMuPDFLoader
- [x] Website content loading using WebBaseLoader
- [x] Audio file loading using Faster-Whisper
- [ ] Video processing using FFmpeg and OpenCV

### Document Processing

- [ ] Unified document ingestion pipeline
- [ ] Document cleaning and preprocessing
- [ ] Text splitting and chunking
- [ ] Metadata extraction and management
- [ ] Support multiple file formats

### Embeddings and Vector Storage

- [ ] Embedding model integration
- [ ] Vector database integration
- [ ] Document embedding generation
- [ ] Store and manage document embeddings

### Retrieval and RAG

- [ ] Semantic search
- [ ] Retriever implementation
- [ ] Context retrieval and ranking
- [ ] RAG pipeline implementation
- [ ] LLM integration
- [ ] Context-aware question answering

### Multimodal RAG

- [ ] Audio transcription and retrieval
- [ ] Video frame extraction and processing
- [ ] Image understanding using vision models
- [ ] Multimodal document retrieval
- [ ] Multimodal question answering

### Application

- [ ] Build a user interface
- [ ] Support user queries across multiple data sources
- [ ] Add source citations to generated answers
- [ ] Testing and performance optimization

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Commit and push your changes.
5. Open a Pull Request.

## 📜 License

This project is licensed under the MIT License.

## ✏️ Feedback

Please contact me on [LinkedIn](https://www.linkedin.com/in/2rohith2/) if you have any comments.

---

⭐ If you find this project useful, consider giving it a star on GitHub!
