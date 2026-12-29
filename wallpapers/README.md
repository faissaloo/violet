# Violet wallpapers

[Cherry Terrace](cherry-terrace.png) is the 1920 × 1200 desktop master. Its Blender scene lives in [courtyard.py](../src/courtyard.py) beside [studio.py](../src/studio.py). Cycles renders the cherry trees, mountain villages, water and mosaic from geometry and procedural materials.

The [terrace inlay](../src/terrace.py) follows the pool around both corners. The two strands of the border cross above and below one another. Larger stone medallions mark the tree aisles, and smaller ones fill the gaps between them. To change the design, edit the strand spacing in `pitch` and the medallion positions at the end of `mosaic()`. When adjusting the sun in the main scene, check the reflection on the left aisle at full size.

The snow cover follows elevation and slope. `hillside()` sets the ground level for the foreground forest, houses, orchards and paths. Edit the village centres above `footpath()` to move the clusters. The mountain terrain and distant trees use separate random seeds so edits leave the cherry blossoms in place.

Run these commands at the project root after setting up the [local renderer](../docs/setup.md#project-workspace).

```sh
mkdir -p build
.venv/bin/python src/courtyard.py --draft
.venv/bin/python src/courtyard.py
```

Review `build/cherry-terrace-proof.png` and `build/cherry-terrace.png` before updating the master. Plasma uses a separate copy under the user's Pictures directory. Rendering leaves the desktop unchanged.

## Design history

* [First reference](history/Courtyard-of-Light.png) was generated separately. The Cycles scenes use no image from that reference.
* [Turquoise courtyard](history/courtyard.png), [Violet courtyard](history/courtyard-violet.png) and [flowering courtyard](history/courtyard-sakura.png) preserve the earlier renders.
* [Palette comparison](history/courtyard-palette.png) shows the earlier studies beside the workstation's installed icons. The application guide uses the semantic KDE palette.
* The Python files in `history/` are snapshots. They expect the project root as the working directory and the same Blender environment as the current scene. The palette script uses system Python, local icons and the earlier renders in `build/`.

The master and source belong here. Store active desktop copies, local backups and generated previews separately from the source.
