"""
Core emotion detection service — shared by all interfaces.
Uses DeepFace's pre-trained FER2013 emotion model.
"""
from deepface import DeepFace
from config import (
    DETECTOR_BACKEND,
    ENFORCE_DETECTION,
    DISPLAY_LABEL,
    EMOJI,
    CONFIDENCE_THRESHOLD,
)


def analyze_image(img_input):
    """
    img_input: file path (str) OR numpy array (BGR from OpenCV)
    Returns: list of dicts — one per detected face:
        {
            "raw_emotion": "happy",
            "emotion": "Happy",          # display label
            "emoji": "😄",
            "confidence": 87.42,
            "scores": {"Happy": 87.42, "Normal": 6.31, ...},
            "box": {"x":.., "y":.., "w":.., "h":..}
        }
    """
    results = DeepFace.analyze(
        img_path=img_input,
        actions=["emotion"],
        enforce_detection=ENFORCE_DETECTION,
        detector_backend=DETECTOR_BACKEND,
    )

    if isinstance(results, dict):
        results = [results]

    output = []
    for face in results:
        raw = face["dominant_emotion"]
        scores = face["emotion"]
        region = face.get("region", {})
        conf = scores[raw]

        if conf < CONFIDENCE_THRESHOLD:
            label = "Uncertain"
            emoji = "🤔"
        else:
            label = DISPLAY_LABEL.get(raw, raw.title())
            emoji = EMOJI.get(raw, "")

        output.append({
            "raw_emotion": raw,
            "emotion": label,
            "emoji": emoji,
            "confidence": round(conf, 2),
            "scores": {
                DISPLAY_LABEL.get(k, k): round(v, 2)
                for k, v in scores.items()
            },
            "box": {
                "x": region.get("x", 0),
                "y": region.get("y", 0),
                "w": region.get("w", 0),
                "h": region.get("h", 0),
            },
        })

    return output


def top_emotion(analysis):
    """Return the single dominant result from an analysis list."""
    if not analysis:
        return None
    return max(analysis, key=lambda x: x["confidence"])