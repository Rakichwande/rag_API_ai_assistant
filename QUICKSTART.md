# Quick Start Guide

Get your RAG system running in 5 minutes.

## Step 1: Make Sure Ollama is Running

Open a terminal and run:
```bash
ollama serve
```

Leave this running. In a new terminal, verify it works:
```bash
ollama list
```

If you don't have a model yet:
```bash
ollama pull llama3.2
```

## Step 2: Install Python Dependency

In your project folder (where you saved these files):
```bash
pip install requests
```

Or if you're using a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install requests
```

## Step 3: Run the Demo

```bash
python3 simple_rag.py
```

This will:
- Create a sample knowledge base
- Show you how the search works
- Ask two questions and show the answers

## Step 4: Try the Examples

```bash
python3 example_usage.py
```

This creates example documents and shows you different use cases.

## Step 5: Use With Your Own Files

Create a Python file (e.g., `my_test.py`):

```python
from simple_rag import SimpleRAG

# Initialize
rag = SimpleRAG()

# Load your document
rag.load_text_file("your_notes.txt")

# Ask questions
rag.ask("What did I write about X?")
```

Then run it:
```bash
python3 my_test.py
```

## Common Issues

### "Cannot connect to Ollama"
- Make sure `ollama serve` is running in another terminal
- Check that it's running on the default port (11434)

### "ModuleNotFoundError: No module named 'requests'"
- Install it: `pip install requests`
- Make sure you're in your virtual environment if you created one

### "No such file or directory"
- Make sure you're in the right directory (where you saved the files)
- Check the file path is correct

### Responses are slow
- Normal! Local AI is slower than cloud APIs
- Use a smaller model: `rag.ask("question", model="llama3.2:1b")`

## What to Try Next

1. **Add your own documents** - Load your notes, documentation, anything
2. **Experiment with chunk sizes** - See how it affects answers
3. **Try different models** - Compare llama vs mistral
4. **Build an API** - Wrap this in FastAPI (next step in your journey)

## Understanding What's Happening

When you run `rag.ask("question")`, this is what happens:

1. **Search phase**: The system looks through all chunks for keyword matches
   - You'll see: "🔍 Searching knowledge base..."
   - Shows which chunks matched and their scores

2. **Context building**: Top chunks are combined into a context block
   - You'll see: The actual text chunks that were found
   
3. **Prompt creation**: Your question + context are formatted into a prompt
   - Hidden from view, but it's constructing the full prompt

4. **AI query**: The prompt is sent to Ollama
   - You'll see: "🤖 Asking AI..."
   
5. **Response**: Ollama returns an answer based on the context
   - You'll see: The final answer

## Debugging Tips

Want to see what's being sent to the AI? Add this to `simple_rag.py`:

```python
# In the ask() method, after building the prompt
print("\n--- PROMPT SENT TO AI ---")
print(prompt)
print("--- END PROMPT ---\n")
```

This shows you exactly what context the AI is seeing.

## Ready?

Run:
```bash
python3 simple_rag.py
```

And watch how RAG works!