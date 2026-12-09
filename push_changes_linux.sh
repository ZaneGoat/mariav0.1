#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
branch="$(git branch --show-current)"

if [[ -z "$branch" ]]; then
  echo "Could not determine the current Git branch."
  read -r -p "Press Enter to close..."
  exit 1
fi

git add -A

if git diff --cached --quiet; then
  echo "There are no changes to commit."
else
  git commit -m "Update project"
fi

git push -u origin "$branch"
echo
echo "Push completed for branch: $branch"
read -r -p "Press Enter to close..."
