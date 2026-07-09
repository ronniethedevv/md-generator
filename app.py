"""Small Flask app: upload a PDF (or other file) and get its Markdown via MarkItDown."""
import io
import traceback

from flask import Flask, render_template, request, jsonify
from markitdown import MarkItDown

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50 MB upload cap

# MarkItDown supports many formats; PDF is enabled via the [pdf] extra.
_md = MarkItDown(enable_plugins=False)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/convert", methods=["POST"])
def convert():
    uploaded = request.files.get("file")
    if uploaded is None or uploaded.filename == "":
        return jsonify(error="No file was uploaded."), 400

    try:
        # Read into memory and hand MarkItDown a stream so we never touch disk.
        data = uploaded.read()
        stream = io.BytesIO(data)
        result = _md.convert_stream(stream, file_extension=_ext(uploaded.filename))
        return jsonify(markdown=result.text_content, filename=uploaded.filename)
    except Exception as exc:  # noqa: BLE001 - surface any conversion failure to the UI
        traceback.print_exc()
        return jsonify(error=f"Could not convert file: {exc}"), 500


def _ext(filename: str) -> str:
    dot = filename.rfind(".")
    return filename[dot:] if dot != -1 else ""


if __name__ == "__main__":
    # use_reloader=False: the file-watcher re-execs the interpreter, which is
    # unreliable under this embedded-Python venv on Windows. We don't need it.
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
