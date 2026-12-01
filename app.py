from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Tideland", page_icon="🏝️", layout="wide")
st.markdown(
    """<style>
    .stApp,header[data-testid="stHeader"] { background:#182826; }
    .block-container { max-width:1440px; padding:3.6rem 0.7rem 0; }
    </style>""",
    unsafe_allow_html=True,
)
game = Path(__file__).with_name("game.html").read_text(encoding="utf-8")
st.iframe(game, height="content", tab_index=0)
