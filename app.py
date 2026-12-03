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

game = Path(__file__).with_name("game.html").read_text(encoding="utf-8")
mount_game = st.components.v2.component(
    "dragoncraft_game",
    html='<div id="game-container"></div>',
    css="iframe { display:block; width:100%; height:780px; border:0; }",
    js="""
    export default function({parentElement, data}) {
      const container = parentElement.querySelector('#game-container');
      if (container.firstChild) return;

      const frame = document.createElement('iframe');
      frame.title = 'DragonCraft';
      frame.allowFullscreen = true;
      frame.sandbox = 'allow-scripts allow-same-origin allow-pointer-lock allow-popups allow-popups-to-escape-sandbox';
      const standalone = URL.createObjectURL(new Blob([data.game], {type: 'text/html;charset=utf-8'}));
      let observer;
      frame.addEventListener('load', () => {
        const game = frame.contentDocument.querySelector('#app');
        if (!game) return;
        const openGame = game.querySelector('#openGame');
        openGame.href = standalone;
        openGame.hidden = false;
        observer = new ResizeObserver(() => {
          if (!frame.contentDocument.fullscreenElement &&
              !game.classList.contains('expanded')) {
            frame.style.height = Math.ceil(game.getBoundingClientRect().height) + 'px';
          }
        });
        observer.observe(game);
      });
      frame.srcdoc = data.game;
      container.appendChild(frame);
      return () => { observer?.disconnect(); URL.revokeObjectURL(standalone); frame.remove(); };
    }
    """,
)
mount_game(data={"game": game}, key="dragoncraft")
