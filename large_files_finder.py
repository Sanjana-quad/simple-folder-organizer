import os
import argparse
from typing import List, Tuple


def get_file_sizes(root_dir: str) -> List[Tuple[str, int]]:
    files_with_sizes = []

    for root, _, files in os.walk(root_dir):
        for name in files:
            try:
                path = os.path.join(root, name)
                size = os.path.getsize(path)
                files_with_sizes.append((path, size))
            except (PermissionError, FileNotFoundError):
                continue

    return files_with_sizes


def format_size(size_bytes: int) -> str:
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return "PB"


def main():
    parser = argparse.ArgumentParser(description="Find largest files in a directory")
    parser.add_argument("directory", help="Directory to scan")
    parser.add_argument("--top", type=int, default=10, help="Number of files to show")
    parser.add_argument("--output", help="Optional output file")

    args = parser.parse_args()

    if not os.path.isdir(args.directory):
        print("Error: Invalid directory path.")
        return

    files = get_file_sizes(args.directory)
    files.sort(key=lambda x: x[1], reverse=True)

    result_lines = []
    for path, size in files[:args.top]:
        line = f"{format_size(size):>10} | {path}"
        result_lines.append(line)
        print(line)

    if args.output:
        with open(args.output, "w") as f:
            f.write("\n".join(result_lines))
        print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
