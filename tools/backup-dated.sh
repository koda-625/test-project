#!/usr/bin/env bash
# backup-dated.sh - create a timestamped .tar.gz backup of a directory.
#
# Usage:
#   ./backup-dated.sh <source-dir> [destination-dir]
#
# The archive is named <dirname>-YYYYMMDD-HHMMSS.tar.gz and placed in
# destination-dir (default: current directory). Refuses to overwrite an
# existing archive, and prints the archive path plus its size when done.
set -euo pipefail

if [[ $# -lt 1 || $# -gt 2 || "$1" == "-h" || "$1" == "--help" ]]; then
  echo "Usage: $0 <source-dir> [destination-dir]" >&2
  exit 2
fi

src="${1%/}"
dest="${2:-.}"

if [[ ! -d "$src" ]]; then
  echo "error: '$src' is not a directory" >&2
  exit 1
fi
mkdir -p "$dest"

base="$(basename "$src")"
stamp="$(date +%Y%m%d-%H%M%S)"
archive="$dest/${base}-${stamp}.tar.gz"

if [[ -e "$archive" ]]; then
  echo "error: '$archive' already exists, not overwriting" >&2
  exit 1
fi

# Archive the directory itself (not just its contents) so extraction
# recreates it in one step.
tar -czf "$archive" -C "$(dirname "$src")" "$base"

size="$(du -h "$archive" | cut -f1)"
echo "backup created: $archive ($size)"
