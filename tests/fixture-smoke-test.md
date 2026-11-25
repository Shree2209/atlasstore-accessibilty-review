# Fixture Smoke Test

1. Extract the source-only archive.
2. Check that the extracted folder contains no `.git` directory.
3. Run `python3 scripts/check_project.py` (or `py -3 scripts/check_project.py` on Windows).
4. For Module 1, initialize a disposable copy with `git init -b main` and verify `git status` reports no commits and untracked files.
