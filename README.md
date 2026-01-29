
\# Large Files Finder

\## Problem

Over time, systems accumulate large files across directories, making cleanup difficult.

This tool helps identify the largest files quickly and safely.

\## How to Run

\`\`\`bash

python large\_files\_finder.py /path/to/directory --top 10 --output report.txt

Arguments

directory: Directory to scan

\--top: Number of largest files to display (default: 10)

\--output: Optional file to save results

Design Decisions

Python chosen for portability and clarity

Standard libraries only

Read-only file inspection

Modular functions for maintainability