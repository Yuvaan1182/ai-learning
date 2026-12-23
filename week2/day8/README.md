cmd: uv init --no-workspace --vcs none --python 3.11
The --no-workspace and --vcs none flags help keep each project independent without creating another Git repository.

cmd: uv sync
This creates .venv and installs the dependencies declared in pyproject.toml
