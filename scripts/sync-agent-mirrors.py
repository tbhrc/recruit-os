from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'AGENTS.md'
TARGETS = [
    ('CLAUDE.md', 'Claude Code'),
    ('GEMINI.md', 'Gemini'),
]

BANNER = """# {name}.md

> AUTO-GENERATED FILE. DO NOT EDIT DIRECTLY.
> Source of truth: `AGENTS.md`
> To refresh this file, run: `python scripts/sync-agent-mirrors.py`

"""


def main() -> None:
    body = SOURCE.read_text(encoding='utf-8')

    for filename, display_name in TARGETS:
        title = filename.replace('.md', '')
        content = BANNER.format(name=title)
        content += f"This file mirrors `AGENTS.md` for {display_name}.\n\n---\n\n"
        content += body
        (ROOT / filename).write_text(content, encoding='utf-8')
        print(f'Synced {filename} from AGENTS.md')


if __name__ == '__main__':
    main()
