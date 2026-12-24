# Install the Cyberpunk 2077 2.50 preview

## Check your setup

Windows x64, Cyberpunk 2077 Steam 2.50, file version **3.0.5813403**. Check Cyberpunk2077.exe → Properties → Details. An in-game label of 2.5 alone cannot identify the executable. From PowerShell in the game's bin\x64 directory, run the following for an exact comparison.

```powershell
Get-FileHash .\Cyberpunk2077.exe -Algorithm SHA256
```

Tested SHA-256 is `D36E74C47592E9C656AE250078CB40B2BE63C782AF5BFBEFF2280D43E653FAB4`. If it differs, stop here. Game updates can change the camera code. Remove this override before updating.

**Already running upstream v0.6.0?** Keep your existing dependencies. Skip the installer.

**First installation?** Follow the [upstream manual guide](https://github.com/chasmlol/reflex2-framewarp-reshade/blob/v0.6.0/docs/manual-install.md) for a compatible NVIDIA GPU and driver, ReShade with full add-on support, your own nvngx_latewarp.dll and the HUD compiler files dxcompiler.dll and dxil.dll. Use the [v0.6.0 release](https://github.com/chasmlol/reflex2-framewarp-reshade/releases/tag/v0.6.0) for the matching setup. Check who owns any existing dxgi.dll first. Preserve existing ReShade presets, shader folders and other loaders. Install this preview last. Running the upstream installer again may replace it.

## Choose one method

**Manual.** Close the game. Back up the current FrameWarp.addon64 outside the game and active mod folders. Copy the ZIP's bin folder into the Cyberpunk 2077 root so the file ends up at `Cyberpunk 2077\bin\x64\FrameWarp.addon64`. Keep the included FrameWarp-250 folder with the license and this guide. Do not copy the bin folder inside bin\x64.

**MO2.** Install the release ZIP as a new mod, enable it in the intended profile and make it win the conflict for bin\x64\FrameWarp.addon64. Launch through that profile. Check the Data tab for the winning file. Keep any existing dependency mod enabled. If your loader reads only the physical folder, use the manual method instead.

**Other managers.** Confirm the deployment preview maps bin to the game root. Avoid installing this as a REDmod or CET script. Use one effective copy with the exact file name. Preserve settings from other mods.

## First run

Enable DLSS and DLSS Frame Generation in the game as in upstream's setup. Load a save and start on foot. Open Home → Add-ons → Frame Warp. Leave the separate Frame generation toggle in the add-on off initially. Start with Movement off, Draw Ahead 0 and Gun held still on. Turn beside a wall and compare F10 off/on. Try Movement separately. Increase Draw Ahead in small steps if comfortable. The playtest used around 0.65, which can still show scope wobble. Use base FPS when comparing responsiveness.

## Verify the install

Check a fresh ReShade.log from this launch. For MO2 also check Overwrite. Look for “now passes through the add-on” at each offset.

| Hook | Expected location |
| --- | --- |
| Camera hand-over | +0xD2A1EC |
| Look code | +0x648844 |
| Planes' cameras | +0x4240DC |

The first-person camera tracking fallback is expected on this build. A zero-match message for any hook is a failure. Registration alone does not establish that warp is active. Move the camera with warp enabled and look for a nonzero warped count. If a hook is missing, the game crashes or the camera behaves incorrectly, roll back.

Optional local diagnostic from the project checkout with Python 3.10+ and a single-session log. It prints a summary without uploading anything. Specify the actual winning add-on file for MO2.

```powershell
python fw250/check.py "PATH\ReShade.log" --exe "PATH\Cyberpunk2077.exe" --addon "PATH\FrameWarp.addon64"
```

## Optional depth test

The playtest had an independent `bin\x64\framewarp-gun.txt` containing `1.50`. This ZIP preserves your setting. To experiment, back up the file or use a separate MO2 mod. Put only `1.50` in the text file and restart. Look for 1.500 metres in ReShade.log. This excludes more near geometry from warping and can affect walls or other nearby objects. It cannot guarantee scope alignment. Restore the original file or remove the newly created one to revert.

## Roll back

Close the game. Disable the preview in your manager or restore the original add-on from backup. If there was no previous add-on, remove the preview file. Revert any manual depth change separately. Keep shared DLLs and presets. F10 only toggles the effect for comparison.

For reports include the game build, add-on hash, base/shown FPS, relevant settings and the three hook lines. Remove private paths and account details. Leave saves, binaries and full logs out of public issues.
