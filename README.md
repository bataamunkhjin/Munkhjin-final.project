# Tideland

A standalone first-person voxel game with six islands in a seeded 160 × 160 world, caves, mining, block building, crafting, berries, swimming, a day/night cycle, and night creatures. Survival has a lighthouse restoration quest. Creative allows flight and unlimited building. The world has a finite boundary.

## Wildlife, navigation, and health

Island sheep graze near camp, copper foxes flee when approached, and coast gulls circle the islands. Aim at a nearby animal and press G to record it in the wildlife journal. J opens the journal. After recording a sheep, equip berries and press G within four blocks to feed it. It follows for a short time on walkable terrain. Your journal carries over with the rest of your world save.

The survival HUD shows a segmented health bar, a stamina bar while sprinting or recovering, and a compass. Fall damage and shade attacks reduce health. Press F to eat a berry when injured. The lighthouse still takes priority near its base.

## Play

Extract the ZIP. Open game.html in a current desktop browser with WebGL 2 enabled. All code, the Three.js renderer, textures, and icons are embedded. Use Low graphics for a shorter view distance and lower rendering resolution.

Choose a seed and a mode. An existing seed and mode resumes its save on the same browser and origin, if browser storage is available. Entering a different seed makes a separate world. Moving from a local file to a hosted site creates a separate save.

**Easy camera is the default.** WASD moves. Left/right arrows turn and up/down arrows tilt the view. Point at any visible block and click to mine, or right-click to place against that face. Drag the world to turn with a mouse or trackpad. You can hold left-click to keep mining. In Controls, change Look speed from 1 to 5 or choose Captured mouse for classic first-person controls. Both settings are remembered on this browser when storage is available.

Use the Fullscreen button or V to enter and exit fullscreen. If an embedded browser denies native fullscreen, the game expands to the available area. Escape pauses the game. Space jumps or swims upward. Shift sprints while stamina lasts. In Creative, Space rises and Q descends. Use 1–8 or the mouse wheel for the hotbar. E opens your pack and recipes. Click an inventory item to equip it. F eats berries or installs the beacon lens when near the lighthouse. Left-click repels nearby shades.


## The beacon

Turn timber into planks. Make a wood pick from four planks. Mine three stone and combine them with two more planks to make a stone pick. Look west of the starting clearing for the walk-in quarry. Collect three tideglass and combine them with four planks. Cross to the striped lighthouse and press F near its base. The beacon stays lit and free building continues. A full crafting route needs three timber, three stone, and three tideglass.

## Streamlit deployment

Tideland is a separate project. Upload app.py, game.html, requirements.txt, and README.md to the root of a new GitHub repository. Choose app.py as the main file path in Streamlit Community Cloud. Alternatively, run python -m pip install -r requirements.txt followed by python -m streamlit run app.py. The game runs on the player's device.

Original game, world generation, and artwork. Includes Three.js under the MIT license, reproduced in game.html.
