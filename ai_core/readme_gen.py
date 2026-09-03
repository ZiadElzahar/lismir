"""Generate README.md from the indexed chunks (no hallucination — real code)."""
import json
from collections import defaultdict
from splitter import chunk_repo

def generate_readme(repo_path: str, project_name: str) -> str:
    chunks = chunk_repo(repo_path)

    # group symbols by file
    files = defaultdict(list)
    for c in chunks:
        if c["symbol"] != "file":
            files[c["file"]].append(c["symbol"])

    lines = [
        f"# {project_name}",
        "",
        "## 📦 Structure",
        "",
    ]
    for file, symbols in sorted(files.items()):
        lines.append(f"### `{file}`")
        for s in symbols:
            lines.append(f"- `{s}()`")
        lines.append("")

    lines += ["## 🚀 Usage", "", "```bash", "pip install -r requirements.txt", "```", ""]
    return "\n".join(lines)

def edit_section(readme: str, section_title: str, new_content: str) -> str:
    """Editor mode: replace one section only."""
    parts = readme.split("\n## ")
    for i, part in enumerate(parts):
        if part.startswith(section_title):
            parts[i] = f"{section_title}\n{new_content}"
    return "\n## ".join(parts)

if __name__ == "__main__":
    print(generate_readme(".", "My Project"))