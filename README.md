# PDF → Markdown

A small web app that converts uploaded files to Markdown using Microsoft's
[markitdown](https://github.com/microsoft/markitdown), then lets you copy the result.

Supports PDF, Word (`.docx`), PowerPoint (`.pptx`), Excel (`.xlsx`), HTML, plain
text, CSV, JSON, XML, EPUB and more.

## Run

Double-click `run.bat`, or from a terminal:

```
.venv\Scripts\python.exe app.py
```

Then open http://127.0.0.1:5000 in your browser.

## How it works

- `app.py` — Flask server. The `/convert` endpoint reads the uploaded file into
  memory and runs `MarkItDown().convert_stream(...)` (nothing is written to disk).
- `templates/index.html` — drag-and-drop UI with a copy-to-clipboard button.

## Setup from scratch

If the `.venv` folder is missing, recreate it:

```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```
