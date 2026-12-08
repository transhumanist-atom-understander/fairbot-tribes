set -eu
uv run statements.py > theorems.csv
uv run check-examples.py
uv run make-readme.py > README.md
