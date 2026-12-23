# PromptForge

A lightweight, local-first toolkit for organizing, testing, and reusing AI prompts.

PromptForge keeps prompts structured instead of scattered across notes and chat histories. It includes a Python command-line app, reusable examples, JSON export, and a prompt-quality checklist.

**Status:** early-stage learning project. It works locally and does not require an API key.

## Features
- Save prompts with title, category, description, and tags.
- List, search, and view saved prompts.
- Add prompts interactively.
- Export the library as JSON.
- Start with writing, coding, study, and product-video examples.
- Store data locally.

## Quick start
Requires Python 3.10+.

```bash
python src/promptforge.py list
python src/promptforge.py search video
python src/promptforge.py show product-video
python src/promptforge.py add
python src/promptforge.py export
```

The first run creates `data/prompts.json` from the example library.

## Project structure
```text
PromptForge/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── requirements.txt
├── .gitignore
├── data/prompts.example.json
├── docs/prompt-quality-checklist.md
├── examples/product-video-brief.md
└── src/promptforge.py
```

## Roadmap
- [x] Local prompt library
- [x] Search and view commands
- [x] Interactive prompt creation
- [x] JSON export
- [ ] Import prompts from JSON
- [ ] Optional web interface
- [ ] Automated prompt evaluation
- [ ] Optional model API integrations

## Why?
Prompt libraries are often spread across documents, chat histories, and personal notes. PromptForge explores a simple, portable way to organize prompts and make them reusable.

## Contributing
Bug reports, documentation improvements, and feature suggestions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
MIT. See [LICENSE](LICENSE).
