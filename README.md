# Sesotho Voice

Type Sesotho, press **Bua**, hear it spoken. A NahaLabs demo built on
[africa-tts](https://github.com/afrispeech/africa-tts) by AfriSpeech (Pocket TTS).

Sesotho text is converted to IPA with `africa-g2p` and spoken with the closest
trained voice in the model (Sepedi, `nso`). africa-tts has no Sesotho voice of
its own; this is the nearest available.

Run locally:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```
