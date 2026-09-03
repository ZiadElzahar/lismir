import * as vscode from "vscode";

const SERVER = "http://localhost:8000";

async function callServer(path: string): Promise<any> {
  const res = await fetch(`${SERVER}${path}`);
  return res.json();
}

export function activate(context: vscode.ExtensionContext) {
  // 🔍 Search command
  context.subscriptions.push(
    vscode.commands.registerCommand("repohelper.search", async () => {
      const q = await vscode.window.showInputBox({ prompt: "Search code..." });
      if (!q) return;
      const { results } = await callServer(`/search?q=${encodeURIComponent(q)}`);
      const items = results.map((r: any) => ({
        label: `📄 ${r.symbol}()`,
        description: r.file,
        detail: r.docstring || "",
      }));
      const pick = await vscode.window.showQuickPick(items, { placeHolder: "Results" });
      if (pick) vscode.workspace.openTextDocument(pick.description).then(vscode.window.showTextDocument);
    })
  );

  // 🤖 RepoHelper command
  context.subscriptions.push(
    vscode.commands.registerCommand("repohelper.decide", async () => {
      const d = await callServer("/repohelper");
      vscode.window.showInformationMessage(
        `RepoHelper: ${d.decision === "main" ? "✅ main" : "❌ new branch"} — ${d.reason}`
      );
    })
  );
}