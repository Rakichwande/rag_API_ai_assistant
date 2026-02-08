# rag_API_ai_assistant

# Simple RAG System

A minimal Retrieval-Augmented Generation (RAG) implementation that lets your local AI answer questions based on your own documents.

## What This Does

1. **Loads your text files** and splits them into chunks
2. **Searches for relevant chunks** when you ask a question (simple keyword matching)
3. **Injects those chunks** into the prompt sent to Ollama
4. **Gets an answer** from your local AI that's grounded in your documents

## Prerequisites

- Python 3.7+
- Ollama installed and running (`ollama serve`)
- A model pulled (e.g., `ollama pull llama3.2`)

## Installation

1. Install required package:
```bash
pip install requests
```

That's it! No fancy dependencies needed.

## Quick Start

### Option 1: Run the Demo

```bash
python3 simple_rag.py
```

This will:
- Create a sample knowledge base file
- Load and chunk it
- Ask two example questions
- Show you the search results and AI answers

### Option 2: Use With Your Own Files

```python
from simple_rag import SimpleRAG

# Initialize
rag = SimpleRAG()

# Load your document(s)
rag.load_text_file("my_notes.txt")
rag.load_text_file("project_docs.txt")

# Ask questions
rag.ask("What is the project deadline?")
rag.ask("How do I configure the database?")
```

## How It Works

### 1. Chunking
The system splits your documents into ~500 character chunks (you can adjust this). It tries to keep paragraphs together.

```python
rag.load_text_file("myfile.txt", chunk_size=500)
```

### 2. Search
When you ask a question, it:
- Finds chunks with matching keywords
- Scores them (more matches = higher score)
- Gives bonus points for exact phrase matches
- Returns the top 3 most relevant chunks

### 3. Context Injection
The relevant chunks are inserted into the prompt like this:

```
Based on the following information:

[Chunk 1]
---
[Chunk 2]
---
[Chunk 3]

Please answer this question: [Your question]
```

### 4. AI Response
Ollama receives this prompt and generates an answer based on the context.

## Customization

### Use a Different Model
```python
rag.ask("What is X?", model="mistral")
```

### Adjust Temperature
```python
rag.ask("Explain this", temperature=0.3)  # More focused
rag.ask("Be creative", temperature=0.9)   # More creative
```

### Get More/Fewer Chunks
```python
# Edit the search method call in ask()
results = self.search(question, top_k=5)  # Get 5 chunks instead of 3
```

### Different Chunk Size
```python
rag.load_text_file("big_file.txt", chunk_size=1000)  # Larger chunks
```

## What's Missing (By Design)

This is intentionally minimal to teach the concept. Real RAG systems add:

- **Vector embeddings** - Instead of keyword matching, convert text to numbers and find semantic similarity
- **Vector databases** - Efficient storage and search (Chroma, Pinecone, etc.)
- **Better chunking** - Preserve semantic meaning, use overlap
- **Metadata** - Track dates, authors, sources
- **Reranking** - First get 20 candidates, then rerank to find best 3
- **Caching** - Don't recompute embeddings every time

But for learning, this simple version shows you **exactly** how RAG works without the abstractions.

## Troubleshooting

### "Cannot connect to Ollama"
Make sure Ollama is running:
```bash
ollama serve
```

### "No relevant information found"
Your question might not match keywords in your documents. Try:
- Rephrasing the question
- Adding more documents
- Checking that your text files loaded correctly

### Slow responses
- Use a smaller model (`llama3.2` instead of `llama3.2:70b`)
- Reduce chunk_size to send less context
- Reduce top_k to search fewer chunks

## Next Steps

Once you understand this, you can:

1. **Add embeddings** - Use `sentence-transformers` to create vector representations
2. **Add a vector DB** - Use ChromaDB or FAISS for efficient similarity search
3. **Build an API** - Wrap this in FastAPI so you can query it from anywhere
4. **Add memory** - Store conversation history
5. **Support more file types** - PDFs, DOCX, etc.

But get this working first. Build understanding from the ground up.

## File Structure

```
your_project/
├── simple_rag.py          # The RAG system
├── sample_knowledge.txt   # Auto-generated demo file
└── your_documents.txt     # Your own files
```

## Example Session

```python
>>> from simple_rag import SimpleRAG
>>> rag = SimpleRAG()
>>> rag.load_text_file("python_notes.txt")
Loading file: python_notes.txt
Created 12 chunks

>>> rag.ask("How do I create a virtual environment?")

============================================================
Question: How do I create a virtual environment?
============================================================

🔍 Searching knowledge base...
✓ Found 3 relevant chunks

Chunk 1 (score: 15, source: python_notes.txt):
  Creating a Virtual Environment:
  You can create a virtual environment using the venv module:
  python3 -m venv myenv
  ...

🤖 Asking AI...

Answer:
To create a virtual environment, you can use Python's built-in venv module
with the command: python3 -m venv myenv

This will create a new directory called 'myenv' containing the isolated
Python environment...
```

## License

Do whatever you want with this code. Learn from it, modify it, break it, improve it.