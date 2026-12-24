# Reproducing the 2.50 build

This is a binary compatibility patch project. The upstream C++ source and its build.bat, if present in a fork, still build upstream. Use this directory for the 2.50 preview. The exact upstream release binary is required because the file offsets depend on compiler and linker output.

## Local build

Use Python 3.10+ without optimization and a clean checkout. No third-party packages required. Download the [original FrameWarp.addon64](https://github.com/chasmlol/reflex2-framewarp-reshade/releases/download/v0.6.0/FrameWarp.addon64) to a temporary directory. Never point the output directory at your game.

```powershell
python fw250/test_release.py
python fw250/build.py "PATH\FrameWarp.addon64"
```

The build only reads its input. It checks the input, intermediate and final SHA-256, runs structural and synthetic checks and creates a deterministic ZIP plus SHA256SUMS.txt under fw250/dist. The release includes the MIT notice and installation guide. Only distribute those two generated assets. GitHub's automatic source archives lack the add-on.

| Stage | SHA-256 |
| --- | --- |
| chasmlol v0.6.0 | `b01a21ef6b5b3c5bb42eff6f1fc20a3a997dc2310ebe7a95d07f652a23d85c3c` |
| 2.50 matching and keyboard changes | `1772367aa0cca6e991ddf4afd0f2b6e2bf9a434375dc4f05a370ae0017c7144e` |
| Preview / Optics Test 3 | `ea8177607a2739780dfd8255d8084b64e0cd764c74b7acecfa31c274f533e368` |

## Review map

All offsets in build.py are **file offsets within the add-on**. The ReShade log reports game-relative addresses. No game executable is modified.

1. The EDITS table updates matching data in three spans for the camera hand-over, input, plane cameras and camera rebuild path. It aligns the look scanner's initial filter and suppresses two Draw Ahead key checks. It does not swallow game input. Avoid Page Up in menus.
2. foreground() preserves the original weapon camera rebuild. A helper in the existing code section additionally passes the weapon rotation to plane 3 only for matched zoom above 1.05 through 32, matching FOV, no nested-camera flag and a matching scene rotation. The helper adds an x64 unwind entry and adjusts PE section metadata. It assumes the same camera layout as the tested build.
3. validate() checks the call destinations, unwind layout, ordered entries and ten synthetic camera cases. These checks do not establish which objects the renderer draws in plane 3. Existing log counters cannot confirm a plane 3 correction.
4. check.py summarizes one fresh log. A nonzero exit indicates missing evidence or a supplied hash mismatch. An old or concatenated log can give misleading results. The hash checks are optional diagnostics and are not enforced at runtime.

## Before accepting a new build

Confirm the official asset hash, review each change and rerun tests. Do not relax the hash checks to support a different binary. Validate the controls, startup lines, mouse, HUD, weapon alignment, vehicle transitions and rollback on a separate game profile. Compare matching scenes with F10 and record base FPS separately from generated frames. Record store, executable hash, ReShade version, runtime, mod manager and relevant camera mods.

Open work includes native source-level integration, camera mode detection, opt-in vehicle bypass that respects a manual off state, and distinguishing lens contents from weapon geometry.
