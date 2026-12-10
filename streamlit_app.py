import io
import time

import numpy as np
import soundfile as sf
import streamlit as st
import torch
from transformers import AutoTokenizer, VitsModel

MODEL = "UBC-NLP/Simba-TTS-sot"  # Southern Sotho, CC-BY-4.0

st.set_page_config(page_title="Sesotho Voice", page_icon="🗣️", layout="centered")

EXAMPLES = [
    "Lumela! U phela joang?",
    "Kea leboha haholo.",
    "Naha ea Lesotho e na le batho ba mosa le lithaba tse ntle.",
    "Re thehile sesebelisoa sena se buang Sesotho ka lentsoe la motho.",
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


st.title("Sesotho Voice")
st.markdown("**Voice: `UBC-NLP/Simba-TTS-sot`** — Southern Sotho (`sot`), Simba series, CC-BY-4.0")
st.caption(
    "Sena ke Sesotho sa Lesotho, eseng Sepedi. · This is Sesotho (Lesotho), not Sepedi."
)
st.caption(
    "Tobetsa polelo e le nngwe feela ho e utlwa, kapa ngola Sesotho ka bowena.  \n"
    "Tap a phrase to hear it, or type your own Sesotho below."
)

# Load the voice now, not on the first press, so a visitor never waits for it.
with st.spinner("Lentsoe le ntse le lula... / Loading the voice..."):
    _, _, load_s = load_model()

if "text" not in st.session_state:
    st.session_state.text = EXAMPLES[0]

cols = st.columns(2)
for i, ex in enumerate(EXAMPLES):
    if cols[i % 2].button(ex, use_container_width=True):
        st.session_state.text = ex
        st.session_state.audio, st.session_state.gen_s = synth(ex)

text = st.text_area("Sesotho", key="text", height=140)

if st.button("Bua 🔊", type="primary", use_container_width=True):
    if not text.strip():
        st.warning("Ngola mongolo pele. / Write some text first.")
    else:
        with st.spinner("E bua... / Speaking..."):
            st.session_state.audio, st.session_state.gen_s = synth(text.strip())

if st.session_state.get("audio"):
    st.audio(st.session_state.audio, format="audio/wav", autoplay=True)
    st.caption(f"Bua: {st.session_state.gen_s:.1f}s")
    st.download_button("Khoasolla / Download", st.session_state.audio, "sesotho.wav", "audio/wav")

st.divider()
st.caption(
    f"NahaLabs · voice: UBC-NLP Simba-TTS-sot (Voice of a Continent, EMNLP 2025), CC-BY-4.0 · "
    f"voice ready in {load_s:.0f}s"
)
