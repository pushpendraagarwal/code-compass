from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

LANG_MAP = {
    ".py": Language.PYTHON,
    ".js": Language.JS,
    ".ts": Language.TS,
    ".java": Language.JAVA,
    ".md": Language.MARKDOWN,
    ".go": Language.GO,
    ".cpp": Language.CPP,
    ".html": Language.HTML,
}


def split_docs(docs, chunk_size=1000, chunk_overlap=100):
    chunks = []
    for doc in docs:
        splitter = RecursiveCharacterTextSplitter.from_language(
            LANG_MAP[doc.metadata["ext"]],
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            add_start_index=True,
        )
        chunks.extend(splitter.split_documents([doc]))
    return chunks