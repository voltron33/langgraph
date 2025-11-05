# Docs Setup - TLDR

## Setup
```bash
uv sync --group test
```

## Serve Locally
```bash
make serve-docs
```
Runs at [http://127.0.0.1:8000/langgraph/](http://127.0.0.1:8000/langgraph/)

## Execute All Notebooks
```bash
python _scripts/prepare_notebooks_for_ci.py
./_scripts/execute_notebooks.sh
```

## New Notebooks
Network requests are recorded to VCR cassettes for replay:
```bash
python _scripts/prepare_notebooks_for_ci.py
jupyter execute <path_to_notebook>
```

## Update Notebooks
```bash
rm cassettes/<notebook_name>*
# Then follow "New Notebooks" steps
```
