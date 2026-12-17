"""
Flask REST API for emotion detection.
Run locally: python app_flask.py
Production:  gunicorn -w 2 -b 0.0.0.0:8000 app_flask:app
"""
import os
import io
import numpy as np
from PIL import Image
from flask import Flask, request, jsonify
from flask_cors import CORS
from config import MAX_CONTENT_LENGTH
from emotion_service import analyze_image

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH
CORS(app)


@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "Emotion API is running"})


@app.route("/analyze", methods=["POST"])
def analyze():
    """
    POST image as multipart/form-data with key 'image'.
    Returns JSON with detected face(s) and emotion(s).
    """
    if "image" not in request.files:
        return jsonify({"error": "No 'image' field in request"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    try:
        pil_img = Image.open(io.BytesIO(file.read())).convert("RGB")
        img_bgr = np.array(pil_img)[:, :, ::-1]
        results = analyze_image(img_bgr)
        return jsonify({
            "success": True,
            "faces": results,
            "count": len(results),
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False)