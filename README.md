# FrameWarp for Cyberpunk 2077 2.50

**Unofficial Windows preview · Steam 3.0.5813403 · based on [chasmlol's v0.6.0](https://github.com/chasmlol/reflex2-framewarp-reshade/releases/tag/v0.6.0)**

Staying on 2.50 for your mods? This build brings back the camera and look hooks used by **Draw Ahead**, **Movement** and **Gun held still**. It addresses [upstream issue #15](https://github.com/chasmlol/reflex2-framewarp-reshade/issues/15). It changes one ReShade add-on. Your game executable, saves, CET, redscript and existing presets stay untouched.

## Get started

1. Open **Releases** on this repository. Choose the **v0.6.0-cp250.1** preview and download **FrameWarp-v0.6.0-cp250.1.zip** from Assets. GitHub's automatic source archives are for developers.
2. Check your game build and dependencies in the [installation guide](fw250/INSTALL.md). Already have v0.6.0 running? Close the game and replace only `bin/x64/FrameWarp.addon64`, or install the ZIP as an MO2 override.
3. Load a save on foot. Open **Home → Add-ons → Frame Warp**. Start at Draw Ahead **0** with Gun held still enabled. Toggle with **F10**, then raise Draw Ahead gradually.

> **Tested on one heavily modded Steam setup.** The log showed all three hooks and active warping. Individual mods, other stores, controllers and every graphics combination have not been independently tested. For 2.51 use [upstream](https://github.com/chasmlol/reflex2-framewarp-reshade). Support for 2.31 and other executable builds is unverified. The add-on itself does not enforce the game hash.

## What to expect

| Symptom | What to try |
| --- | --- |
| Scope housing, reticle or magnified view trails the camera | Lower Draw Ahead, down to zero if necessary. Higher base FPS helped in playtesting. Try F10 to compare. |
| Long weapons such as LMGs wobble at the muzzle | Keep Gun held still enabled. See the [optional depth test](fw250/INSTALL.md#optional-depth-test). |
| Third-person vehicle camera wobbles | Toggle off with F10 before driving. Toggle back on after exiting if desired. Automatic vehicle switching is unavailable. |
| Draw Ahead or Movement missing | Check the effective add-on, the game version and the [three startup lines](fw250/INSTALL.md#verify-the-install). |

The experimental second camera adjustment from Optics Test 3 is included. Scope alignment remains an open issue. The add-on's Draw Ahead keyboard shortcuts are disabled in this build. Use the slider. Other mods and the game can still respond to Page Up, so avoid pressing it in menus.

## Project

- [Installation, mod managers, log checks and removal](fw250/INSTALL.md)
- [Build from the pinned upstream binary and review the changes](fw250/DEVELOPMENT.md)
- [Release notes and verification hashes](fw250/RELEASE.md)

Credit to **chasmlol** for FrameWarp. This community compatibility patch is independent of the upstream maintainer, NVIDIA and CD PROJEKT RED. [MIT license](fw250/LICENSE). No game files, ReShade, NVIDIA runtime or compiler libraries are distributed here.
