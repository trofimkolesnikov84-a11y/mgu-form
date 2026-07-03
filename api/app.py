import json
import os
import sys
import tempfile
from flask import Flask, request, send_file, jsonify
sys.path.insert(0, os.path.dirname(__file__))
from fill_form import fill_mgu_form  # теперь найдёт
app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # поднимаемся на уровень выше
INPUT_PDF = os.path.join(BASE_DIR, "заявление.pdf")

@app.route("/")
def index():
    return open(os.path.join(BASE_DIR, "form.html"), encoding="utf-8").read()



@app.route("/generate", methods=["POST"])
def generate():
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data"}), 400
    
    out = tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)
    out.close()
    
    try:
        fill_mgu_form(data, INPUT_PDF, out.name)
        return send_file(
            out.name,
            as_attachment=True,
            download_name="заявление_заполненное.pdf",
            mimetype="application/pdf"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("=" * 50)
    print("  Форма заявления МГУ")
    print("  Откройте: http://localhost:7860")
    print("=" * 50)
    app.run(host="0.0.0.0", port=7860, debug=False)
