男管理员替换 Jason，适配 **VODKA Continued 1.1.3**。本次更新了单人和双角色运行时、安装器及导入器的进程检测。沿用 beta.1 的模型和表情，保留游戏原声。按 `\` 摘戴面罩，重启后记住选择。

[中文安装与卸载](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/blob/adminm-v1.0.0-beta.2/male/README_zh-CN.md) · [English guide](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/blob/adminm-v1.0.0-beta.2/male/README.md) · [素材署名 / Credits](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/blob/adminm-v1.0.0-beta.2/male/CREDITS.md) · [女版 / AdminF](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.2)

### 安装

下载并解压 `AdminM-Core-v1.0.0-beta.2.zip`。升级前先用原包还原角色、完成重建并卸载。保留 Continued 1.1.3 配套的 `shader-replace`。

- **男管理员 + 原版 Lucia**　运行 `Install-EndminMod.ps1`，使用 `vodka-endmin.exe` 启动。
- **男管理员 + 祀**　另下 [祀 v1.0.3 Core](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.3)，保持 ZIP 原样。在男版包内运行 `Install-Dual.ps1`，用 `-SiZip` 指定祀 ZIP，使用 `vodka-dual.exe` 启动。也支持原版 `Si-Core-v1.0.2.zip`。两种模式只选其一。

关窗可能出现挂起超时，存档完整性未经验证。请使用独立测试存档。双角色共用图集，部分贴图精度可能降低。

### English

AdminM replaces Jason on **VODKA Continued 1.1.3**. Both runtimes, the installers and Importer process checks have been updated. The beta.1 model, facial animation and original game audio are unchanged. Press `\` to toggle the mask. The setting persists.

Restore stock characters, finish rebuilding and uninstall with the previous package before upgrading. Keep the matching `shader-replace` folder. Extract only `AdminM-Core-v1.0.0-beta.2.zip` and choose one mode.

- **Stock Lucia**　Use `Install-EndminMod.ps1` and launch `vodka-endmin.exe`.
- **With Si**　Pass the untouched [Si v1.0.3 Core ZIP](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.3) to AdminM’s `Install-Dual.ps1` with `-SiZip` and launch `vodka-dual.exe`. The original v1.0.2 Si Core ZIP also works.

Closing the window may trigger a suspend timeout. Save integrity is unverified. Use separate test saves. The shared atlas may reduce texture detail in dual mode.

`AdminM-Source-v1.0.0-beta.2.zip` contains the corresponding sources and build instructions. Verify both archives against `SHA256SUMS.txt`.
