# Document Similarity Using TF-IDF and Cosine Similarity

## Description
This project demonstrates a simple document similarity and information retrieval system using **TF-IDF (Term Frequency-Inverse Document Frequency) and Cosine Similarity**.

The program accepts a search query from the user, converts the query and a collection of sample documents into numerical TF-IDF vectors, and calculates the similarity between them using cosine similarity.

Based on the similarity scores, the system identifies and displays the most relevant document matching the user's search query.

## Objectives
- Understand TF-IDF-based text vectorization.
- Convert documents and user queries into numerical vectors.
- Calculate similarity between text documents.
- Understand cosine similarity in Natural Language Processing.
- Identify the most relevant document based on a search query.

## Technologies Used
- **Python** – Programming language.
- **Scikit-learn** – Machine learning library.
- **TfidfVectorizer** – Converts text into TF-IDF vectors.
- **Cosine Similarity** – Measures similarity between document vectors.

## Working Process
1. Create a collection of sample documents.
2. Accept a search query from the user.
3. Convert all documents into TF-IDF vectors.
4. Convert the user query into a TF-IDF vector.
5. Calculate cosine similarity between the query and each document.
6. Display similarity scores for all documents.
7. Identify and display the most relevant document.

## Installation

Install the required library:

```bash
pip install scikit-learn
```

## Expected Output
- User search query.
- Similarity scores for all sample documents.
- Display of each document.
- Most relevant document based on the query.

## Key Observations
- TF-IDF represents text as numerical vectors.
- Cosine similarity measures the similarity between two vectors.
- A higher similarity score indicates a closer match.
- A score closer to 1 indicates greater similarity, while a score closer to 0 indicates less similarity.

## Conclusion
This project demonstrates how TF-IDF and cosine similarity can be combined to build a basic document retrieval system. It helps identify relevant documents based on user queries and introduces fundamental concepts used in search engines and Natural Language Processing.


Sreeya
