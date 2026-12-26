# Research Papers-Based RAG Pipeline

A Python-based RAG application that lets users ask questions about Quantum Computing research papers and get relevant, context-based answers without manually searching through lengthy documents.

## Features

- Implements a complete Retrieval-Augmented Generation (RAG) pipeline.
- Uses FAISS for efficient vector similarity search.
- Implements MMR (Maximum Marginal Relevance) retrieval to retrieve relevant and diverse document chunks.
- Enables question-answering across multiple research papers.
- Uses locally hosted embeddings and an LLM through Ollama.

## Tech Stack

- **Language:** Python
- **Framework:** LangChain
- **LLM:** Llama 3 (via Ollama)
- **Embedding Model:** nomic-embed-text
- **Vector Store:** FAISS

## Architecture

PDF Documents → Document Loading → Text Splitting → Embeddings → FAISS Vector Store → MMR Retrieval → LLM → Generated Answer

## Project Structure

```text
project/
├── data/
├── ingestion/
├── retrieval/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone [repository-url]
cd [project-folder]
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Ollama

Install Ollama and download the required models:

```bash
ollama pull nomic-embed-text
ollama pull llama3
```

Make sure Ollama is running before executing the application.

## Usage

Run the application:

```bash
python main.py
```

Ask questions related to the ingested Quantum Computing research papers and receive context-based answers.

## Limitations

- This project was developed as a learning implementation to understand and explore the RAG pipeline.
- The current text-based chunking strategy sometimes fails to preserve sufficient context, which can affect retrieval quality and answer accuracy.
- Retrieval performance and answer quality can be improved further.

## Future Improvements

- Extend the existing text-based RAG pipeline into a Multimodal RAG system to process images, tables and other visual information in research papers.
- Experiment with advanced chunking strategies to preserve contextual relationships.
- Improve retrieval quality and relevance.
- Evaluate the system using a more structured retrieval and answer-quality evaluation process.

## Author

**ALS**

- GitHub: [LIKIT0005](https://github.com/LIKIT0005)
- LinkedIn: [likit-sai](https://www.linkedin.com/in/likit-sai/)
