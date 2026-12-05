#!/usr/bin/env python3
"""Build the course website (MkDocs Material) from the repository's Markdown.

    pip install mkdocs-material
    python3 scripts/site/build.py            # builds ./site
    python3 scripts/site/build.py serve      # live preview on http://127.0.0.1:8000

The Markdown stays written for GitHub. This script copies it into .site/docs and adapts the copy:
  * every <details> block gets markdown="1", so code and lists inside hidden answers render;
  * every page gets a short `description` (its first paragraph) for search engines and link previews;
  * the navigation is built from each page's first heading, in course order.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / ".site"
DOCS = WORK / "docs"

# Top-level tabs, in course order: (tab name, folder or file).
SECTIONS = [
    ("Home", "README.md"),
    ("Roadmap", "ROADMAP.md"),
    ("Setup", "00-setup"),
    ("Git", "git"),
    ("Docker", "docker"),
    ("Kubernetes", "kubernetes"),
    ("CI/CD & Observability", "cicd-observability"),
    ("Cloud-Native Ops", "cloud-native-ops"),
    ("Cheat Sheets", "cheatsheets"),
    ("For Instructors", "SHOWTIME.md"),
]

SKIP_DIRS = {".git", ".site", "site", "__pycache__", "node_modules", ".terraform", "work", "mkdocs.yml"}

DETAILS = re.compile(r"<details(?![^>]*\bmarkdown=)")


def natural_key(path: Path):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", path.name)]


def plain(text: str) -> str:
    """Markdown/HTML inline text to plain text."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)          # images
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)       # links
    text = re.sub(r"<[^>]+>", "", text)                        # html tags
    text = re.sub(r"[`*_]{1,3}", "", text)                     # code, bold, italics
    return re.sub(r"\s+", " ", text).strip()


def title_of(md: Path) -> str:
    in_code = False
    for line in md.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code and line.startswith("# "):
            return plain(line[2:])
    return md.stem.replace("-", " ").capitalize()


def description_of(text: str) -> str:
    """A search-result summary: the "What you'll learn" list if the page has one,
    otherwise its first real paragraph (not a "⏱ 45 min" line), trimmed to ~155 characters."""
    learn = re.search(r"^##[^\n]*what you.ll learn[^\n]*\n((?:[-*] [^\n]*\n)+)", text, re.I | re.M)
    if learn:
        bullets = [plain(b[2:]) for b in learn.group(1).splitlines()]
        desc = "Learn to " + "; ".join(b[0].lower() + b[1:] if b[:2] != b[:2].upper() else b for b in bullets)
    else:
        desc, in_code, para = "", False, []
        for line in text.splitlines() + [""]:
            s = line.strip()
            if s.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if not s or s.startswith(("#", "|", "<", "---", "![", "- [", "* [")) or re.fullmatch(r"[-=*_ ]+", s):
                candidate = plain(" ".join(para))
                para = []
                if len(candidate) >= 50 and not candidate.startswith(("⏱", "⬇")):
                    desc = candidate
                    break
                continue
            para.append(s.lstrip("> "))
    if len(desc) > 155:
        desc = desc[:155].rsplit(" ", 1)[0].rstrip(",.;:") + "…"
    return desc


def adapt(md: Path) -> None:
    text = md.read_text(encoding="utf-8")
    text = DETAILS.sub('<details markdown="1"', text)
    if not text.startswith("---\n"):
        desc = description_of(text)
        if desc:
            text = 'description: "{}"\n---\n\n{}'.format(desc.replace("\\", "").replace('"', "'"), text)
            text = "---\n" + text
    md.write_text(text, encoding="utf-8")


def has_markdown(folder: Path) -> bool:
    return any(folder.rglob("*.md"))


def nav_for(folder: Path, docs: Path):
    """A nav list for a folder: its README first, other pages, then sub-folders in natural order."""
    items = []
    readme = folder / "README.md"
    if readme.exists():
        items.append(str(readme.relative_to(docs)))
    for md in sorted(folder.glob("*.md"), key=natural_key):
        if md.name != "README.md":
            items.append({title_of(md): str(md.relative_to(docs))})
    for sub in sorted((p for p in folder.iterdir() if p.is_dir()), key=natural_key):
        if sub.name in SKIP_DIRS or not has_markdown(sub):
            continue
        pages = list(sub.rglob("*.md"))
        if len(pages) == 1:
            items.append({title_of(pages[0]): str(pages[0].relative_to(docs))})
        else:
            head = sub / "README.md"
            name = title_of(head) if head.exists() else sub.name.replace("-", " ").capitalize()
            items.append({name: nav_for(sub, docs)})
    return items


def yaml_nav(items, indent=0) -> str:
    out, pad = [], "  " * indent
    for item in items:
        if isinstance(item, str):
            out.append(f"{pad}- {item}")
            continue
        (name, value), = item.items()
        name = name.replace('"', "'")
        if isinstance(value, str):
            out.append(f'{pad}- "{name}": {value}')
        else:
            out.append(f'{pad}- "{name}":')
            out.append(yaml_nav(value, indent + 2))
    return "\n".join(out)


def main() -> None:
    shutil.rmtree(WORK, ignore_errors=True)
    shutil.copytree(ROOT, DOCS, ignore=lambda d, names: [n for n in names if n in SKIP_DIRS])
    for md in DOCS.rglob("*.md"):
        adapt(md)

    nav = []
    for tab, target in SECTIONS:
        path = DOCS / target
        nav.append({tab: target if path.is_file() else nav_for(path, DOCS)})

    config = WORK / "mkdocs.yml"
    config.write_text(
        "INHERIT: ../mkdocs.yml\n"
        "docs_dir: docs\n"
        "site_dir: ../site\n"
        "theme:\n  name: material\n  custom_dir: ../scripts/site/overrides\n"
        "not_in_nav: |\n  /**/*.md\n"
        "nav:\n" + yaml_nav(nav) + "\n",
        encoding="utf-8",
    )
    command = sys.argv[1:] or ["build"]
    subprocess.run([sys.executable, "-m", "mkdocs", *command, "-f", str(config)], check=True)


if __name__ == "__main__":
    main()
