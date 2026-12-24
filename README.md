# FrameWarp for Cyberpunk 2077 2.50

[Download the 2.50 patch](https://github.com/sg92pcw45h-code/reflex2-framewarp-reshade-cp2.50/releases/download/v0.6.0-cp250.1/FrameWarp-v0.6.0-cp250.1.zip) · [Release notes and checksums](https://github.com/sg92pcw45h-code/reflex2-framewarp-reshade-cp2.50/releases/tag/v0.6.0-cp250.1)

I stayed on 2.50 for my mods. [chasmlol's FrameWarp](https://github.com/chasmlol/reflex2-framewarp-reshade) ran on my setup, but [Draw Ahead and Movement were missing from ReShade](https://github.com/chasmlol/reflex2-framewarp-reshade/issues/15). This unofficial patch brings both back and restores the camera correction used by **Gun held still**.

I tested it on a heavily modded **Steam 2.50** installation (Cyberpunk2077.exe version **3.0.5813403**). It actually worked pretty good. I had like 70ms of latency when I modded the game with path tracing on. But after turning framewarp on to reduce latency to 10ms, frame gen to make it look smoother and Dlss to get more fps so that framewarp creates less artifacts, it worked great for me. I only use gorilla arms, so other than some ui bugs its ok. Aiming with guns is a bit wonky at times depending on how low your fps is.
## Installation

**Already have FrameWarp v0.6.0 working?** Skip to step 2.

1. Follow the [original v0.6.0 installation instructions](https://github.com/chasmlol/reflex2-framewarp-reshade/releases/tag/v0.6.0). The patch only includes the replacement add-on and documentation.
2. Close the game and back up `FrameWarp.addon64` outside the game folder.
3. Extract the patch ZIP into your Cyberpunk 2077 folder. Replace `bin\x64\FrameWarp.addon64` when prompted.

**Mod Organizer 2** users can install the ZIP as a separate mod instead of replacing the file manually. Give it priority over the original add-on and keep the original dependencies enabled.

## In game

Enable DLSS and DLSS Frame Generation in Cyberpunk. Load a save on foot, press **Home** and open **Add-ons → Frame Warp**. Leave the separate Frame generation option in ReShade off for the first test.

Turn on **Gun held still** and start with **Draw Ahead** at zero. Use **F10** to compare FrameWarp on and off, then raise Draw Ahead gradually with the slider. The Draw Ahead hotkeys are disabled in this build.

## Known issues

- **Scopes and long weapons.** Some sights, sniper scope images and LMG muzzles can lag behind the camera. Keeping Draw Ahead low helped on my setup, especially at lower base FPS.
- **Vehicles.** The third-person camera can wobble because FrameWarp stays in first-person mode. I use **F10** to turn it off while driving and back on when I get out.

If Draw Ahead or Movement is still missing, [check the three startup messages in ReShade.log](fw250/INSTALL.md#verify-the-install).

## Removal and updates

Restore your backup or disable the MO2 override before updating the game. The patch doesn't check your game version automatically.

## Building the patch

The [2.50 build script](fw250/build.py) patches the original v0.6.0 add-on. Running the upstream `build.bat` alone won't produce this version. See the [build instructions](fw250/DEVELOPMENT.md) to reproduce the release and verify its checksum.

[MIT license](fw250/LICENSE)
