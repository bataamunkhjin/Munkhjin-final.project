from base64 import b64encode
from pathlib import Path

import streamlit as st

GAME_URL = "https://bataamunkhjin.github.io/Munkhjin-final.project/"
GAME_FILE = Path(__file__).with_name("index.html")
COVER_FILE = Path(__file__).with_name("lighthouse.webp")

st.set_page_config(page_title="DragonCraft", page_icon="🏝️", layout="wide")

st.html("""
<style>
[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse at 80% -10%, #25423c 0%, #112521 52%, #0d1917 100%);
    color: #f6f0dd;
}
[data-testid="stHeader"] { background: #112521; color: #f6f0dd; }
[data-testid="stHeader"] button { color: #f6f0dd; }
.block-container {
    max-width: 1180px;
    padding: clamp(4.4rem, 8vw, 7.2rem) clamp(1rem, 4vw, 3rem) 3rem;
}
.dc-hero {
    display: grid;
    grid-template-columns: minmax(0, 0.86fr) minmax(0, 1.14fr);
    border: 1px solid #577267;
    border-radius: 18px;
    overflow: hidden;
    background: #152e28;
    box-shadow: 0 22px 60px #07120e80;
}
.dc-copy {
    align-self: center;
    padding: clamp(1.75rem, 4.5vw, 4rem);
}
.dc-copy h1 {
    color: #fff5da;
    font: 700 clamp(2.5rem, 4.6vw, 4.6rem)/1 Georgia, serif;
    letter-spacing: -0.055em;
    padding: 0;
    margin: 0 0 1.2rem;
}
.dc-copy p {
    color: #d5e0d6;
    font-size: 1.07rem;
    line-height: 1.55;
    max-width: 34ch;
    margin: 0 0 1.6rem;
}
.dc-art {
    position: relative;
    margin: 0;
    min-height: 350px;
    background: #325d55;
}
.dc-art img {
    position: absolute;
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: 57% center;
}
.dc-art::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(90deg, #152e2838, transparent 30%);
    pointer-events: none;
}
.dc-copy a.dc-play {
    display: inline-flex;
    align-items: center;
    gap: 0.75rem;
    min-height: 48px;
    padding: 0.65rem 1.15rem;
    border: 1px solid #f4e3a5;
    border-radius: 8px;
    background: #f0da8b;
    color: #202b23;
    font-weight: 750;
    text-decoration: none;
    box-shadow: 0 3px 0 #9e884d;
}
.dc-copy a.dc-play:hover { background: #ffecaa; color: #202b23; }
.dc-copy a.dc-play:focus-visible { outline: 2px solid #fff5da; outline-offset: 4px; }
.dc-note {
    margin: 0.35rem 0 0;
    padding: 1rem 1.15rem;
    border-left: 3px solid #c8ae64;
    border-radius: 0 8px 8px 0;
    background: #192f29;
    color: #cddbd0;
    font-size: 0.95rem;
    line-height: 1.55;
}
.dc-note strong { display: block; color: #fff5da; margin-bottom: 0.2rem; }
[data-testid="stExpander"] details {
    background: #152822;
    border-color: #4f695e;
    color: #e9eee4;
}
[data-testid="stExpander"] p { color: #e9eee4; }
@media (max-width: 680px) {
    .dc-hero { grid-template-columns: minmax(0, 1fr); }
    .dc-art { grid-row: 1; min-height: 0; aspect-ratio: 16 / 9; }
    .dc-copy { padding: 1.65rem; }
}
</style>
""")

cover = ""
if COVER_FILE.is_file():
    encoded_cover = b64encode(COVER_FILE.read_bytes()).decode("ascii")
    cover = (
        '<figure class="dc-art">'
        f'<img src="data:image/webp;base64,{encoded_cover}" '
        'alt="DragonCraft’s block-built lighthouse and realm gate on the coast">'
        '</figure>'
    )

st.html(f"""
<section class="dc-hero" aria-labelledby="dc-title">
    <div class="dc-copy">
        <h1 id="dc-title">DragonCraft</h1>
        <p>Shipwrecked and alone, survive the island and restore its lighthouse to signal a rescue ship.</p>
        <a class="dc-play" href="{GAME_URL}" target="_blank" rel="noopener noreferrer"
           aria-describedby="dc-play-note">Play DragonCraft <span aria-hidden="true">↗</span></a>
    </div>
    {cover}
</section>
<div class="dc-note" id="dc-play-note">
    <strong>Why does the game open in a new tab?</strong>
    Streamlit’s embedded view blocks mouse capture. The game opens directly on GitHub Pages so you
    can look around freely with your mouse.
</div>
""")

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
