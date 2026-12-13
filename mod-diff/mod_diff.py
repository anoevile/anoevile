"""Compare two unpacked mod folders without changing their contents."""
import argparse
import hashlib
import json
import os
from pathlib import Path


def snapshot(root):
    if not root.is_dir():
        raise NotADirectoryError(str(root))
    files = {}

    def visit(folder):
        with os.scandir(folder) as entries:
            for entry in entries:
                path = Path(entry.path)
                if entry.is_symlink() or path.is_junction():
                    continue
                if entry.is_dir(follow_symlinks=False):
                    visit(path)
                elif entry.is_file(follow_symlinks=False):
                    with path.open("rb") as stream:
                        files[path.relative_to(root).as_posix()] = hashlib.file_digest(
                            stream, "sha256"
                        ).hexdigest()

    visit(root)
    return files


def compare(before, after):
    old, new = snapshot(before), snapshot(after)
    return {
        "added": sorted(new.keys() - old.keys()),
        "removed": sorted(old.keys() - new.keys()),
        "modified": sorted(k for k in old.keys() & new.keys() if old[k] != new[k]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--json", action="store_true", help="Print a JSON report")
    args = parser.parse_args()
    try:
        report = compare(args.before, args.after)
    except OSError as error:
        parser.error(f"Cannot read directory or file: {error}")
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    elif not any(report.values()):
        print("No changes.")
    else:
        for category, symbol in [("added", "+"), ("removed", "-"), ("modified", "~")]:
            for name in report[category]:
                print(symbol, name)


if __name__ == "__main__":
    main()
