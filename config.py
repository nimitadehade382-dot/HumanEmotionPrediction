"""
Central configuration for the Emotion Detector project.
"""
import os

# ── Detection backend ─────────────────────────────────────────
# Options: 'opencv' (fast) | 'ssd' | 'retinaface' (accurate, slow) | 'mtcnn'
DETECTOR_BACKEND = os.getenv("DETECTOR_BACKEND", "opencv")

# Enforce face detection (True = raise error if no face; False = best effort)
ENFORCE_DETECTION = False

# Max image upload size (bytes) for Flask API
MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB

# ── Emotion display mapping (DeepFace key → your label) ───────
DISPLAY_LABEL = {
    "happy":    "Happy",
    "neutral":  "Normal",
    "sad":      "Sad",
    "angry":    "Angry",
    "surprise": "Surprised",
    "fear":     "Fearful",
    "disgust":  "Disgusted",
}

EMOJI = {
    "happy":    "😄",
    "neutral":  "😐",
    "sad":      "😢",
    "angry":    "😠",
    "surprise": "😲",
    "fear":     "😨",
    "disgust":  "🤢",
}

# Confidence below this → label as "Uncertain"
CONFIDENCE_THRESHOLD = 55  # percent

# Display order (most reliable first)
EMOTION_ORDER = ["happy", "neutral", "sad", "angry", "surprise", "fear", "disgust"]