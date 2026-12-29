# Endministrator for Jason · Male and female editions

[简体中文](README_zh-CN.md) · [Male setup and removal](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/blob/adminm-v1.0.0-beta.2/male/README.md) · [Male release notes](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/blob/adminm-v1.0.0-beta.2/male/docs/RELEASE.md) · [Female release notes](docs/RELEASE.md) · [Credits](CREDITS.md)

Choose one Endministrator from *Arknights: Endfield* to replace Jason in *GTA VI* offline story mode. Both editions keep the original audio and support gaze, blinks, five vowel shapes and F7 first-person view.

| Male Endministrator with Si | Female Endministrator with Si |
| :---: | :---: |
| ![Male Endministrator and Si in the opening scene](media/dual-adminm.jpg) | ![Female Endministrator and Si in the opening scene](media/dual-adminf.jpg) |

*Opening scene captured on the DualRC01 development build with VODKA 0.9.0.* Press `\` to toggle the male mask. The setting persists. The female technical test model has no mask toggle. F7 hides the head and either the mask or part of the collar in first person.

## Downloads for VODKA Continued 1.1.3

[Si v1.0.3](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.3) · [Male Endministrator · AdminM beta.2](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/adminm-v1.0.0-beta.2) · [Female Endministrator · AdminF beta.2](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.2)

Choose one row and download the **Core** archives it lists. Extract only the first package. Use the script in its `installer` folder and leave the second ZIP intact for dual mode.

| Characters | Extract | Keep zipped | Script and option | Launch |
| --- | --- | --- | --- | --- |
| Si | [Si](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.3) | — | `Install-SiMod.ps1 -CoreOnly` | `vodka-si.exe` |
| Male Endministrator | [AdminM](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/adminm-v1.0.0-beta.2) | — | `Install-EndminMod.ps1` | `vodka-endmin.exe` |
| Female Endministrator | [AdminF](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.2) | — | `Install-AdminF.ps1` | `vodka-AdminF.exe` |
| Si + male | **[AdminM](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/adminm-v1.0.0-beta.2)** | [Si](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.3) | `Install-Dual.ps1 -SiZip` | `vodka-dual.exe` |
| Si + female | **[Si](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.3)** | [AdminF](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.2) | `Install-Dual.ps1 -AdminZip` | `vodka-dual.exe` |

[Dual setup and removal](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/blob/main/docs/DUAL.md) · [Si only](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/blob/main/README.md)

The two `Install-Dual.ps1` scripts take different arguments. Follow the guide for paths and run `-DryRun` first. Both Endministrators use Jason’s slot, so choose only one.

For **VODKA 0.9.0** use [AdminM beta.1](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/adminm-v1.0.0-beta.1) or [AdminF beta.1](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1) with Si v1.0.2. Check each Core ZIP against the `SHA256SUMS.txt` from its release.

> **Choose one combination at a time.** Never stack standalone packages. Use a dedicated App and VicePeds Importer. Separate Apps can share one Importer. Before switching, restore every replaced character, exit and wait for the rebuild. Switch to the stock runtime, close the launcher and uninstall using the previous package.

## Requirements

Windows 10/11 x64, PowerShell, Python 3.11 or newer, Xbox game data 1.0.2.1 and the following components.

- [VODKA Continued 1.1.3](https://codefloe.com/ClemEsBot1/vodka-continued/releases/tag/vodka-continued-1.1.3) · Both editions require the matching `shader-replace` folder.
- [VicePeds](https://github.com/FrosttysBots/VicePeds) + Importer 1.0.4 + Pillow
- [ViceHook](https://github.com/0x000NULL/vicehook) + Custom Characters + [vicerpf-modloader](https://github.com/0x000NULL/vicerpf-modloader)

Confirm that the original characters load first. Use isolated test data, keep backups and allow at least 15 GiB for the rebuild. Obtain the game and dependencies separately.

## Male Endministrator · Standalone or with Si

Extract `AdminM-Core-v1.0.0-beta.2.zip` and open PowerShell there. This example uses the original `Si-Core-v1.0.3.zip`. The v1.0.2 ZIP is also accepted. Edit the paths and **choose one installation command**. After a successful preflight repeat that command without `-DryRun`.

~~~powershell
$app = 'D:\Test\VODKA\App'
# Standalone
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-EndminMod.ps1 -Vodka $app -DryRun
# Male Endministrator and Si
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-Dual.ps1 -Vodka $app -SiZip 'D:\Downloads\Si-Core-v1.0.3.zip' -DryRun
~~~

Launch `vodka-endmin.exe` for standalone or `vodka-dual.exe` for dual mode. In VicePeds assign `Endmin.character` to Jason. Leave Lucia unchanged or select `Si.character` in dual mode. Exit as prompted, wait for rebuilding and restart. For dual removal use `Uninstall-Dual.ps1` **from AdminM**. [Full instructions](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/blob/adminm-v1.0.0-beta.2/male/README.md)

The original male PMX was sourced online. Some third-party textures come from Hypergryph. The character is from *Arknights: Endfield* by Hypergryph and was adapted by DaydreamStarRiver. This is a free, non-commercial mod. Please do not distribute the model separately. [Male credits](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/blob/adminm-v1.0.0-beta.2/male/CREDITS.md)

**Male test coverage**　Opening facial animation and uninstall were tested in both modes. Mask and first-person transitions were checked offline on the mesh buffers. Closing the window can time out during suspension. Save integrity is unverified. Use separate test saves.

## Female Endministrator · Technical test model

![Female Endministrator at rest and in five vowel poses](media/face02.png)

*In-game captures from the Face02 development build. A test plugin triggered each pose individually.*

- [Technical test model converted to PMX by cy174](https://www.aplaybox.com/details/model/jEku8mg1zrSn) · Game adaptation by DaydreamStarRiver.
- Timed blinks and gaze tracking combine with eyelid, brow and lip movement. Jaw motion blends five vowel shapes (A, I, U, E, O). Individual speech sounds may differ.
- The revised layout moves the face away from the texture area affected by streaks. In VODKA’s F7 view, the mod hides the head and parts of the collar. A short delay helps keep hair out of view when switching back.

### Female dual installation with Si

1. Get [AdminF Core](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.2) and [Si v1.0.3 Core](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.3). Check each against its own release’s `SHA256SUMS.txt`. **Extract only Si Core** and keep `AdminF-Core-v1.0.0-beta.2.zip` intact.
2. If you already use a standalone mod, restore the original character in VicePeds, exit and wait for the rebuild. Select the previous stock runtime, close the launcher and run the old uninstaller.
3. In the extracted Si folder, follow the [dual guide](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/blob/main/docs/DUAL.md) to point `installer/Install-Dual.ps1` at the AdminF ZIP using `-AdminZip`. Run with `-DryRun` first. Skip both `Install-AdminF.ps1` and `Install-SiMod.ps1`.
4. Start `vodka-dual.exe`. Assign `AdminF.character` to Jason and `Si.character` to Lucia, exit as prompted, wait for rebuilding to finish and restart.

To remove dual mode, restore both original characters, wait for the rebuild, switch back to `vodka-continued.exe` and close the launcher. Use `Uninstall-Dual.ps1` in the Si package. The standalone AdminF archive and its uninstaller remain unchanged.

### Female standalone installation

1. In PowerShell, compare the Core filename and SHA-256 against the checksum list. Extract Core into an empty folder if they match. Source is for developers.

~~~powershell
Get-FileHash .\AdminF-Core-v1.0.0-beta.2.zip -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
~~~

2. Close the game, launcher and character tools. Open PowerShell in the extracted folder. Set the sample path to the App folder containing the original `vodka-continued.exe` and `mods`, then run the preflight.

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

Restore Jason in VicePeds. Exit and wait for the rebuild. Switch back to `vodka-continued.exe` and close the launcher. In the extracted folder for this version, set the App path again and run the preflight.

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app -DryRun
~~~

After the preflight passes, uninstall in the same window. Remove the old release before upgrading.

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app
~~~

### Female test coverage and limitations

Opening checks cover character loading, blinking and mouth motion. Driving, combat and outfit changes may still show clipping. The runtime has timed out during suspension on window close. Save writes remain unverified. Use separate saves.

Free, non-commercial fan project. Retain credits and do not redistribute the model separately. See the [build guide](BUILD.md), [code license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
