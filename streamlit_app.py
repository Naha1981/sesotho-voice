import io

import numpy as np
import soundfile as sf
import streamlit as st

from africa_tts import AfricaTTS
import africa_g2p

st.set_page_config(page_title="Sesotho Voice", page_icon="🗣️", layout="centered")

ENGINE_LANG = "nso"  # closest trained voice in africa-tts

EXAMPLES = [
    "Lumela! U phela joang?",
    "Kea leboha haholo.",
    "Naha ea Lesotho e na le batho ba mosa le lithaba tse ntle.",
    "Re thehile sesebelisoa sena se buang Sesotho ka lentsoe la motho.",
]


@st.cache_resource(show_spinner=False)
def load_tts():
    return AfricaTTS.load(download=True)


def synth(text):
    tts = load_tts()
    try:
        ipa = africa_g2p.convert_to_ipa(text, "sot")
        audio = tts.generate(ipa, lang=ENGINE_LANG, ipa=True, codeswitch=False)
    except Exception:
        audio = tts.generate(text, lang=ENGINE_LANG, codeswitch=False)
    buf = io.BytesIO()
    sf.write(buf, np.clip(audio, -1, 1), 24000, format="WAV", subtype="PCM_16")
    return buf.getvalue()


st.title("Sesotho Voice")
st.caption(
    "Ngola Sesotho, tobetsa **Bua**, 'me u utloe lentsoe.  \n"
    "Type Sesotho below, press **Bua**, and hear it spoken."
)

if "text" not in st.session_state:
    st.session_state.text = EXAMPLES[0]

cols = st.columns(2)
for i, ex in enumerate(EXAMPLES):
    if cols[i % 2].button(ex, use_container_width=True):
        st.session_state.text = ex
        st.session_state.audio = None

text = st.text_area("Sesotho", key="text", height=140)

if st.button("Bua 🔊", type="primary", use_container_width=True):
    if not text.strip():
        st.warning("Ngola mongolo pele. / Write some text first.")
    else:
        with st.spinner("E bua... / Speaking..."):
            st.session_state.audio = synth(text.strip())

if st.session_state.get("audio"):
    st.audio(st.session_state.audio, format="audio/wav", autoplay=True)
    st.download_button("Khoasolla / Download", st.session_state.audio, "sesotho.wav", "audio/wav")

st.divider()
st.caption(
    "NahaLabs · built on africa-tts (AfriSpeech, MIT code / CC-BY-NC-4.0 model). "
    "Sesotho is read with the closest trained voice (Sepedi)."
)
