#!/usr/bin/env python3
"""
Minimal RAG (Retrieval-Augmented Generation) System
This demonstrates the core concept: search your documents, inject context into AI prompts
"""

import os
import re
from typing import List, Tuple
import requests
import json


class SimpleRAG:
    def __init__(self, ollama_url: str = "http://localhost:11434"):
        """
        Initialize the RAG system
        
        Args:
            ollama_url: URL where Ollama is running (default: localhost:11434)
        """
        self.ollama_url = ollama_url
        self.chunks = []
        self.chunk_sources = []  # Track which file each chunk came from
    
    def load_text_file(self, filepath: str, chunk_size: int = 500):
        """
        Load a text file and split it into chunks
        
        Args:
            filepath: Path to the text file
            chunk_size: Approximate number of characters per chunk
        """
        print(f"Loading file: {filepath}")
        
        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read()
        
        # Simple chunking: split by paragraphs, then combine into chunks
        paragraphs = text.split('\n\n')
        
        current_chunk = ""
        for para in paragraphs:
            para = para.strip()
            if not para:
                continue
            
            # If adding this paragraph exceeds chunk_size, save current chunk
            if len(current_chunk) + len(para) > chunk_size and current_chunk:
                self.chunks.append(current_chunk.strip())
                self.chunk_sources.append(filepath)
                current_chunk = para
            else:
                current_chunk += "\n\n" + para if current_chunk else para
        
        # Don't forget the last chunk
        if current_chunk:
            self.chunks.append(current_chunk.strip())
            self.chunk_sources.append(filepath)
        
        print(f"Created {len(self.chunks)} chunks")
    
    def search(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """
        Search for relevant chunks using simple keyword matching
        
        Args:
            query: Search query
            top_k: Number of top results to return
            
        Returns:
            List of (chunk_text, relevance_score) tuples
        """
        query_lower = query.lower()
        query_words = set(re.findall(r'\w+', query_lower))
        
        scored_chunks = []
        
        for idx, chunk in enumerate(self.chunks):
            chunk_lower = chunk.lower()
            chunk_words = set(re.findall(r'\w+', chunk_lower))
            
            # Simple relevance score: number of matching words
            matches = len(query_words & chunk_words)
            
            # Bonus points for exact phrase matches
            if query_lower in chunk_lower:
                matches += 10
            
            if matches > 0:
                scored_chunks.append((chunk, matches, idx))
        
        # Sort by score (descending) and take top_k
        scored_chunks.sort(key=lambda x: x[1], reverse=True)
        
        results = []
        for chunk, score, idx in scored_chunks[:top_k]:
            source = self.chunk_sources[idx]
            results.append((chunk, score, source))
        
        return results
    
    def ask(self, question: str, model: str = "llama3.2", temperature: float = 0.7):
        """
        Ask a question using RAG: search documents, inject context, query Ollama
        
        Args:
            question: Your question
            model: Ollama model to use
            temperature: Creativity level (0.0 = focused, 1.0 = creative)
        """
        print(f"\n{'='*60}")
        print(f"Question: {question}")
        print(f"{'='*60}\n")
        
        # Step 1: Search for relevant chunks
        print("🔍 Searching knowledge base...")
        results = self.search(question, top_k=3)
        
        if not results:
            print("⚠️  No relevant information found in documents")
            context = "No relevant information available."
        else:
            print(f"✓ Found {len(results)} relevant chunks\n")
            
            # Display what we found
            for i, (chunk, score, source) in enumerate(results, 1):
                print(f"Chunk {i} (score: {score}, source: {os.path.basename(source)}):")
                print(f"  {chunk[:200]}..." if len(chunk) > 200 else f"  {chunk}")
                print()
            
            # Combine chunks into context
            context = "\n\n---\n\n".join([chunk for chunk, _, _ in results])
        
        # Step 2: Build the prompt with context
        prompt = f"""Based on the following information:

{context}

Please answer this question: {question}

If the information above doesn't contain the answer, say so clearly."""
        
        # Step 3: Query Ollama
        print("🤖 Asking AI...\n")
        
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": temperature
                },
                timeout=60
            )
            
            if response.status_code == 200:
                answer = response.json()['response']
                print(f"Answer:\n{answer}")
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
        
        except requests.exceptions.ConnectionError:
            print(f"❌ Cannot connect to Ollama at {self.ollama_url}")
            print("   Make sure Ollama is running: ollama serve")
        except Exception as e:
            print(f"❌ Error: {e}")


def main():
    """Demo: Load a document and ask questions"""
    
    # Initialize RAG system
    rag = SimpleRAG()
    
    # Example: Load a sample document
    # Create a sample file if it doesn't exist
    sample_file = "sample_knowledge.txt"
    
    if not os.path.exists(sample_file):
        print("Creating sample knowledge base...")
        with open(sample_file, 'w', encoding='utf-8') as f:
            f.write("""Python Virtual Environments

A virtual environment is an isolated Python environment that allows you to install packages without affecting your system Python installation.

Creating a Virtual Environment:
You can create a virtual environment using the venv module:
python3 -m venv myenv

This creates a new directory called 'myenv' containing the virtual environment.

Activating the Environment:
On Linux/Mac: source myenv/bin/activate
On Windows: myenv\\Scripts\\activate

Once activated, your terminal prompt will show the environment name.

Installing Packages:
With the environment activated, use pip to install packages:
pip install requests
pip install flask

These packages are installed only in this virtual environment.

Deactivating:
To exit the virtual environment, simply type:
deactivate

---

Ollama Installation and Usage

Ollama is a tool for running large language models locally on your computer.

Installation:
On Linux: curl -fsSL https://ollama.com/install.sh | sh
On Mac: Download from ollama.com
On Windows: Download the installer

Running Ollama:
Start the Ollama server:
ollama serve

Download a model:
ollama pull llama3.2

Run a model interactively:
ollama run llama3.2

List installed models:
ollama list

Using Ollama API:
Ollama provides a REST API at http://localhost:11434
You can send requests to generate text programmatically.

---

RAG (Retrieval-Augmented Generation)

RAG is a technique that enhances AI responses by retrieving relevant information from a knowledge base.

How RAG Works:
1. User asks a question
2. System searches through documents to find relevant chunks
3. Relevant chunks are injected into the AI prompt as context
4. AI generates an answer based on both the question and the retrieved context

Benefits:
- AI can answer questions about your specific documents
- Reduces hallucination by grounding responses in real data
- Allows AI to work with information beyond its training data

Basic RAG Components:
- Document loader: Reads your files
- Chunker: Splits documents into manageable pieces
- Retriever: Searches for relevant chunks
- Generator: AI model that produces the final answer
""")
        print(f"✓ Created {sample_file}\n")
    
    # Load the document
    rag.load_text_file(sample_file, chunk_size=400)
    
    print("\n" + "="*60)
    print("RAG System Ready!")
    print("="*60)
    
    # Ask some questions
    rag.ask("How do I activate a virtual environment on Linux?")
    
    print("\n" + "="*60 + "\n")
    
    rag.ask("What is RAG and why is it useful?")
    
    print("\n" + "="*60)
    print("\nTry it yourself:")
    print("  from simple_rag import SimpleRAG")
    print("  rag = SimpleRAG()")
    print("  rag.load_text_file('your_file.txt')")
    print("  rag.ask('your question')")


if __name__ == "__main__":
    main()