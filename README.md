# MiniCraft

**Munkhjin Bataa · Intermediate Python final project**

MiniCraft is a single-player survival game set on a 176 × 176 block archipelago. You wake up as Shifu the morning after a shipwreck. Across the water stands a dark lighthouse. Your goal is to repair its light so a passing ship can find you.

**A note for my professor.** Professor, I based Shifu’s character design on you. I used your short dark hair, brown cardigan, white shirt, and khaki trousers as the reference for his blocky in-game appearance. Once you’re on the island, press **F5** to see him walking with his name just above his head. Press **F5** again to see him from the front.

## Try the game

Open [MiniCraft on Streamlit](https://munkhjin-finalproject-y7omycdq8fva8sbk4vyknr.streamlit.app/). The title screen and game run directly on that page.

1. Choose **Survival → New World → Get up**. Hold the left mouse button and drag to look around. Release and drag again to keep turning.
2. For a short first visit, head **south from camp** and look for the broken mast. At low tide, a sandbar leads to the wreck. If the path floods, hold **Space** to swim back.
3. Step aboard to read Shifu’s memory of the ship. Press **F** beside the brass-banded locker to collect three pieces of Tideglass and a torn chart. Press **J** to read the chart again. The wreck is optional.

## How to reach the ending

- **Prepare at camp.** Gather timber and stone, then open **E → Crafting** to make tools, a bow, a shield, and arrows. In **Inventory**, choose a hotbar slot and click the item to equip. You can also cook meat at a campfire, build shelter, and set a respawn point with a bed.
- **Enter the Ember Realm.** Bring the bow, shield, and at least 20 arrows to the bronze gate north of camp. Press **F** to enter. Land 20 arrow hits on Sauron and his dragon. When the dragon prepares to breathe fire, switch to the shield and hold right-click to block it.
- **Relight the lighthouse.** Take Sauron’s ring and the eight loose Tideglass from the victory chest. To craft the beacon lens, use three more Tideglass and four planks. The wreck locker supplies exactly those three, or you can mine them with a stone pick in the quarry west of camp. Bring the lens, ring, and eight loose Tideglass to the bench inside the lighthouse. Press **F**, then look east for the rescue ship.

## Controls

| Action | Control |
| --- | --- |
| Move and look around | WASD and left-drag. Swipe faster for larger turns or hold a drag at a side edge to keep turning. |
| Jump or swim up | Space |
| Mine, attack, or fire the equipped bow | Click once to break an eligible block, attack, or shoot. Hold still to mine continuously. |
| Place a block, use an item, or raise the equipped shield | Right-click |
| Interact with a locker, gate, or repair bench | F |
| Open inventory and crafting | E |
| Select a hotbar slot | 1–9 or mouse wheel |
| Observe wildlife or open the journal | G or J |
| Change perspective on the island | F5 |
| Pause | Esc |

## How the project runs

Streamlit runs `app.py`, which mounts the bundled game from `index.html` directly on the page. JavaScript handles the game logic and Three.js renders the world.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

On Streamlit Community Cloud, use **app.py** as the main file. Saves belong to the browser and site where you played. To bring a world over from the previous GitHub Pages version, export it there and choose **Import World** on the Streamlit title screen.

Three.js is distributed under the MIT license. The license is included in `index.html`.
