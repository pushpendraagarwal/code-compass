import os
import shutil
from git import Repo
from langchain_core.documents import Document

ALLOWED_EXT = {".py", ".js", ".ts", ".java", ".md", ".go", ".cpp", ".html"}
SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build"}

def clone_repo(url, dest="repos"):
    if not url.startswith("https://github.com/"):
        raise ValueError("Please enter a valid GitHub repo URL")

    name = url.rstrip("/").removesuffix(".git").split("/")[-1]
    path = os.path.join(dest, name)
    if os.path.exists(path):
        shutil.rmtree(path)
    Repo.clone_from(url, path, depth=1)
    return name, path

def load_files(path):
    docs = []
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            ext = os.path.splitext(f)[1]
            if ext not in ALLOWED_EXT:
                continue
            full = os.path.join(root, f)
            try:
                with open(full, encoding="utf-8") as fh:
                    text = fh.read()
            except Exception:
                continue
            if text.strip():
                docs.append(Document(
                    page_content=text,
                    metadata={"file_path": os.path.relpath(full, path), "ext": ext},
                ))
    return docs