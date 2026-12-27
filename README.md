# Female Endministrator for Jason · v1.0.0-beta.1

**Female Endministrator**　[简体中文](README_zh-CN.md) · [Release notes](docs/RELEASE.md) · [Troubleshooting](docs/FAQ.md) · [Credits](CREDITS.md)

Play as the female Endministrator from *Arknights: Endfield* in Jason’s role in *GTA VI* offline story mode. Standalone mode keeps the original Lucia. Both modes keep the original game audio.

**[Download the standalone beta](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1)** · Choose `AdminF-Core-v1.0.0-beta.1.zip` and `SHA256SUMS.txt`. Developers need the matching Source archive for the pinned snapshot and face tables.

**Want Si and the Endministrator together?** Use the [dual installer from Si v1.0.2](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/blob/v1.0.2/docs/DUAL.md) and skip the standalone steps below.

![Female Endministrator at rest and in five vowel poses](media/face02.png)

*In-game captures from the Face02 development build. A test plugin triggered each pose individually. The standalone package still awaits in-game testing.*

- [Technical test model converted to PMX by cy174](https://www.aplaybox.com/details/model/jEku8mg1zrSn) · Game adaptation by DaydreamStarRiver.
- Timed blinks and gaze tracking combine with eyelid, brow and lip movement. Jaw motion blends five vowel shapes (A, I, U, E, O). Individual speech sounds may differ.
- The revised layout moves the face away from the texture area affected by streaks. In VODKA’s F7 view, the mod hides the head and parts of the collar. A short delay helps keep hair out of view when switching back.

> Use a dedicated App and VicePeds Importer. Do not stack the two standalone installers. Separate App folders may still share the same Importer.

## Requirements

Windows 10/11 x64, PowerShell, Python 3.11 or newer, Xbox game data 1.0.2.1 and the following components.

- [VODKA 0.9.0](https://github.com/skuza-oss/vodka)
- [VicePeds](https://github.com/FrosttysBots/VicePeds) + Importer 1.0.4 + Pillow
- [ViceHook](https://github.com/0x000NULL/vicehook) + Custom Characters + [vicerpf-modloader](https://github.com/0x000NULL/vicerpf-modloader)

Confirm that the original characters load first. Use isolated test data, keep backups and allow several GB for the rebuild. Obtain the game and dependencies separately.

## Dual installation · Endministrator and Si

1. Get [AdminF Core](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1) and [Si v1.0.2 Core](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.2). Check each against its own release’s `SHA256SUMS.txt`. **Extract only Si Core** and keep `AdminF-Core-v1.0.0-beta.1.zip` intact.
2. If you already use a standalone mod, restore the original character in VicePeds, exit and wait for the rebuild. Switch back to `vodka.exe`, close the launcher and run the old uninstaller.
3. In the extracted Si folder, follow the [dual guide](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/blob/v1.0.2/docs/DUAL.md) to point `installer/Install-Dual.ps1` at the AdminF ZIP. Run with `-DryRun` first. Skip both `Install-AdminF.ps1` and `Install-SiMod.ps1`.
4. Start `vodka-dual.exe`. Assign `AdminF.character` to Jason and `Si.character` to Lucia, exit as prompted, wait for rebuilding to finish and restart.

To remove dual mode, restore both original characters, wait for the rebuild, switch back to `vodka.exe` and close the launcher. Use `Uninstall-Dual.ps1` in the Si package. The standalone AdminF archive and its uninstaller remain unchanged.

## Standalone installation · Jason only

1. In PowerShell, compare the Core filename and SHA-256 against the checksum list. Extract Core into an empty folder if they match. Source is for developers.

~~~powershell
Get-FileHash .\AdminF-Core-v1.0.0-beta.1.zip -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
~~~

2. Close the game, launcher and character tools. Open PowerShell in the extracted folder. Set the sample path to the App folder containing the original `vodka.exe` and `mods`, then run the preflight.

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Verify-Checksums.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-AdminF.ps1 -Vodka $app -DryRun
~~~

3. After verification passes and the preflight prints `Dry run OK. No writes.`, install from the same window.

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-AdminF.ps1 -Vodka $app
~~~

4. Select `vodka-AdminF.exe` in the launcher. In VicePeds, assign `AdminF.character` to Jason and keep the original Lucia. Exit as prompted, wait for the rebuild, then restart. Use only VODKA’s F7 for first-person mode.
5. The installer stores its state and three original scripts in `.endmin-core` and adds two outfit files to the Importer. Keep the backup and this uninstaller. Do not clear `mods/rpf` by hand.

## Standalone removal and upgrades

Restore Jason in VicePeds. Exit and wait for the rebuild. Switch back to `vodka.exe` and close the launcher. In the extracted folder for this version, set the App path again and run the preflight.

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app -DryRun
~~~

After the preflight passes, uninstall in the same window. Remove the old release before upgrading.

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app
~~~

## Known limitations

Si v1.0.2 dual mode was tested in the opening scene and during F7 transitions with the Endministrator on a balcony. This standalone package has not been tested in game. Driving, combat, outfit changes and longer sessions may show clipping. Earlier sessions timed out while suspending on window close and the runtime terminated the process. The cause and save behavior remain unverified. Keep a separate copy of your saves.

Free, non-commercial fan project. Retain credits and do not redistribute the model separately. See the [build guide](BUILD.md), [code license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
