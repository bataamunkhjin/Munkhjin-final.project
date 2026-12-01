# Tideland

A standalone first-person voxel game with six islands in a seeded 160 × 160 world, caves, mining, block building, crafting, berries, swimming, a day/night cycle, and night creatures. Survival has a lighthouse restoration quest. Creative allows flight and unlimited building. The world has a finite boundary.

## Play

Extract the ZIP. Open game.html in a current desktop browser with WebGL 2 enabled. All code, the Three.js renderer, textures, and icons are embedded. Use Low graphics for a shorter view distance and lower rendering resolution.

Choose a seed and a mode. An existing seed and mode resumes its save on the same browser and origin, if browser storage is available. Entering a different seed makes a separate world. Moving from a local file to a hosted site creates a separate save.

WASD moves. Use the mouse to look. Space jumps or swims upward. Shift sprints. In Creative, Space rises and Q descends. Left mouse mines blocks or repels nearby shades. Right mouse places the selected block against the targeted face. Use 1–8 or the mouse wheel for the hotbar. E opens the pack and recipes. Click an inventory item to equip it. F eats berries or installs the beacon lens when near the lighthouse. Escape pauses. If mouse capture is unavailable, drag to look and click to mine.

## The beacon

Turn timber into planks. Make a wood pick from four planks. Mine three stone and combine them with two more planks to make a stone pick. Look west of the starting clearing for the walk-in quarry. Collect three tideglass and combine them with four planks. Cross to the striped lighthouse and press F near its base. The beacon stays lit and free building continues. A full crafting route needs three timber, three stone, and three tideglass.

## Streamlit deployment

Tideland is a separate project. Upload app.py, game.html, requirements.txt, and README.md to the root of a new GitHub repository. Choose app.py as the main file path in Streamlit Community Cloud. Alternatively, run python -m pip install -r requirements.txt followed by python -m streamlit run app.py. The game runs on the player's device.

Original game, world generation, and artwork. Includes Three.js under the MIT license, reproduced in game.html.
