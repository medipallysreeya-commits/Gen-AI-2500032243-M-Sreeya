# Sentence Embeddings Using Sentence Transformers

## Description
This project demonstrates how to generate **Sentence Embeddings** using a pre-trained Sentence Transformer model.

It uses the `all-MiniLM-L6-v2` model to convert sentences into dense numerical vectors (embeddings). These embeddings capture the semantic meaning of sentences, allowing computers to understand and process textual information more effectively.

The program generates embeddings for sample sentences, displays their dimensions, and prints the first five values of each embedding.

## Objectives
- Understand the concept of sentence embeddings.
- Convert text sentences into numerical vectors.
- Learn how pre-trained embedding models work.
- Understand embedding dimensions and vector representations.
- Explore semantic representation in Natural Language Processing.

## Technologies Used
- **Python** – Programming language.
- **Sentence Transformers** – Generating sentence embeddings.
- **all-MiniLM-L6-v2** – Pre-trained sentence embedding model.
- **NumPy** – Handling numerical embedding arrays.

## Model Used
**all-MiniLM-L6-v2**
- A pre-trained sentence embedding model.
- Converts sentences into 384-dimensional vectors.
- Captures semantic information from text.
- Useful for semantic search, text similarity, and clustering.

## Working Process
1. Load the pre-trained Sentence Transformer model.
2. Create a collection of sample sentences.
3. Generate embeddings for all sentences.
4. Display the total number of sentences.
5. Display the embedding dimensions.
6. Print the complete embedding vectors.
7. Display the first five values of each embedding.

## Installation

Install the required library:

```bash
pip install sentence-transformers
```


## Expected Output
- Total number of input sentences.
- Embedding dimensions (384).
- Numerical embedding vectors for each sentence.
- First five embedding values of every sentence.

## Key Observations
- Each sentence is converted into a numerical vector.
- Each embedding contains 384 numerical values.
- Semantically related sentences can have similar embedding representations.
- Sentence embeddings capture contextual and semantic information beyond individual word frequency.

## Conclusion
This project demonstrates how Sentence Transformers convert natural language sentences into dense numerical vectors. It provides a basic understanding of semantic embeddings and their applications in semantic search, text similarity, and other NLP tasks.

Sreeya
