"""Presentation layer for the Sesotho voice page. No model code lives here."""
from __future__ import annotations

import streamlit as st

FONTS = (
    "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600"
    "&family=Inter+Tight:wght@500;600;700&display=swap');"
)

LIGHT = dict(paper="#F6F2E9", card="#FFFFFF", ink="#0F1F19", muted="#66756D",
             line="#E3DCCD", green="#1B4A3A", gold="#C8AE82",
             glow="rgba(200,174,130,.16)",
             shadow="0 1px 2px rgba(16,32,26,.04), 0 14px 34px -14px rgba(16,32,26,.20)",
             hover="#173F32")
DARK = dict(paper="#0B1913", card="#132A22", ink="#F1EDE2", muted="#8FA096",
            line="#23392F", green="#1F5C45", gold="#C8AE82",
            glow="rgba(200,174,130,.10)",
            shadow="0 1px 2px rgba(0,0,0,.35), 0 20px 44px -18px rgba(0,0,0,.8)",
            hover="#17402F")

CSS_TEMPLATE = """
:root{
  --paper:__PAPER__;--card:__CARD__;--ink:__INK__;--muted:__MUTED__;
  --line:__LINE__;--green:__GREEN__;--gold:__GOLD__;--shadow:__SHADOW__;
}
html,body,.stApp,[class*="st-"]{font-family:'Inter',system-ui,-apple-system,sans-serif;}
.stApp{background:radial-gradient(110% 60% at 12% 0%, __GLOW__, transparent 62%), var(--paper);}
h1,h2,h3,h4{font-family:'Inter Tight',sans-serif!important;}

header[data-testid="stHeader"],div[data-testid="stToolbar"],div[data-testid="stDecoration"],
div[data-testid="stStatusWidget"],div[data-testid="stAppDeployButton"],#MainMenu,footer
{display:none!important;height:0!important;}
/* Streamlit Cloud viewer badge and owner avatar, bottom-right */
a[class*="viewerBadge"],div[class*="profileContainer"],div[class*="profilePreview"],
[data-testid="stProfileButton"]{display:none!important;}

[data-testid="stAppViewContainer"]>.main{padding:0!important;}
[data-testid="stMainBlockContainer"]{position:relative;padding:14px 20px 18px!important;max-width:560px!important;
  margin:0 auto;display:flex;flex-direction:column;min-height:100vh;}
[data-testid="stVerticalBlock"]{gap:0!important;}

.nl-top{display:flex;align-items:center;justify-content:space-between;margin:2px 0 22px;}
.nl-brand{display:flex;align-items:center;gap:9px;font-weight:600;font-size:13.5px;color:var(--ink);}
.nl-mono{width:22px;height:22px;border-radius:7px;background:var(--green);color:#fff;display:grid;
  place-items:center;font-family:'Inter Tight';font-weight:700;font-size:12px;
  box-shadow:inset 0 0 0 1px rgba(200,174,130,.5);}

.st-key-theme{position:absolute;top:14px;right:20px;width:36px!important;}
.st-key-theme button{width:36px!important;min-width:36px!important;height:36px!important;border-radius:50%!important;
  background:transparent!important;border:1px solid var(--line)!important;color:var(--muted)!important;
  padding:0!important;box-shadow:none!important;font-size:14px!important;line-height:1!important;}
.st-key-theme button:hover{background:var(--card)!important;color:var(--ink)!important;border-color:var(--line)!important;}
.st-key-theme button:focus:not(:active){border-color:var(--line)!important;color:var(--muted)!important;}

.nl-intro h1,.nl-intro p{margin:0!important;}
.nl-eyebrow{font-size:11px!important;letter-spacing:.15em;text-transform:uppercase;color:var(--muted);
  font-weight:500;margin:0 0 12px;display:flex;align-items:center;gap:8px;}
.nl-eyebrow:before{content:"";width:18px;height:1px;background:var(--gold);display:block;}
.nl-h1{font-family:'Inter Tight'!important;font-weight:700!important;font-size:35px!important;line-height:1.02!important;
  letter-spacing:-.032em;margin:0 0 14px;color:var(--ink);}
.nl-h1 em{font-style:normal;color:var(--green);}
.nl-lede{font-size:15.5px!important;line-height:1.45!important;color:var(--ink);margin:0;max-width:33ch;}
.nl-lede b{font-weight:600;}
.nl-lede-en{font-size:12.5px!important;color:var(--muted);margin:5px 0 0;}

[data-testid="stElementContainer"]:has([data-testid="stTextArea"]){margin-top:20px;}
[data-testid="stWidgetLabel"] p{font-size:10.5px!important;letter-spacing:.14em!important;
  text-transform:uppercase!important;color:var(--muted)!important;font-weight:500!important;}
[data-testid="stTextArea"] textarea{background:var(--card)!important;border:1px solid var(--line)!important;
  border-radius:22px!important;padding:14px 16px!important;font-family:'Inter',sans-serif!important;
  font-size:18.5px!important;line-height:1.42!important;color:var(--ink)!important;
  min-height:112px!important;resize:none!important;box-shadow:var(--shadow)!important;}
[data-testid="stTextArea"] textarea:focus{border-color:var(--gold)!important;
  box-shadow:0 0 0 3px rgba(200,174,130,.22)!important;}
[data-testid="stTextArea"] [data-baseweb="textarea"],[data-testid="stTextArea"] [data-baseweb="base-input"],
[data-testid="stTextArea"]>div{background:transparent!important;border:0!important;
  box-shadow:none!important;border-radius:22px!important;}

.st-key-chips{margin-top:11px;gap:8px!important;}

.st-key-chip0 button,.st-key-chip1 button,.st-key-chip2 button{width:auto!important;min-width:0!important;
  height:34px!important;border-radius:999px!important;background:transparent!important;
  border:1px solid var(--line)!important;color:var(--muted)!important;font-size:12px!important;
  font-weight:400!important;padding:0 6px!important;box-shadow:none!important;
  white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;}
.st-key-chip0 button p,.st-key-chip1 button p,.st-key-chip2 button p{font-size:12px!important;}
.st-key-chip0 button:hover,.st-key-chip1 button:hover,.st-key-chip2 button:hover{
  background:var(--card)!important;color:var(--ink)!important;border-color:var(--gold)!important;}

.st-key-speak{margin-top:13px;width:100%!important;}
.st-key-speak button{width:100%!important;min-width:100%!important;height:58px!important;
  border-radius:18px!important;background:var(--green)!important;border:0!important;color:#fff!important;
  font-family:'Inter',sans-serif!important;font-size:16.5px!important;font-weight:600!important;
  box-shadow:0 12px 26px -14px rgba(27,74,58,.9)!important;}
.st-key-speak button p{font-size:16.5px!important;font-weight:600!important;color:#fff!important;}
.st-key-speak button:hover{background:__HOVER__!important;color:#fff!important;border:0!important;}
.st-key-speak button:focus:not(:active){border:0!important;color:#fff!important;}

.st-key-player{margin-top:12px;background:var(--card);
  border:1px solid var(--line);border-radius:22px;padding:12px 14px 10px;box-shadow:var(--shadow);}
[data-testid="stElementContainer"]:has(.st-key-player) audio{width:100%;height:42px;}
.nl-pfoot{display:flex;align-items:center;justify-content:space-between;margin-top:8px;
  padding-top:9px;border-top:1px solid var(--line);}
.nl-pfoot .v{font-size:11.5px;color:var(--muted);}
.nl-pfoot .v b{font-weight:500;color:var(--ink);}
.nl-pfoot .d{font-size:12.5px;color:var(--green);font-weight:500;}

[data-testid="stElementContainer"]:has(.nl-foot){margin-top:auto;}
.nl-foot{display:flex;align-items:center;justify-content:space-between;font-size:11px;
  color:var(--muted);padding-top:22px;}
.nl-foot b{font-weight:500;color:var(--ink);}
.nl-note{font-size:11.5px;color:var(--muted);margin:10px 0 0;text-align:center;}

@media(max-width:899px){
  [data-testid="stHorizontalBlock"]:has(.nl-intro){gap:0!important;}
}
@media(min-width:900px){
  [data-testid="stMainBlockContainer"]{max-width:1200px!important;padding:26px 48px 22px!important;}
  .nl-top{margin-bottom:0;}
  [data-testid="stHorizontalBlock"]:has(.nl-intro){align-items:center!important;gap:86px!important;margin-top:20px;min-height:72vh;}
  [data-testid="stHorizontalBlock"]:has(.nl-intro) [data-testid="stColumn"]:nth-child(2){flex:0 0 540px!important;width:540px!important;}
  [data-testid="stHorizontalBlock"]:has(.nl-intro) [data-testid="stColumn"]:first-child{flex:1 1 0!important;min-width:0!important;width:auto!important;}
  .nl-h1{font-size:70px!important;line-height:.96!important;margin-bottom:24px!important;}
  .nl-eyebrow{font-size:11.5px!important;margin-bottom:18px;}
  .nl-lede{font-size:19px!important;max-width:31ch;line-height:1.4!important;}
  .nl-lede-en{font-size:13.5px!important;margin-top:8px;}
  [data-testid="stElementContainer"]:has([data-testid="stTextArea"]){margin-top:0;}
  [data-testid="stTextArea"] textarea{font-size:20px!important;min-height:150px!important;
    padding:18px 20px!important;}
  .st-key-speak button{height:62px!important;}
  .nl-foot{padding-top:0;}
}
"""


