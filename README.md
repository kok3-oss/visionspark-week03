\# Week 03 – Semantic Document Search Engine



\## 1. Project Objective



Build an independent document search engine for eight fictional workshop descriptions using lexical vectorization and cosine similarity.



\## 2. Technologies Used



\- Python 3.12

\- Counter

\- Regular Expressions

\- Cosine Similarity

\- Python Standard Library



\## 3. Project Structure



```text

week03/

├── w3.py

├── embeddings.py (optional)

├── dense\_search.py (optional)

├── README.md

├── requirements.txt

└── evaluation.csv

```



\## 4. Setup



Python 3.12 is required.



Create virtual environment:



```bash

python -m venv .venv

```



\## 5. Execution



Windows:



```cmd

.venv\\Scripts\\python.exe w3.py

```



\## 6. Implementation



The search engine uses:



1\. Tokenization using regular expressions.

2\. Word-frequency vectors using Counter.

3\. Cosine similarity for document ranking.

4\. Top-three search results.

5\. Upsert and delete operations.

6\. Zero-vector handling.



Each workshop contains:

\- Record ID

\- Title

\- Category

\- Date

\- Description



\## 7. Search Evaluation



Six queries were tested:



| Query | Top Result |

|---|---|

| Python programming loops | W01 |

| Python coding basics | W01 |

| machne learning algorithms | W03 |

| unrelated football topic | No relevant result |

| SQL database course W08 | W08 |

| cloud infrastructure storage | W05 |



See evaluation.csv for actual test results.



\## 8. Observations



\- Exact keyword matching gives strong results.

\- Related words can sometimes retrieve useful records.

\- Misspellings may reduce retrieval quality.

\- Unrelated queries return no relevant results.

\- Stable record IDs support updating and deleting.



\## 9. Vector Database Comparison



| Technology | Offline project | Large hosted application |

|---|---|---|

| FAISS | Good | Good for similarity indexing |

| ChromaDB | Good | Suitable for managed or self-hosted use |

| Pinecone | Not suitable offline | Suitable for hosted vector search |



Migration condition: Move to a dedicated vector database when the dataset, latency, scalability or filtering requirements exceed the needs of the local Python index.



\## 10. Limitations



This project uses lexical Counter vectors, not learned semantic embeddings. It cannot reliably understand synonyms, paraphrases or spelling mistakes. Search scans all records and is intended for a small dataset.



\## 11. Execution Mode



Offline local execution. No API key, GPU or external service is required.



\## 12. Conclusion



The project successfully demonstrates a local document search engine with eight fictional workshop records, similarity ranking, updating, deletion and evaluation.

## 13. Independent Implementation Sequence

### A. Lexical vs Semantic Embeddings

Lexical search matches words that appear in both the query and document. For example, "Python programming" and "Python coding" share the word Python.

A learned semantic embedding can identify related meanings even when the exact words differ. The current project uses lexical vectors only.

### B. Semantic Representation and Vector Spaces

Three example vectors:

- A = (1, 0)
- B = (1, 1)
- C = (0, 1)

Cosine similarity:

- A and B = 0.7071
- A and C = 0.0000

Euclidean distance:

- A to B = 1.0000
- A to C = 1.4142

B is closer to A under both measures.

### C. OpenAI and Gemini Embedding Pseudocode

1. Select an embedding model.
2. Store the model identifier in index metadata.
3. Convert each document into a vector using the selected model.
4. Store document IDs, metadata and vectors.
5. Convert the search query using the same model.
6. Compare compatible vectors and return the highest-scoring records.

API credentials must be stored securely in environment variables.

### D. Cosine Similarity

For vectors A = (1, 0) and B = (1, 1):

Cosine similarity = 0.7071.

For A = (1, 0) and C = (0, 1):

Cosine similarity = 0.0000.

This demonstrates how cosine similarity measures the direction of vectors.

### E. Semantic Search and Similarity Matching

Example queries:

- Python programming loops — W01 is the highest result.
- Machine learning algorithms — W03 is the highest result.
- Cloud infrastructure storage — W05 is the highest result.
- Unrelated football topic — no result is displayed.

These results come from lexical similarity, not learned semantic embeddings.

### F. Metadata vs Searchable Content

Metadata fields:
- Record ID
- Title
- Category
- Date

Searchable content:
- Workshop description
- Relevant title and category terms
- Record ID for course-code searches

Metadata helps identify and filter records, while searchable content is used to calculate similarity.

### G. Insertion, Retrieval and Deletion

The project demonstrates:

- Insert: Add a workshop using a unique ID.
- Update: Replace W01 with Advanced Python.
- Retrieve: Search for Advanced Python.
- Delete: Remove W08 and verify that it is absent.

The executed baseline test finishes with seven records after deletion.

### H. FAISS, ChromaDB and Pinecone Comparison

| Technology | Small offline project | Large application |
|---|---|---|
| FAISS | Suitable | Similarity indexing |
| ChromaDB | Suitable | Local or hosted deployments |
| Pinecone | Requires hosted service | Managed vector search |

Migration condition: Consider a vector database when dataset size, search speed, filtering or scaling requirements exceed the needs of the local Python index.

### I. Known Limitations

- Uses lexical Counter vectors instead of learned embeddings.
- Does not reliably understand synonyms or paraphrases.
- Misspellings can reduce search accuracy.
- Searches every stored record.
- Designed for a small fictional dataset.

## 14. Final Conclusion

The Week 03 project implements a local document search engine using Python, Counter and cosine similarity. It includes eight fictional workshop records, six search queries, top-three ranking, update and delete operations, and zero-vector handling.

All required baseline tests were executed successfully. Optional learned embedding integration was not implemented in this version.



