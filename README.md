# DragonCraft

**Munkhjin Bataa · Intermediate Python final project**

DragonCraft is a single-player survival game set on a 176 × 176 block archipelago. You wake up as Shifu the morning after a shipwreck. Across the water stands a dark lighthouse. Your goal is to repair its light so a passing ship can find you.

**A note for my professor.** Professor, I based Shifu’s character design on you. I used your short dark hair, brown cardigan, white shirt, and khaki trousers as the reference for his blocky in-game appearance. Once you’re on the island, press **F5** to see him walking with his name just above his head. Press **F5** again to see him from the front.

## Try the game

Open the Streamlit launcher and click **Play DragonCraft**. It opens the game on GitHub Pages because the embedded Streamlit view blocks the mouse capture used to turn the camera. [Streamlit launcher](https://munkhjin-finalproject-y7omycdq8fva8sbk4vyknr.streamlit.app/) · [Play directly on GitHub Pages](https://bataamunkhjin.github.io/Munkhjin-final.project/)

1. Choose **Survival → New World → Get up**. Click inside the game if prompted to capture the mouse.
2. For a short first visit, head **south from camp** and look for the broken mast. At low tide, a sandbar leads to the wreck. If the path floods, hold **Space** to swim back.
3. Step aboard to read Shifu’s memory of the ship. Press **F** beside the brass-banded locker to collect three pieces of Tideglass and a torn chart. Press **J** to read the chart again. The wreck is optional.

## How to reach the ending

- **Prepare at camp.** Gather timber and stone, then open **E → Crafting** to make tools, a bow, a shield, and arrows. In **Inventory**, choose a hotbar slot and click the item to equip. You can also cook meat at a campfire, build shelter, and set a respawn point with a bed.
- **Enter the Ember Realm.** Bring the bow, shield, and at least 20 arrows to the bronze gate north of camp. Press **F** to enter. Land 20 arrow hits on Sauron and his dragon. When the dragon prepares to breathe fire, switch to the shield and hold right-click to block it.
- **Relight the lighthouse.** Take Sauron’s ring and the eight loose Tideglass from the victory chest. To craft the beacon lens, use three more Tideglass and four planks. The wreck locker supplies exactly those three, or you can mine them with a stone pick in the quarry west of camp. Bring the lens, ring, and eight loose Tideglass to the bench inside the lighthouse. Press **F**, then look east for the rescue ship.

## Controls

| Action | Control |
| --- | --- |
| Move and look around | WASD and mouse |
| Jump or swim up | Space |
| Mine, attack, or fire the equipped bow | Left-click |
| Place a block, use an item, or raise the equipped shield | Right-click |
| Interact with a locker, gate, or repair bench | F |
| Open inventory and crafting | E |
| Select a hotbar slot | 1–9 or mouse wheel |
| Observe wildlife or open the journal | G or J |
| Change perspective on the island | F5 |
| Pause and release the mouse | Esc |

## How the project runs

The Python file `app.py` runs the Streamlit launcher, displays the lighthouse artwork, and provides a way to export worlds saved in the old embedded version. The game itself runs in `index.html`. JavaScript handles world generation, tides, movement, crafting, combat, and saves. Three.js renders the voxel world and characters in the browser.

To run the launcher locally, run these commands from the repository folder:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The launcher’s Play button opens the published game. To test local game changes, open the repository’s `index.html` in a desktop browser with WebGL 2. Use **Graphics · Low** for a shorter view distance. Worlds are saved in the browser at the address where you play. Use **Export World** and **Import World** on the title screen to transfer a save.

Three.js is distributed under the MIT license. The license is included in `index.html`.
