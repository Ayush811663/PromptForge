#!/usr/bin/env python3
"""PromptForge: a small local-first prompt library CLI."""
import argparse
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_FILE = DATA_DIR / "prompts.json"
EXAMPLE_FILE = DATA_DIR / "prompts.example.json"

def load_prompts():
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text(EXAMPLE_FILE.read_text(encoding="utf-8"), encoding="utf-8")
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))

def save_prompts(prompts):
    DATA_FILE.write_text(json.dumps(prompts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def cmd_list(_args):
    prompts = load_prompts()
    if not prompts:
        print("No prompts saved yet. Use: python src/promptforge.py add")
        return
    for item in prompts:
        print(f'{item["id"]:<18} {item["title"]} [{item["category"]}]')

def cmd_search(args):
    query = args.query.lower()
    matches = [p for p in load_prompts() if query in json.dumps(p, ensure_ascii=False).lower()]
    if not matches:
        print("No matching prompts found.")
        return
    for p in matches:
        print(f'{p["id"]}: {p["title"]} — {p["description"]}')

def cmd_show(args):
    for p in load_prompts():
        if p["id"] == args.prompt_id:
            print(f'\n{p["title"]}\nCategory: {p["category"]}')
            print(f'Description: {p["description"]}')
            print(f'Tags: {", ".join(p.get("tags", []))}\n')
            print(p["prompt"])
            return
    print(f'Prompt not found: {args.prompt_id}')

def cmd_add(_args):
    prompts = load_prompts()
    prompt_id = input("Unique ID (e.g. study-plan): ").strip()
    if not prompt_id or any(p["id"] == prompt_id for p in prompts):
        print("A unique, non-empty ID is required.")
        return
    title = input("Title: ").strip()
    category = input("Category: ").strip() or "general"
    description = input("Short description: ").strip()
    print("Enter prompt text. Finish with a line containing only END.")
    lines = []
    while True:
        line = input()
        if line == "END":
            break
        lines.append(line)
    if not title or not lines:
        print("Title and prompt text are required; nothing saved.")
        return
    tags = [x.strip() for x in input("Tags (comma-separated): ").split(",") if x.strip()]
    prompts.append({
        "id": prompt_id, "title": title, "category": category,
        "description": description, "tags": tags, "prompt": "\n".join(lines),
        "created_at": datetime.now(timezone.utc).isoformat()
    })
    save_prompts(prompts)
    print(f"Saved prompt: {prompt_id}")

def cmd_export(_args):
    prompts = load_prompts()
    out = ROOT / "promptforge-export.json"
    out.write_text(json.dumps(prompts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Exported {len(prompts)} prompts to {out}")

def main():
    parser = argparse.ArgumentParser(description="Organize and reuse AI prompts locally.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List all prompts").set_defaults(func=cmd_list)
    search = sub.add_parser("search", help="Search prompt titles, tags, and text")
    search.add_argument("query")
    search.set_defaults(func=cmd_search)
    show = sub.add_parser("show", help="Display a prompt")
    show.add_argument("prompt_id")
    show.set_defaults(func=cmd_show)
    sub.add_parser("add", help="Add a prompt interactively").set_defaults(func=cmd_add)
    sub.add_parser("export", help="Export prompts to JSON").set_defaults(func=cmd_export)
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
