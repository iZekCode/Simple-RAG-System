# RAG (Retrieval Augmented Generation) System

This project implements a RAG system that combines document retrieval with language model generation to provide accurate, context-aware responses to queries.

## Project Structure
```
.
├── app.py              # Main application entry point
├── requirements.txt    # Project dependencies
├── data/              # Data storage
│   ├── pdf/           # PDF documents
│   ├── text_files/    # Text documents
│   └── vector_store/  # Vector database storage
├── faiss_store/       # FAISS index storage
├── notebook/          # Jupyter notebooks
└── src/               # Source code
    ├── data_loader.py # Document loading utilities
    ├── embedding.py   # Text embedding pipeline
    ├── search.py     # RAG search implementation
    └── vectorstore.py # Vector store management
```

## Features

- **Document Processing**: Supports multiple document formats (PDF, text files)
- **Efficient Vector Storage**: Uses FAISS for fast similarity search
- **Chunking & Embedding**: Processes documents into manageable chunks and converts them to embeddings
- **Semantic Search**: Performs semantic similarity search to find relevant context
- **RAG Implementation**: Combines retrieved context with LLM generation for accurate answers

## Components

### 1. Vector Store (vectorstore.py)
- Implements `FaissVectorStore` for efficient similarity search
- Handles document embedding storage and retrieval
- Uses Sentence Transformers for text embedding
- Supports persistence through save/load functionality

### 2. Embedding Pipeline (embedding.py)
- Manages text chunking and embedding generation
- Uses sliding window approach for document chunking
- Converts text chunks into numerical embeddings

### 3. Data Loader (data_loader.py)
- Handles document loading from various sources
- Supports different file formats
- Organizes document processing pipeline

### 4. Search Implementation (search.py)
- Implements RAG search functionality
- Combines vector search with language model generation
- Provides context-aware response generation

## Getting Started

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Prepare your documents in the `data` directory
4. Run the application:
   ```bash
   python app.py
   ```

## Configuration

- **Embedding Model**: Default uses "all-MiniLM-L6-v2"
- **Chunk Size**: Default 1000 characters
- **Chunk Overlap**: Default 200 characters
- **Top-k**: Configurable number of similar documents to retrieve

## Notes

- The system uses FAISS for efficient similarity search
- Documents are automatically chunked and embedded
- The vector store persists embeddings for future use
- RAG combines retrieved context with LLM generation for accurate answers