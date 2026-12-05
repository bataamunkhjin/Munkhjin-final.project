from pathlib import Path

import streamlit as st

st.set_page_config(page_title="DragonCraft", page_icon="🏝️", layout="wide")
st.markdown(
    """<style>
    .stApp,header[data-testid="stHeader"] { background:#182826; }
    .block-container { max-width:1440px; padding:3.6rem 0.7rem 0; }
    </style>""",
    unsafe_allow_html=True,
)

game = Path(__file__).with_name("index.html").read_text(encoding="utf-8")

mount_game = st.components.v2.component(
    "dragoncraft_game",
    html='<div id="game-container"></div>',
    js="""
    export default function({parentElement, data}) {
      const host = parentElement.querySelector('#game-container');
      if (host.dragoncraftCleanup) return host.dragoncraftCleanup;

      // The game source is the bundled file shipped with this app.
      // A shadow root isolates the game styles without adding a browsing context.
      const page = new DOMParser().parseFromString(data.game, 'text/html');
      const root = host.shadowRoot || host.attachShadow({mode: 'open'});
      const style = page.querySelector('style');
      const game = page.querySelector('#app');
      const source = page.querySelector('script');
      const script = document.createElement('script');
      const lifecycle = new AbortController();
      script.dragoncraftLifecycle = lifecycle;
      script.dragoncraftRoot = root;
      script.textContent = source.textContent;

      host.dragoncraftCleanup = () => {
        lifecycle.abort();
        root.replaceChildren();
        delete host.dragoncraftCleanup;
      };

      root.append(style, game);
      document.head.appendChild(script);
      script.remove();
      return host.dragoncraftCleanup;
    }
    """,
)
mount_game(data={"game": game}, key="dragoncraft")
