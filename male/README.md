# Male Endministrator for Jason · AdminM v1.0.0-beta.1

[简体中文](README_zh-CN.md) · [Release notes](docs/RELEASE.md) · [FAQ](docs/FAQ.md) · [Credits](CREDITS.md)

**[Download AdminM Core](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/adminm-v1.0.0-beta.1)** · [Female version](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1) · Free, non-commercial mod for offline story mode.

**Testing note**　In all four final runs, closing the window triggered a suspend timeout and the runtime ended the process. Save integrity is unverified. Keep separate backups.

Keeps the original game audio. Press `\` to toggle the mask. Your preference is stored in `mods/EndminMask.ini`. Use the runtime's F7 first-person mode to hide the head and mask. Avoid simultaneous camera overrides.

## Before installing

- Test baseline: game 1.0.2.1, VODKA 0.9.0, VicePeds Importer 1.0.4 with Pillow. Confirm stock characters load with ViceHook, VicePeds, Custom Characters and vicerpf-modloader. Have Python 3.11+, Windows PowerShell and at least 15 GiB free for rebuilding.
- Use independent App, Importer and test data folders. Both Endministrators occupy Jason's slot. Before switching, restore stock characters, wait for the rebuild, switch to `vodka.exe`, close the launcher and uninstall using the old package. Keep all backup records intact.
- Check each download against its own SHA256SUMS.txt. Extract only AdminM Core. Open PowerShell in its root and edit the paths. **Choose one mode. Run the preflight first. Only after it succeeds, run the same command again without `-DryRun`.**

## Standalone with stock Lucia

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-EndminMod.ps1 -Vodka $app -DryRun
~~~

Start `vodka-endmin.exe`. In VicePeds set Jason to `Endmin.character` and leave Lucia unchanged. Exit as prompted, wait for the rebuild, then restart.

## Dual with Si as Lucia

Get [Si v1.0.2 Core](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.2) and keep its ZIP intact. Use only the dual installer from AdminM. The dual installer in Si is for the female variant. Never stack standalone installations.

~~~powershell
$app = 'D:\Test\VODKA\App'
$si = 'D:\Downloads\Si-Core-v1.0.2.zip'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-Dual.ps1 -Vodka $app -SiZip $si -DryRun
~~~

Start `vodka-dual.exe`. Assign `Endmin.character` to Jason and `Si.character` to Lucia. Exit as prompted, wait for rebuilding and restart. If verification fails, check the exact release and avoid repacked ZIPs.

## Removal or upgrade

Restore every replaced character in VicePeds, exit and wait for the rebuild. Switch back to `vodka.exe` and close the game, launcher and Importer. Run only the line for your mode. After a successful preflight repeat without `-DryRun`. Mask preferences are retained.

~~~powershell
# Standalone
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-EndminMod.ps1 -Vodka $app -DryRun
# Dual
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-Dual.ps1 -Vodka $app -DryRun
~~~
