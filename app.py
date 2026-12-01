from pathlib import Path

import streamlit as st

st.set_page_config(page_title="GTA 0.6 — Vice Coast", page_icon="🌴", layout="wide")
st.markdown(
    """
    <style>
    .stApp { background: #191525; }
    .block-container { max-width: 1120px; padding: 3.75rem 1rem 0; }
    header[data-testid="stHeader"] { background: #191525; }
    </style>
    """,
    unsafe_allow_html=True,
)

game = Path(__file__).with_name("game.html").read_text(encoding="utf-8")
if hasattr(st, "iframe"):
    st.iframe(game, height="content", tab_index=0)
else:
    from streamlit.components.v1 import html
    html(game, height=830, scrolling=False, tab_index=0)
