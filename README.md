# Female Endministrator for Jason · v1.0.0-beta.1

**Standalone**　[简体中文](README_zh-CN.md) · [Release notes](docs/RELEASE.md) · [Troubleshooting](docs/FAQ.md) · [Credits](CREDITS.md)

Play as the female Endministrator from *Arknights: Endfield* in Jason’s role in *GTA VI* offline story mode. Lucia and the game’s original audio stay unchanged.

**[Download the standalone beta](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1)** · Choose `AdminF-Core-v1.0.0-beta.1.zip` and `SHA256SUMS.txt`. Developers need the matching Source archive for the pinned snapshot and face tables.

![Female Endministrator at rest and in five vowel poses](media/face02.png)

*In-game captures from the Face02 development build. A test plugin triggered each pose individually. The standalone package still awaits in-game testing.*

- [Technical test model converted to PMX by cy174](https://www.aplaybox.com/details/model/jEku8mg1zrSn) · Game adaptation by DaydreamStarRiver.
- Timed blinks and gaze tracking combine with eyelid, brow and lip movement. Jaw motion blends five vowel shapes (A, I, U, E, O). Individual speech sounds may differ.
- The revised layout moves the face away from the texture area affected by streaks. In VODKA’s F7 view, the mod hides the head and parts of the collar. A short delay helps keep hair out of view when switching back.

> **Compatibility**　Use a clean, dedicated App folder and VicePeds Importer. Do not stack Si, the male prototype or a dual-character build. Two App folders can still share one Importer. This beta has no mask toggle or voice pack.

## Requirements

Windows 10/11 x64, PowerShell, Python 3.11 or newer, Xbox game data 1.0.2.1 and the following components.

- [VODKA 0.9.0](https://github.com/skuza-oss/vodka)
- [VicePeds](https://github.com/FrosttysBots/VicePeds) + Importer 1.0.4 + Pillow
- [ViceHook](https://github.com/0x000NULL/vicehook) + Custom Characters + [vicerpf-modloader](https://github.com/0x000NULL/vicerpf-modloader)

Confirm that the original characters load first. Use isolated test data, keep backups and allow several GB for the rebuild. Obtain the game and dependencies separately.

## Installation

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

## Removal and upgrades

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

Earlier footage covers the opening scene and F7 transitions on a balcony in a dual-character development build. This standalone package has not been tested in game. Driving, combat, outfit changes and longer sessions may show clipping. Earlier sessions timed out while suspending on window close and the runtime terminated the process. The cause and save behavior remain unverified. Keep a separate copy of your saves.

Free, non-commercial fan project. Retain credits and do not redistribute the model separately. See the [build guide](BUILD.md), [code license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
