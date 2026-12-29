# Course Material RAG Lab

##  Project Overview

This project implements a Retrieval-Augmented Generation (RAG) system using Python to retrieve relevant information from course materials and generate context-based answers.

It explores different retrieval techniques, document chunking, vector databases, retrieval evaluation, and API development.

##  Objectives

- Understand the RAG pipeline.
- Compare different retrieval techniques.
- Implement document cleaning and chunking.
- Store document chunks in MongoDB.
- Generate embeddings using Sentence Transformers.
- Perform vector search using ChromaDB.
- Evaluate retrieval using Hit Rate@K and MRR.
- Build a RAG API with source citations.

##  Technologies Used

- **Language:** Python
- **Embedding Model:** all-MiniLM-L6-v2
- **Vector Database:** ChromaDB
- **Database:** MongoDB
- **LLM:** Ollama (Llama 3.2)
- **API:** FastAPI
- **Libraries:** NumPy, Scikit-learn, Rank-BM25, PyMongo, Requests.

##  Experiments Implemented

1. **Search Comparison:** Compare Sentence Transformers, TF-IDF, and BM25 retrieval techniques.
2. **Document Ingestion:** Clean, split documents into chunks, and store them in MongoDB.
3. **HNSW Evaluation:** Compare ChromaDB approximate search with exact cosine-similarity search.
4. **Retrieval Evaluation:** Test different chunk sizes and k values using Hit Rate@K and MRR.
5. **RAG API:** Generate answers from retrieved course materials with source citations using FastAPI and Ollama.

## Evaluation Metrics

- **Recall@K:** Measures the overlap between exact and approximate search results.
- **Hit Rate@K:** Measures whether a relevant document appears in the top-k results.
- **MRR:** Measures the ranking position of the first relevant result.
- **Search Latency:** Measures retrieval time.

##  How to Run

```bash
python main.py
```

Select an experiment from the menu.

**Requirements:**
- MongoDB must be running for ingestion.
- Ollama is optional for answer generation.
- Place course `.txt` files inside the `data/` folder.

##  Key Learnings

- Retrieval-Augmented Generation (RAG).
- Semantic search and vector embeddings.
- Document chunking and preprocessing.
- Vector databases and similarity search.
- Retrieval evaluation techniques.
- API development and grounded answer generation.

##  Conclusion

This project provided practical experience in building a RAG pipeline, comparing retrieval methods, managing document embeddings, evaluating search performance, and generating context-based answers with citations.
