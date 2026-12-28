#!/bin/sh
# Rebuild, check, push the sources to main and the built site to gh-pages (what GitHub Pages serves).
set -e
cd "$(dirname "$0")"
python -X utf8 build.py
python -X utf8 check.py
git add -A
git diff --cached --quiet || git commit -q -m "${1:-Update site}"
git push -q origin main
git push -q origin "$(git subtree split -q --prefix site main):refs/heads/gh-pages"
echo published