def _css(dark: bool) -> str:
    body = CSS_TEMPLATE
    for k, v in (DARK if dark else LIGHT).items():
        body = body.replace("__" + k.upper() + "__", v)
    return "<style>" + FONTS + body + "</style>"


def render_head(dark: bool) -> None:
    st.markdown(_css(dark), unsafe_allow_html=True)
    st.markdown(
        '<div class="nl-top"><div class="nl-brand"><span class="nl-mono">N</span>NahaLabs</div></div>',
        unsafe_allow_html=True,
    )
    if st.button("\u2600" if dark else "\u263e", key="theme"):
        st.session_state.dark = not st.session_state.get("dark", False)
        st.rerun()


def render_intro() -> None:
    st.markdown(
        '<div class="nl-intro" style="margin:0;padding:0">'
        '<p style="margin:0 0 14px;font-size:11px;letter-spacing:.15em;text-transform:uppercase;'
        'color:var(--muted);font-weight:500;display:flex;align-items:center;gap:8px">'
        '<span style="display:block;width:18px;height:1px;background:var(--gold)"></span>'
        'Sesotho sa Lesotho</p>'
        '<h1 style="margin:0 0 20px;font-family:\'Inter Tight\',sans-serif;font-weight:700;'
        'font-size:clamp(35px,5vw,70px);line-height:.98;letter-spacing:-.032em;color:var(--ink)">'
        'E bua <span style="color:var(--green)">Sesotho.</span></h1>'
        '<p style="margin:0;font-size:clamp(15.5px,1.3vw,19px);line-height:1.45;color:var(--ink);max-width:31ch">'
        'Ngola Sesotho, tobetsa <b>Bua</b>, u utlwe lentsoe.</p>'
        '<p style="margin:6px 0 0;font-size:clamp(12.5px,1vw,13.5px);color:var(--muted)">'
        'Type Sesotho. Press Bua. Hear it.</p>'
        "</div>",
        unsafe_allow_html=True,
    )


def render_footer(note: str = "") -> None:
    extra = '<p class="nl-note">' + note + "</p>" if note else ""
    st.markdown(
        extra + '<div class="nl-foot"><span><b>Sesotho sa Lesotho</b> · not Sepedi</span>'
        "<span>nahalabs.co.za</span></div>",
        unsafe_allow_html=True,
    )
