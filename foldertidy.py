#!/usr/bin/env python3
"""FolderTidy - Organize cluttered directories by file category."""

import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".md", ".xlsx", ".csv", ".pptx"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".sh"},
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"


def organize_folder(target_dir: Path, dry_run: bool = False) -> dict[str, int]:
    if not target_dir.exists() or not target_dir.is_dir():
        raise ValueError(f"Directory not found: {target_dir}")

    summary: dict[str, int] = {}

    for item in target_dir.iterdir():
        if item.is_dir() or item.name.startswith("."):
            continue

        category = get_category(item.suffix)
        dest_folder = target_dir / category
        dest_path = dest_folder / item.name

        if dest_path.exists():
            stem, suffix = item.stem, item.suffix
            counter = 1
            while (dest_folder / f"{stem}_{counter}{suffix}").exists():
                counter += 1
            dest_path = dest_folder / f"{stem}_{counter}{suffix}"

        if not dry_run:
            dest_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_path))

        summary[category] = summary.get(category, 0) + 1

    return summary


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organize files in a directory into clean category folders."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Target directory to organize (default: current directory)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving any files",
    )
    args = parser.parse_args()

    target = Path(args.path).expanduser().resolve()
    summary = organize_folder(target, dry_run=args.dry_run)

    mode = "[DRY RUN] " if args.dry_run else ""
    if not summary:
        print(f"{mode}No files to organize in {target}")
        return

    print(f"{mode}Organized {sum(summary.values())} files in {target}:")
    for category, count in sorted(summary.items()):
        print(f"  - {category}: {count}")


if __name__ == "__main__":
    main()
