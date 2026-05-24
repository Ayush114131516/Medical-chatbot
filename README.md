# Medical Chatbot

An offline/local medical question-answering chatbot built with LangChain, ChromaDB, Ollama, and Chainlit. Ask questions about medical documents and get accurate, source-backed answers (all running locally on your machine).

---

## Features

- Fully offline/local
- Retrieval-Augmented Generation (RAG) pipeline
- 23,000+ chunks indexed from medical PDFs
- Source document references with every answer
- Clean chat UI powered by Chainlit
- Persistent vector database (embed once, query forever)

---

## Project Structure

```
medical_chatbot/
├── data/                   # Place your medical PDF files here
├── db/                     # ChromaDB vector store (auto-generated)
├── app.py                  # Chainlit chat application
├── connectToMemory.py      # LLM + retrieval chain logic
├── memoryForLLM.py         # PDF loading, chunking, and embedding
├── chainlit.md             # Chainlit welcome screen
├── pyproject.toml          # Project dependencies (uv)
└── README.md
```

---

## How It Works

```
                        ┌─────────────────────────────────┐
                        │         ONE-TIME SETUP          │
                        └─────────────────────────────────┘
  PDFs in data/
       │
       ▼
  DirectoryLoader                  ← loads all .pdf files
       │
       ▼
  RecursiveCharacterTextSplitter   ← splits into 1000-char chunks (200 overlap)
       │
       ▼
  HuggingFaceEmbeddings            ← converts chunks to vectors
  (all-MiniLM-L6-v2)
       │
       ▼
  ChromaDB (db/)                   ← stores vectors on disk permanently


                        ┌─────────────────────────────────┐
                        │         EVERY QUERY             │
                        └─────────────────────────────────┘
  User question
       │
       ▼
  HuggingFaceEmbeddings       ← embeds the query using same model
       │
       ▼
  ChromaDB similarity search  ← retrieves top 3 matching chunks
       │
       ▼
  Ollama (phi4-mini)          ← generates answer from retrieved context
       │
       ▼
  Chainlit UI                 ← displays answer + source documents
```

---

## Prerequisites

- [Python 3.10+](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/) — fast Python package manager
- [Ollama](https://ollama.com/download) — local LLM runtime

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ayush114131516/Medical-chatbot.git
cd medical_chatbot
```

### 2. Install dependencies

```bash
uv sync
```

Or install manually:

```bash
uv add langchain langchain-community langchain-chroma langchain-huggingface langchain-ollama langchain-classic langchain-text-splitters chainlit chromadb sentence-transformers pypdf
```

### 3. Pull the LLM model via Ollama

```bash
ollama pull phi4-mini
```

> If you have limited VRAM, use a smaller model like `tinyllama:latest` and update `model` in `connectToMemory.py`.

---

## Usage

### Step 1 — Add your PDFs

Place all your medical PDF files inside the `data/` folder:

```
data/
├── harrison_medicine.pdf
├── drug_handbook.pdf
└── ...
```

### Step 2 — Build the vector database (run once)

```bash
uv run python memoryForLLM.py
```

This will:
- Load all PDFs from `data/`
- Split them into chunks
- Download the embedding model (~90MB, first run only)
- Store all vectors in `db/`

Expected output:
```
Loaded 2982 documents.
Created 23946 chunks.
Stored 23946 vectors in ChromaDB at 'db/'
```

> You only need to run this once. The `db/` folder persists between sessions.

### Step 3 — Start Ollama

```bash
ollama serve
```

Keep this terminal open.

### Step 4 — Launch the chatbot

```bash
uv run chainlit run app.py -w
```

Open your browser at `http://localhost:8000` and start asking questions.

---

## Configuration

#### Switching models

Edit `connectToMemory.py`:

```python
def loadLLM():
    return OllamaLLM(
        model="phi4-mini",   # Change this to any Ollama model
        temperature=0.5,
        num_gpu=0                # Remove this line if you have enough VRAM
    )
```


#### Changing retrieval count

Edit the `k` value in `connectToMemory.py` to return more or fewer source chunks:

```python
retriever=loadDB().as_retriever(search_kwargs={"k": 3})  # change 3 to desired count
```

#### Changing chunk size

Edit `memoryForLLM.py` before building the database:

```python
chunks = makeChunks(documents, chunk_size=1000, chunk_overlap=200)
```

---

## Disclaimer

This chatbot is for **informational and educational purposes only**. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for medical decisions.
