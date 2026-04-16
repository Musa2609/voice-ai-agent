import streamlit as st
import os

from config import TEMP_DIR
from stt.whisper_stt import transcribe
from llm.intent_classifier import get_intent
from utils.router import route

st.title("🎤 Voice-Controlled AI Agent")

st.write("Pipeline: Audio → Text → Intent → Action → Output")

audio = st.file_uploader("Upload an audio file", type=["wav", "mp3"])

if audio:
    os.makedirs(TEMP_DIR, exist_ok=True)
    temp_path = os.path.join(TEMP_DIR, "input.wav")

    with open(temp_path, "wb") as f:
        f.write(audio.read())

    try:
        text = transcribe(temp_path)
        intent = get_intent(text)
        result = route(intent, text)

        st.subheader("📝 Transcription")
        st.write(text)

        st.subheader("🧠 Intent")
        st.write(intent)

        st.subheader("⚙️ Action Output")
        st.write(result)

        # logging
        with open("logs.txt", "a") as log:
            log.write(f"{text} -> {intent}\n")

    except Exception as e:
        st.error(f"Error: {e}")