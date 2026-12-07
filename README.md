# FolderTidy

A lightweight, zero-dependency Python CLI tool to automatically organize cluttered folders (such as `Downloads` or `Desktop`) into clean category subfolders (`Images`, `Documents`, `Videos`, `Audio`, `Archives`, `Code`, `Other`).

## Features

- Zero external dependencies (uses Python 3 standard library only)
- Safe filename collision handling (automatically renames duplicates instead of overwriting)
- `--dry-run` mode to preview changes before moving files

## Usage

Preview changes in your Downloads folder:
```bash
python3 foldertidy.py ~/Downloads --dry-run
