# Tideland

A standalone first-person voxel game with six islands in a seeded 160 × 160 world, caves, mining, block building, crafting, berries, swimming, a day/night cycle, and night creatures. Survival has a lighthouse restoration quest. Creative allows flight and unlimited building. The world has a finite boundary.

## Wildlife, navigation, and health

Island sheep graze near camp, copper foxes flee when approached, and coast gulls circle the islands. Aim at a nearby animal and press G to record it in the wildlife journal. J opens the journal. After recording a sheep, equip berries and press G within four blocks to feed it. It follows for a short time on walkable terrain. Your journal carries over with the rest of your world save.

The survival HUD shows a segmented health bar, a stamina bar while sprinting or recovering, and a compass. Fall damage and zombie attacks reduce health. Press F to eat a berry when injured. The lighthouse still takes priority near its base.

## Play

Extract the ZIP. Open game.html in a current desktop browser with WebGL 2 enabled. All code, the Three.js renderer, textures, and icons are embedded. Use Low graphics for a shorter view distance and lower rendering resolution.

Choose a seed and a mode. An existing seed and mode resumes its save on the same browser and origin, if browser storage is available. Entering a different seed makes a separate world. Moving from a local file to a hosted site creates a separate save.

Click Enter world to capture the mouse. Move it to look, aim with the center crosshair, and press Escape to pause. Click Resume to recapture. If capture is blocked inside Streamlit, select Open game in a new tab on the capture screen and click Enter world in that tab. The default sensitivity is 100%. Change it in Controls if needed.

WASD moves, Space jumps or swims, Ctrl or double-tap W sprints, and Shift sneaks. Left-click mines or attacks. Right-click places or uses the selected item. E opens the inventory and crafting. Select from nine slots using 1–9 or the mouse wheel. F5 cycles the three views and F11 or V toggles fullscreen. In Creative, double-tap Space to toggle flight, then hold Space or Shift to rise or descend. G and J open up wildlife observation and the journal. F retains its lighthouse and berry shortcut.

## Camp supplies

Craft four torches with two planks. A campfire takes two timber and three stone. Place either on a solid block above the water. They cast warm light and carry over in your save. Right-click a campfire after sunset to rest until dawn and recover two health. Spend too long underwater and you lose health. The blue air meter shows how much time you have left.

## Hunting, cooking, and building

Left-click a sheep, fox, or gull at close range to hunt it. Meat goes directly into your pack. Sheep yield two portions. A stone blade takes two stone and one plank and hits harder than your hand. Hunted wildlife returns after an in-game day or two.

Equip raw meat in the hotbar, then right-click a placed campfire. After five seconds of active play, right-click the fire to collect the cooked meat. Equip cooked meat and right-click away from the fire to eat and recover up to five health. The fire handles one portion at a time. Cooking progress carries over when you save.

Craft terracotta tiles, cut sandstone, and glass from the pack. Right-click a standing gate to open or close it, or a lantern block to switch it on or off. A lever switches every gate and lantern within four blocks, counting steps along the three block axes. An open gate is walkable. The gate stays open if you are standing in it when it receives a close signal.

Zombies rise at night. They shamble toward you, stagger when struck, and disappear at dawn. Walls and closed gates block their movement.

## The beacon

Turn timber into planks. Make a wood pick from four planks. Mine three stone and combine them with two more planks to make a stone pick. Look west of the starting clearing for the walk-in quarry. Collect three tideglass and combine them with four planks. Cross to the striped lighthouse and press F near its base. The beacon stays lit and free building continues. A full crafting route needs three timber, three stone, and three tideglass.

## Streamlit deployment

Tideland is a separate project. Upload app.py, game.html, requirements.txt, and README.md to the root of your Tideland GitHub repository. Choose app.py as the main file path in Streamlit Community Cloud. Alternatively, run python -m pip install -r requirements.txt followed by python -m streamlit run app.py. The game runs on the player's device.

Original game, world generation, and artwork. Includes Three.js under the MIT license, reproduced in game.html.
