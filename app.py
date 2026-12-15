import streamlit as st
from ingest.loader import clone_repo, load_files
from ingest.splitter import split_docs
from retrieval.store import build_store, load_store
from chains.qa import ask
from git import GitCommandError
from groq import APIError, RateLimitError

st.title("Codebase QA")

url = st.text_input("GitHub repo URL")

if st.button("Index repo") and url:
    try:
        with st.spinner("Indexing... this can take a few minutes"):
            name, path = clone_repo(url)
            docs = load_files(path)
            if docs:
                chunks = split_docs(docs)
                build_store(chunks, name)
                st.session_state.repo = name
        if docs:
            st.success(f"Indexed {name}: {len(chunks)} chunks")
        else:
            st.error("No code files found in this repo.")
    except ValueError as e:
        st.error(str(e))
    except GitCommandError:
        st.error("Could not clone the repo. Check the URL, and make sure it is public.")

if "history" not in st.session_state:
    st.session_state.history = []

for role, msg in st.session_state.history:
    st.chat_message(role).write(msg)

if "repo" in st.session_state:
    question = st.chat_input("Ask about the code")
    if question:
        st.chat_message("user").write(question)
        try:
            with st.spinner("Thinking..."):
                answer, sources = ask(load_store(st.session_state.repo), question)
        except RateLimitError:
            st.error("Groq rate limit reached. Wait a minute and try again.")
        except APIError:
            st.error("Could not reach the LLM. Check your API key and model name.")
        else:
            full = answer + "\n\n**Sources:** " + ", ".join(sources)
            st.chat_message("assistant").write(full)
            st.session_state.history += [("user", question), ("assistant", full)]