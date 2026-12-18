"""Sesotho voice demo: type Sesotho, press Bua, hear it in a Lesotho voice.

Presentation only. The voice model, the text pipeline and the audio encoding are unchanged;
ui_sesotho.py holds the styling.
"""
import io
import time

import numpy as np
import soundfile as sf
import streamlit as st
import torch
from transformers import AutoTokenizer, VitsModel

import ui_sesotho as ui

MODEL = "UBC-NLP/Simba-TTS-sot"  # Southern Sotho, CC-BY-4.0

st.set_page_config(page_title="Sesotho · NahaLabs", page_icon="", layout="wide",
                   initial_sidebar_state="collapsed")

EXAMPLES = [
    ("Lumela!", "Lumela! U phela joang?"),
    ("Kea leboha", "Kea leboha haholo."),
    ("Lithaba", "Naha ea Lesotho e na le batho ba mosa le lithaba tse ntle."),
    ("Sesebelisoa", "Re thehile sesebelisoa sena se buang Sesotho ka lentsoe la motho."),
]


@st.cache_resource(show_spinner=False)
def load_model():
    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(MODEL)
    model = VitsModel.from_pretrained(MODEL)
    model.eval()
    return tok, model, time.time() - t0


def synth(text):
    tok, model, _ = load_model()
    t0 = time.time()
    inputs = tok(text, return_tensors="pt")
    with torch.no_grad():
        audio = model(**inputs).waveform[0].numpy()
    sr = model.config.sampling_rate
    buf = io.BytesIO()
    sf.write(buf, np.clip(audio, -1, 1), sr, format="WAV", subtype="PCM_16")
    return buf.getvalue(), time.time() - t0


dark = bool(st.session_state.get("dark", False))
ui.render_head(dark)

# Load the voice now, not on the first press, so a visitor never waits for it.
_, _, load_s = load_model()

if "text" not in st.session_state:
    st.session_state.text = EXAMPLES[0][1]
if "pending" in st.session_state:
    st.session_state.text = st.session_state.pop("pending")

left, right = st.columns([1, 1], gap="large")
with left:
    ui.render_intro()

with right:
    st.text_area("Sesotho", key="text", height=112)

    with st.container(key="chips", horizontal=True):
        for i, (label, phrase) in enumerate(EXAMPLES[:3]):
            if st.button(label, key=f"chip{i}"):
                st.session_state.pending = phrase
                st.session_state.audio, st.session_state.gen_s = synth(phrase)
                st.rerun()

    if st.button("Bua", key="speak"):
        text = st.session_state.get("text", "").strip()
        if not text:
            st.session_state["note"] = "Ngola mongolo pele. / Write some text first."
        else:
            st.session_state.pop("note", None)
            with st.spinner("E bua..."):
                st.session_state.audio, st.session_state.gen_s = synth(text)

    if st.session_state.get("note"):
        st.markdown('<p class="nl-note">' + st.session_state["note"] + "</p>", unsafe_allow_html=True)

    if st.session_state.get("audio"):
        with st.container(key="player"):
            st.audio(st.session_state.audio, format="audio/wav", autoplay=True)
            st.markdown(
                '<div class="nl-pfoot"><span class="v">Bua <b>'
                + f"{st.session_state.get('gen_s', 0):.1f}s</b></span>"
                '<span class="d">' + "Ready" + "</span></div>",
                unsafe_allow_html=True,
            )
            st.download_button("Khoasolla / Download", st.session_state.audio, "sesotho.wav",
                               "audio/wav", key="dl")

ui.render_footer()
