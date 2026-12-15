# Code Compass

Chat with any GitHub codebase. Paste a repo URL, ask questions in plain English, and get answers with the source files cited.

## How it works

1. **Clone** the repo and read its code and docs files
2. **Split** files into chunks with a language-aware splitter
3. **Embed** the chunks locally (HuggingFace `all-MiniLM-L6-v2`) and store them in Chroma
4. **Retrieve** the most relevant chunks for a question
5. **Answer** with an LLM (Groq), using only the retrieved context

## Tech stack

LangChain, Chroma, HuggingFace sentence-transformers, Groq, Streamlit

## Run it locally

```bash
git clone https://github.com/pushpendraagarwal/code-compass.git
cd code-compass
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file with your free key from console.groq.com:

```
GROQ_API_KEY=your_key_here
```

Start the app:

```bash
python -m streamlit run app.py
```

## Roadmap

- [x] Phase 1: basic RAG pipeline with Streamlit UI
- [ ] Phase 2: better retrieval (multi-query, hybrid search, reranking, chat history)
- [ ] Phase 3: LangGraph agent (routing, relevance grading, tools)