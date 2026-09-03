"""RepoHelper: looks at git diff → decides main or feature branch, explains why."""
import subprocess

RISKY_PATHS = ["ai_core/", "tests/", "requirements"]   # AI stack = risky
SAFE_PATHS = ["README.md", "docs/"]

def get_changed_files() -> list[str]:
    out = subprocess.run(
        ["git", "diff", "--name-only", "HEAD"],
        capture_output=True, text=True
    )
    return [f for f in out.stdout.splitlines() if f.strip()]

def decide() -> dict:
    files = get_changed_files()
    if not files:
        return {"decision": "main", "reason": "No changes detected."}

    risky = [f for f in files if any(f.startswith(p) for p in RISKY_PATHS)]
    safe  = [f for f in files if any(f.startswith(p) for p in SAFE_PATHS)]

    if len(files) == len(safe):                        # docs only
        return {"decision": "main", "reason": "Docs-only change, low risk ✅"}
    if risky:                                          # touches AI core
        return {
            "decision": "branch",
            "reason": f"Touches AI core ({', '.join(risky[:3])}) — risky ❌",
            "suggested_branch": "feat/new-feature",
        }
    if len(files) > 3:
        return {"decision": "branch", "reason": "Large change (>3 files) ❌"}

    return {"decision": "main", "reason": "Small, low-risk change ✅"}

if __name__ == "__main__":
    print(decide())