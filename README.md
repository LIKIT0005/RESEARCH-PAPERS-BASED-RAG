# RESEARCH PAPERS BASED RAG PIPELINE

A Research Papers-Based RAG Pipeline that enables users to query and retrieve relevant information from Quantum Computing research papers using Retrieval-Augmented Generation (RAG). It leverages LangChain, FAISS and the nomic-embed-text embedding model to perform semantic search and generate context-aware answers using an LLM.
Make the project description simplerHighlight my project’s main benefits

## Features

- IMPLEMENTS RAG PIPELINE
- USES FAISS VECTOR STORE
- USES MMR[MAXIMUM MARGINAL RELEVANCE ] RETRIVAL 

## Tech Stack

- **Language:** Python
- **Framework:** LangChain
- **LLM:** 0LLAMA 3B
- **Embeddings:** nomic-embed-text
- **Vector Database:** FAISS
- **Backend:** FastAPI (if applicable)

## Architecture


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

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and add the required API keys.
DO NOT COMMIT API KEYS

## Usage
TO RUN THIS PROJECT 
```
python main.py
```

## Limitations

THIS IS JUST AN IMPLEMENTATION OF RAG PIPELINE AND TO CHECK MY UNDERSTANDING, SO BECAUSE OF CHUNKING ENOUGH CONTEXT IS NOT GENARATED GIVE OUTPUT

## Future Improvements

- CONVERTING TEXT BASED RAG TO MULTI MODAL RAG
- BETTER CHUNKING AND RETRIVAL PROCESS


## Author

**ALS**

- GitHub:   (https://github.com/LIKIT0005)
- LinkedIn: (www.linkedin.com/in/likit-sai)
