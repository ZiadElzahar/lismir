"""FastAPI server the VS Code extension calls."""
from fastapi import FastAPI
from search import search
from readme_gen import generate_readme
from repohelper import decide

app = FastAPI()

@app.get("/search")
def do_search(q: str):
    return {"results": search(q)}

@app.get("/readme")
def do_readme(name: str = "My Project"):
    return {"readme": generate_readme(".", name)}

@app.get("/repohelper")
def do_repohelper():
    return decide()

# run:  uvicorn server:app --port 8000