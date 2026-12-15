import streamlit as st
from ingest.loader import clone_repo, load_files
from ingest.splitter import split_docs
from retrieval.store import build_store, load_store
from chains.qa import ask

st.title("Codebase QA")

url = st.text_input("GitHub repo URL")

if st.button("Index repo") and url:
    with st.spinner("Indexing... this can take a few minutes"):
        name, path = clone_repo(url)
        chunks = split_docs(load_files(path))
        build_store(chunks, name)
        st.session_state.repo = name
    st.success(f"Indexed {name}: {len(chunks)} chunks")

if "history" not in st.session_state:
    st.session_state.history = []

for role, msg in st.session_state.history:
    st.chat_message(role).write(msg)

if "repo" in st.session_state:
    question = st.chat_input("Ask about the code")
    if question:
        st.chat_message("user").write(question)
        answer, sources = ask(load_store(st.session_state.repo), question)
        full = answer + "\n\n**Sources:** " + ", ".join(sources)
        st.chat_message("assistant").write(full)
        st.session_state.history += [("user", question), ("assistant", full)]