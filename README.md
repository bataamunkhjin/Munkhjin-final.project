# DragonCraft

A first-person voxel game with six islands in a seeded 160 × 160 world, caves, mining, block building, crafting, berries, swimming, a day/night cycle, and night creatures. In Survival, your ship wrecked yesterday. You wash up alone and must relight the lighthouse to signal a rescue ship. Creative allows flight and unlimited building. The world has a finite boundary.

## Wildlife, navigation, and health

Island sheep graze near camp, copper foxes flee when approached, and coast gulls circle the islands. Aim at a nearby animal and press G to record it in the wildlife journal. J opens the journal. After recording a sheep, equip berries and press G within four blocks to feed it. It follows for a short time on walkable terrain. Your journal carries over with the rest of your world save.

The survival HUD shows a segmented health bar, a stamina bar while sprinting or recovering, and a compass. Fall damage and zombie attacks reduce health. Press F to eat a berry when injured. Press F at the repair bench inside the lighthouse when you are ready to send the rescue signal.

## Play

Extract the ZIP and open **index.html** in a desktop browser with WebGL 2 enabled. The 3D world, inventory, and crafting all run in the browser. Use Low graphics for a shorter view distance and lower rendering resolution.

Choose a seed and mode, then click **New World** to create a separate save. You can use the same seed to play the same terrain from scratch. To return to any world saved on this browser at this address, select it under **Saved world** and click **Continue World**. An older save appears as **Original world**.

Click **New World → Get up** or **Continue World** to capture the mouse. Move the mouse or slide a finger on the touchpad to look. Press Escape to pause and release the cursor. Click Resume to recapture. This version loads directly in the Streamlit page. If Chrome still denies capture, click **Click to capture mouse** to retry. Adjust sensitivity under Controls.

WASD moves, Space jumps or swims, Ctrl or double-tap W sprints, and Shift sneaks. Left-click mines or attacks. Right-click places or uses the selected item. E opens the inventory and crafting. Select from nine slots using 1–9 or the mouse wheel. F5 cycles the three views and F11 or V toggles fullscreen. In Creative, double-tap Space to toggle flight, then hold Space or Shift to rise or descend. G and J open up wildlife observation and the journal. F retains its lighthouse and berry shortcut.

## Camp supplies

Craft four torches with two planks. A campfire takes two timber and three stone. Place either on a solid block above the water. They cast warm light and carry over in your save. Right-click a campfire after sunset to rest until dawn and recover two health. Spend too long underwater and you lose health. The blue air meter shows how much time you have left.

## Hunting, cooking, and building

Left-click a sheep, fox, or gull at close range to hunt it. Meat goes directly into your pack. Sheep yield two portions. A stone blade takes two stone and one plank and hits harder than your hand. Hunted wildlife returns after an in-game day or two.

Equip raw meat in the hotbar, then right-click a placed campfire. After five seconds of active play, right-click the fire to collect the cooked meat. Equip cooked meat and right-click away from the fire to eat and recover up to five health. The fire handles one portion at a time. Cooking progress carries over when you save.

Craft terracotta tiles, cut sandstone, and glass from the pack. Right-click a standing gate to open or close it, or a lantern block to switch it on or off. A lever switches every gate and lantern within four blocks, counting steps along the three block axes. An open gate is walkable. The gate stays open if you are standing in it when it receives a close signal.

Zombies rise at night. They shamble toward you, jump one-block ledges, stagger when struck, and disappear at dawn. Taller walls and closed gates can block them.

## The Ember Gate

The bronze door stands just north of the starting clearing. Craft a bow from two timber and three leaves, a shield from five planks and two stone, and arrows in batches of eight from two planks and one stone. Bring 20 arrows for the first attempt. Press F near the entrance to travel to the Ember Realm.

Equip the bow and left-click to shoot. On the islands, arrows can hit wildlife and zombies, and solid blocks stop them. In the Ember Realm, aim at Sauron or his dragon. Missed arrows return automatically. When the dragon starts charging its breath, select the shield and hold right-click. The shield blocks all fire damage while raised. Without it, a hit costs three health in Survival. Defeat Sauron by landing 20 arrow hits. You can use the return arch at any point by pressing F nearby. Landed hits and the victory state are saved on this browser.

## Wooden door and bed

Craft a wooden door from six planks. Place it on solid ground with two blocks of headroom. Right-click either half to open or close it. Mine either half to recover the entire door.

Craft a bed from three planks and three leaf blocks. Place it with two clear floor blocks in the direction you face. Right-click it to set your respawn point. Right-click after sunset to sleep until dawn. If your bed is gone or blocked when you respawn, you return to the starting camp.

## Sauron’s reward chest

After the twentieth landed arrow, a chest appears near the center of the Ember Realm. Walk up to it, press F or right-click, and choose Take all. It contains eight tideglass, 64 stone bricks, 32 glass blocks, 12 lantern blocks, 48 arrows, 12 cooked meat, 32 planks, a placeable Ember Trophy, and Sauron’s ring. If you collected the treasure in an earlier version, return to the chest to collect the ring. A completed fight from an earlier save also unlocks this chest. The treasure can be collected once per world.

## Signal for rescue

1. Mine tideglass with the stone pick. Look for the seam in the quarry west of the starting clearing.
2. Defeat Sauron and take his ring from the victory chest. The chest also contains eight tideglass.
3. Craft a beacon lens from three tideglass and four planks. Bring the lens, the ring, and **eight additional loose tideglass** to the lighthouse. A lighthouse lit in an earlier version already has its lens fitted.
4. Enter through the open doorway on the south side. Walk up to the ground-floor repair bench and press **F**. Look east for the ship. Once it reaches the island, you can continue exploring your saved world.

## Play on GitHub Pages

Upload **index.html** to the root of a public GitHub repository. Open **Settings → Pages**, choose **Deploy from a branch**, then select **main** and **/(root)**. Save and use **Visit site** after publishing finishes. Use the Pages website URL for normal mouse-look.

## Move a Streamlit save

To export a previous world, upload the included **app.py** and **index.html** to the repository that serves your existing Streamlit app. Visit the old Streamlit address in the browser that holds your save. At the title screen, select the save and click **Export World**. Visit the Pages URL, click **Import World**, and choose that JSON file. The import creates a separate copy at the new address.

You can also open index.html directly on your desktop. Saves belong to the browser and the address used to play.

Original game, world generation, and artwork. Includes Three.js under the MIT license, reproduced in index.html.
