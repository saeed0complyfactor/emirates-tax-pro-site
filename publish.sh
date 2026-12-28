#!/bin/sh
# Rebuild, check, push the sources to main and the built site to gh-pages (what GitHub Pages serves).
set -e
cd "$(dirname "$0")"
python -X utf8 build.py
python -X utf8 check.py
git add -A
git diff --cached --quiet || git commit -q -m "${1:-Update site}"
git push -q origin main
# GitHub itself commits to gh-pages when the domain setting changes, so build on its latest commit.
git fetch -q origin gh-pages
git push -q origin "$(git commit-tree -p FETCH_HEAD -m "${1:-Update site}" "main:site"):refs/heads/gh-pages"
echo published
