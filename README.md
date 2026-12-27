# Endministrator for Jason · Male and female editions

[简体中文](README_zh-CN.md) · [Male setup and removal](male/README.md) · [Male release notes](male/docs/RELEASE.md) · [Female release notes](docs/RELEASE.md) · [Credits](CREDITS.md)

Choose one Endministrator from *Arknights: Endfield* to replace Jason in *GTA VI* offline story mode. Both editions keep the original audio and support gaze, blinks, five vowel shapes and F7 first-person view. Keep stock Lucia or replace her with [Si v1.0.2](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.2).

| Core download | Appearance and F7 | Standalone | With Si v1.0.2 |
| --- | --- | --- | --- |
| [Male · AdminM](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/adminm-v1.0.0-beta.1) | Press `\` to toggle the mask. The choice persists. F7 hides the head and mask. | `Install-EndminMod.ps1` → `vodka-endmin.exe` | **Extract only AdminM**. Pass the Si ZIP to AdminM with `-SiZip`. |
| [Female · AdminF](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1) | Technical test model without a mask toggle. F7 hides the head and part of the collar. | `Install-AdminF.ps1` → `vodka-AdminF.exe` | **Extract only Si**. Pass the AdminF ZIP to Si with `-AdminZip`. |

Both editions use v1.0.0-beta.1. Check the filename prefix and verify each download against its release’s `SHA256SUMS.txt`. Players need Core only. Developers can also download the corresponding Source archive.

> **Choose one combination at a time.** Both editions occupy Jason’s slot. Never stack standalone packages. Use a dedicated App and VicePeds Importer. Separate Apps can share one Importer. Before switching, restore every replaced character, exit and wait for the rebuild. Switch to `vodka.exe`, close the launcher and uninstall using the previous package.

## Requirements

Windows 10/11 x64, PowerShell, Python 3.11 or newer, Xbox game data 1.0.2.1 and the following components.

- [VODKA 0.9.0](https://github.com/skuza-oss/vodka)
- [VicePeds](https://github.com/FrosttysBots/VicePeds) + Importer 1.0.4 + Pillow
- [ViceHook](https://github.com/0x000NULL/vicehook) + Custom Characters + [vicerpf-modloader](https://github.com/0x000NULL/vicerpf-modloader)

Confirm that the original characters load first. Use isolated test data, keep backups and allow at least 15 GiB for the rebuild. Obtain the game and dependencies separately.

## Male Endministrator · Standalone or with Si

Extract `AdminM-Core-v1.0.0-beta.1.zip` and open PowerShell there. Dual mode requires the unmodified `Si-Core-v1.0.2.zip`. Edit the paths and **choose one installation command**. After a successful preflight repeat that command without `-DryRun`.

~~~powershell
$app = 'D:\Test\VODKA\App'
# Standalone
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-EndminMod.ps1 -Vodka $app -DryRun
# Male Endministrator and Si
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-Dual.ps1 -Vodka $app -SiZip 'D:\Downloads\Si-Core-v1.0.2.zip' -DryRun
~~~

Launch `vodka-endmin.exe` for standalone or `vodka-dual.exe` for dual mode. In VicePeds assign `Endmin.character` to Jason. Leave Lucia unchanged or select `Si.character` in dual mode. Exit as prompted, wait for rebuilding and restart. For dual removal use `Uninstall-Dual.ps1` **from AdminM**. [Full instructions](male/README.md)

The original male PMX was sourced online. Some third-party textures come from Hypergryph. The character is from *Arknights: Endfield* by Hypergryph and was adapted by DaydreamStarRiver. This is a free, non-commercial mod. Please do not distribute the model separately. [Male credits](male/CREDITS.md)

**Male test coverage**　Both modes were tested in the opening scene, including gaze and mouth motion. Mask switching, persistence, F7 transitions as the male Endministrator and rollback were verified. All four final runs timed out during suspension on window close. The runtime then ended the process. Save integrity is unverified. Keep independent backups.

## Female Endministrator · Technical test model

![Female Endministrator at rest and in five vowel poses](media/face02.png)

*In-game captures from the Face02 development build. A test plugin triggered each pose individually. The standalone package still awaits in-game testing.*

- [Technical test model converted to PMX by cy174](https://www.aplaybox.com/details/model/jEku8mg1zrSn) · Game adaptation by DaydreamStarRiver.
- Timed blinks and gaze tracking combine with eyelid, brow and lip movement. Jaw motion blends five vowel shapes (A, I, U, E, O). Individual speech sounds may differ.
- The revised layout moves the face away from the texture area affected by streaks. In VODKA’s F7 view, the mod hides the head and parts of the collar. A short delay helps keep hair out of view when switching back.

### Female dual installation with Si

1. Get [AdminF Core](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1) and [Si v1.0.2 Core](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.2). Check each against its own release’s `SHA256SUMS.txt`. **Extract only Si Core** and keep `AdminF-Core-v1.0.0-beta.1.zip` intact.
2. If you already use a standalone mod, restore the original character in VicePeds, exit and wait for the rebuild. Switch back to `vodka.exe`, close the launcher and run the old uninstaller.
3. In the extracted Si folder, follow the [dual guide](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/blob/v1.0.2/docs/DUAL.md) to point `installer/Install-Dual.ps1` at the AdminF ZIP using `-AdminZip`. Run with `-DryRun` first. Skip both `Install-AdminF.ps1` and `Install-SiMod.ps1`.
4. Start `vodka-dual.exe`. Assign `AdminF.character` to Jason and `Si.character` to Lucia, exit as prompted, wait for rebuilding to finish and restart.

To remove dual mode, restore both original characters, wait for the rebuild, switch back to `vodka.exe` and close the launcher. Use `Uninstall-Dual.ps1` in the Si package. The standalone AdminF archive and its uninstaller remain unchanged.

### Female standalone installation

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

### Female standalone removal and upgrades

Restore Jason in VicePeds. Exit and wait for the rebuild. Switch back to `vodka.exe` and close the launcher. In the extracted folder for this version, set the App path again and run the preflight.

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app -DryRun
~~~

After the preflight passes, uninstall in the same window. Remove the old release before upgrading.

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app
~~~

### Female test coverage and limitations

Si v1.0.2 dual mode was tested in the opening scene and during F7 transitions with the Endministrator on a balcony. This standalone package has not been tested in game. Driving, combat, outfit changes and longer sessions may show clipping. Earlier sessions timed out while suspending on window close and the runtime terminated the process. The cause and save behavior remain unverified. Keep a separate copy of your saves.

Free, non-commercial fan project. Retain credits and do not redistribute the model separately. See the [build guide](BUILD.md), [code license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
