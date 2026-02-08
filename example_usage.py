#!/usr/bin/env python3
"""
Example: Using Simple RAG with your own documents

This shows how to:
1. Load multiple files
2. Ask multiple questions
3. See what the system is actually doing
"""

from simple_rag import SimpleRAG


def example_personal_notes():
    """Load personal notes and ask questions"""
    
    print("="*60)
    print("Example: Personal Knowledge Base")
    print("="*60 + "\n")
    
    # Initialize RAG
    rag = SimpleRAG()
    
    # Create a sample personal notes file
    with open("my_learning_log.txt", "w", encoding="utf-8") as f:
        f.write("""Week 1: Understanding APIs

An API (Application Programming Interface) is like a bridge between programs.
When I want my app to talk to an AI, the API handles the communication.

Key insight: APIs are just structured ways for programs to exchange data.
Most modern APIs use HTTP requests - the same protocol web browsers use.

In Python, I can use the 'requests' library to call APIs.

Example workflow:
1. My app sends a question (HTTP POST request)
2. API receives it and processes it
3. AI generates a response
4. API sends response back (HTTP response)
5. My app displays the answer

---

Week 2: Local AI with Ollama

Instead of paying for cloud APIs, I can run AI models locally using Ollama.

Advantages:
- No internet required
- Free to use
- Full control over the model
- Privacy - my data stays on my machine
- Great for learning

Commands I learned:
- ollama pull llama3.2    # Download a model
- ollama list             # See installed models  
- ollama run llama3.2     # Run interactively
- ollama serve            # Start API server

The API runs on http://localhost:11434 by default.

---

Week 3: RAG Concept

RAG = Retrieval-Augmented Generation

The problem: AI models don't know about MY specific documents, notes, or data.

The solution: 
1. When I ask a question, first SEARCH my documents
2. Find relevant chunks of text
3. INJECT those chunks into the prompt
4. AI answers based on my documents + its knowledge

This is how ChatGPT plugins work, how customer service bots know company policies,
and how coding assistants know your codebase.

Components:
- Document loader (reads files)
- Chunker (splits into pieces)
- Retriever (searches for relevant pieces)
- Generator (AI that creates the answer)

Next step: Build a minimal version to understand each component.

---

Week 4: Development Environment

Set up proper Python environment:

1. Check Python version: python3 --version
2. Create project folder: mkdir ai_assistant
3. Create virtual environment: python3 -m venv venv
4. Activate it: source venv/bin/activate
5. Install dependencies: pip install requests

Virtual environments prevent package conflicts and keep projects isolated.

Always activate before working:
source venv/bin/activate

Deactivate when done:
deactivate

Pro tip: Add venv/ to .gitignore so you don't commit it.
""")
    
    # Load the learning log
    rag.load_text_file("my_learning_log.txt", chunk_size=600)
    
    # Ask questions about what we learned
    questions = [
        "What are the advantages of using Ollama?",
        "What is RAG and why do I need it?",
        "How do I activate my virtual environment?",
    ]
    
    for question in questions:
        rag.ask(question, temperature=0.5)
        print("\n" + "-"*60 + "\n")


def example_project_documentation():
    """Example with project-specific documentation"""
    
    print("\n" + "="*60)
    print("Example: Project Documentation")
    print("="*60 + "\n")
    
    # Create sample project docs
    with open("project_setup.txt", "w", encoding="utf-8") as f:
        f.write("""Project: AI Assistant Setup Guide

Database Configuration:
The project uses SQLite for local storage.
Database file: data/knowledge.db
Connection string: sqlite:///data/knowledge.db

To initialize the database:
python scripts/init_db.py

---

API Endpoints:
/api/ask - POST - Send a question, get an answer
/api/load - POST - Load a new document into the knowledge base
/api/search - GET - Search the knowledge base
/api/models - GET - List available Ollama models

All endpoints return JSON.

Authentication: Not implemented yet (local use only)

---

Directory Structure:
project/
├── app.py              # Main application
├── simple_rag.py       # RAG implementation
├── requirements.txt    # Python dependencies
├── data/              # Database and documents
│   ├── knowledge.db   # SQLite database
│   └── uploads/       # User-uploaded documents
└── scripts/
    └── init_db.py     # Database initialization

---

Deployment Notes:
For local use only - Ollama must be running.
Future: Could deploy with Docker, but need to handle Ollama installation.

Security: No authentication implemented. Do not expose to internet.
""")
    
    rag = SimpleRAG()
    rag.load_text_file("project_setup.txt", chunk_size=400)
    
    # Technical questions
    rag.ask("What database does this project use and where is it?")
    print("\n" + "-"*60 + "\n")
    rag.ask("What API endpoints are available?")


def example_combining_sources():
    """Show how RAG searches across multiple files"""
    
    print("\n" + "="*60)
    print("Example: Multiple Knowledge Sources")
    print("="*60 + "\n")
    
    rag = SimpleRAG()
    
    # Load both files we created
    rag.load_text_file("my_learning_log.txt", chunk_size=600)
    rag.load_text_file("project_setup.txt", chunk_size=400)
    
    print(f"Total chunks loaded: {len(rag.chunks)}\n")
    
    # This question should pull from both sources
    rag.ask("How do I set up my development environment for this project?")


if __name__ == "__main__":
    # Run examples
    example_personal_notes()
    
    input("\nPress Enter to continue to next example...")
    example_project_documentation()
    
    input("\nPress Enter to see combined search example...")
    example_combining_sources()
    
    print("\n" + "="*60)
    print("Examples complete!")
    print("="*60)
    print("\nThe files created:")
    print("  - my_learning_log.txt")
    print("  - project_setup.txt")
    print("\nYou can modify these or create your own, then:")
    print("  from simple_rag import SimpleRAG")
    print("  rag = SimpleRAG()")
    print("  rag.load_text_file('your_file.txt')")
    print("  rag.ask('your question')")