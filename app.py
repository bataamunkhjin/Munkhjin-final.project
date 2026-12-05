from pathlib import Path

import streamlit as st

GAME_URL = "https://bataamunkhjin.github.io/Munkhjin-final.project/"
GAME_FILE = Path(__file__).with_name("index.html")

st.set_page_config(page_title="DragonCraft", page_icon="🏝️")

st.title("DragonCraft")
st.write("Survive the island, restore the lighthouse, and signal a rescue ship.")
st.link_button("Play DragonCraft", GAME_URL, type="primary")
st.caption("Opens the game in a new tab with standard mouse controls.")

with st.expander("Move a saved world"):
    st.write(
        "If you played here before, open the old world menu below. "
        "Choose your save and click **Export World**. On the new game page, "
        "click **Import World** and select the downloaded JSON file."
    )
    show_world_menu = st.checkbox("Show the old world menu")

if show_world_menu:
    if not GAME_FILE.is_file():
        st.error("Place index.html next to app.py to open the old world menu.")
        st.stop()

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
    mount_game(data={"game": GAME_FILE.read_text(encoding="utf-8")}, key="dragoncraft")
