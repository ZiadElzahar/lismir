"""TreeSplitter: splits code into semantic chunks (functions, classes).
Never cuts a function in half — each chunk is self-contained."""
import ast

def chunk_python_file(file_path: str, source: str) -> list[dict]:
    chunks = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        # fallback: whole file as one chunk
        return [{"file": file_path, "symbol": "file", "type": "file",
                 "code": source}]

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            chunk = ast.get_source_segment(source, node)
            docstring = ast.get_docstring(node) or ""
            chunks.append({
                "file": file_path,
                "symbol": node.name,
                "type": type(node).__name__,
                "docstring": docstring,
                "code": chunk,
            })
    return chunks


def chunk_repo(repo_path: str) -> list[dict]:
    """Walk the whole repo, chunk every .py file."""
    from pathlib import Path
    all_chunks = []
    for py_file in Path(repo_path).rglob("*.py"):
        if "venv" in str(py_file) or ".git" in str(py_file):
            continue
        source = py_file.read_text(encoding="utf-8", errors="ignore")
        all_chunks.extend(chunk_python_file(str(py_file), source))
    return all_chunks