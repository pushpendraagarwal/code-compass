from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

load_dotenv()


def get_llm():
    return ChatGroq(model="openai/gpt-oss-120b", temperature=0)

PROMPT = ChatPromptTemplate.from_template(
    """You are a code assistant. Answer ONLY from the context below.
Mention the file paths you used. If the answer is not in the context, say you don't know.

Context:
{context}

Question: {question}"""
)


def format_docs(docs):
    return "\n\n".join(
        f"File: {d.metadata['file_path']}\n{d.page_content}" for d in docs
    )

def ask(store, question, k=4):
    docs = store.as_retriever(search_kwargs={"k": k}).invoke(question)
    chain = PROMPT | get_llm() | StrOutputParser()
    answer = chain.invoke({"context": format_docs(docs), "question": question})
    sources = sorted({d.metadata["file_path"] for d in docs})
    return answer, sources