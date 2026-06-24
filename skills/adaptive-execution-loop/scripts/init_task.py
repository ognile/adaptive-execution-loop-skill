#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if not slug:
        raise ValueError("task slug must contain letters or digits")
    return slug


def title_from_slug(slug: str) -> str:
    return " ".join(part.capitalize() for part in slug.split("-"))


def main() -> int:
    parser = argparse.ArgumentParser(description="create a compact docs/execution task tracker")
    parser.add_argument("task_slug", help="task slug or freeform task name")
    parser.add_argument("--repo-root", default=".", help="repo root containing docs/")
    parser.add_argument("--title", help="human title for task.md")
    parser.add_argument("--dry-run", action="store_true", help="print actions without writing files")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).expanduser().resolve()
    slug = slugify(args.task_slug)
    title = args.title.strip() if args.title else title_from_slug(slug)
    template_root = Path(__file__).resolve().parents[1] / "assets" / "task-template"
    task_root = repo_root / "docs" / "execution" / slug
    task_file = task_root / "task.md"

    actions = []
    actions.append(f"ensure dir {task_root}")
    actions.append(f"seed {task_file}")

    if args.dry_run:
        print("\n".join(actions))
        return 0

    task_root.mkdir(parents=True, exist_ok=True)
    if not task_file.exists():
        content = (template_root / "task.md").read_text().replace("{{TITLE}}", title)
        task_file.write_text(content)

    print(task_root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
