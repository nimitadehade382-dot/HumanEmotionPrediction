"""
Streamlit web app for emotion detection.
Run: streamlit run app_streamlit.py
"""
import streamlit as st
import numpy as np
from PIL import Image
from emotion_service import analyze_image
from config import CONFIDENCE_THRESHOLD, EMOJI

st.set_page_config(page_title="Emotion Detector", page_icon="😊", layout="centered")
st.title("😊 Human Emotion Detector")
st.caption("Detects: Happy · Normal · Sad · Angry · Surprised · Fearful · Disgusted")

mode = st.radio("Input mode:", ["📁 Upload image", "📷 Webcam"])
img_bgr = None

if mode == "📁 Upload image":
    uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])
    if uploaded:
        pil_img = Image.open(uploaded).convert("RGB")
        img_bgr = np.array(pil_img)[:, :, ::-1]
        st.image(pil_img, caption="Uploaded image", use_column_width=True)
else:
    cam = st.camera_input("Take a photo")
    if cam:
        pil_img = Image.open(cam).convert("RGB")
        img_bgr = np.array(pil_img)[:, :, ::-1]
        st.image(pil_img, caption="Captured", use_column_width=True)

if img_bgr is not None:
    with st.spinner("Analyzing face(s)..."):
        try:
            results = analyze_image(img_bgr)
        except Exception as e:
            st.error(f"Analysis failed: {e}")
            results = []

    if not results:
        st.warning("No face detected. Try a clearer, front-facing image.")
    else:
        st.success(f"Detected {len(results)} face(s)")

        for i, r in enumerate(results, 1):
            st.markdown(f"### Face {i}: {r['emoji']} **{r['emotion']}**")

            if r["emotion"] == "Uncertain":
                st.info(
                    f"Confidence too low ({r['confidence']}% < {CONFIDENCE_THRESHOLD}%). "
                    "Try a clearer expression."
                )
            else:
                st.progress(
                    min(r["confidence"] / 100, 1.0),
                    text=f"Confidence: {r['confidence']}%"
                )

            st.write("**All 7 emotion scores:**")
            scores = sorted(r["scores"].items(), key=lambda x: x[1], reverse=True)
            for label, score in scores:
                st.write(f"- {label}: {score:.2f}%")app_streamlit.py