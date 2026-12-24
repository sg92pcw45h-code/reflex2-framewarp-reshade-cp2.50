# v0.6.0-cp250.1 · Cyberpunk 2077 2.50 preview

For Steam **3.0.5813403**. Based on [FrameWarp v0.6.0 by chasmlol](https://github.com/chasmlol/reflex2-framewarp-reshade/releases/tag/v0.6.0). Community build for [issue #15](https://github.com/chasmlol/reflex2-framewarp-reshade/issues/15).

Download **FrameWarp-v0.6.0-cp250.1.zip** from Assets. Existing v0.6.0 users can replace just `bin/x64/FrameWarp.addon64` after backing up the old file. MO2 users can install the ZIP as an override. New users need [upstream dependencies](https://github.com/chasmlol/reflex2-framewarp-reshade/blob/v0.6.0/docs/manual-install.md) first. See FrameWarp-250/INSTALL.md inside the ZIP.

- Restores 2.50 camera, look and camera-plane matching. Start on foot with Draw Ahead at 0 and use the ReShade slider. Draw Ahead hotkeys are disabled.
- Includes the experimental Optics Test 3 camera adjustment. Existing Test 3 users already have this exact binary.
- Scope images, reticles and long muzzles can still lag. Lower Draw Ahead and higher base FPS helped in testing.
- Camera tracking stays in first-person mode. Try F10 to disable warp in vehicles, especially in third person.
- One modded Steam setup verified. No automatic game version guard. Remove the override before updating.

Verify the ZIP against SHA256SUMS.txt. The extracted add-on SHA-256 is `ea8177607a2739780dfd8255d8084b64e0cd764c74b7acecfa31c274f533e368`. The binary is unsigned. No game files or third-party runtimes included.
