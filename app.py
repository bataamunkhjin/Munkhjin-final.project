from pathlib import Path
import streamlit as st

st.set_page_config(page_title='GTA 0.6', page_icon='🌴', layout='wide', initial_sidebar_state='collapsed')
st.markdown('''<style>.block-container{max-width:1200px;padding-top:1rem;padding-bottom:1rem;} header[data-testid="stHeader"]{background:transparent;}</style>''', unsafe_allow_html=True)
st.title('GTA 0.6')
st.caption('Vice Coast • Single-player arcade sandbox • Click inside the game to activate controls.')
game = (Path(__file__).parent / 'game.html').read_text(encoding='utf-8')
if hasattr(st, 'iframe'):
    st.iframe(game, height=730, tab_index=0)
else:
    from streamlit.components.v1 import html
    html(game, height=730, scrolling=False, tab_index=0)
