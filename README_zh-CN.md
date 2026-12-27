# 管理员替换 Jason · 男版与女版

[English](README.md) · [男版安装与卸载](male/README_zh-CN.md) · [男版发行说明](male/docs/RELEASE.md) · [女版发行说明](docs/RELEASE.md) · [素材署名](CREDITS.md)

在《GTA VI》离线故事模式中选择一位《明日方舟：终末地》管理员替换 Jason。两版都保留游戏原声，支持视线、眨眼、五元音口型及 F7 第一人称。单人模式保留原版 Lucia，双角色模式由[祀 v1.0.2](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.2) 替换 Lucia。

| 选择 Core 包 | 外观和第一人称 | 单人模式 | 与祀 v1.0.2 同场 |
| --- | --- | --- | --- |
| [男管理员 AdminM](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/adminm-v1.0.0-beta.1) | 反斜杠键 `\` 摘戴面罩，重启记忆。F7 隐藏头部和面罩 | `Install-EndminMod.ps1` → `vodka-endmin.exe` | **只解压男版**，在男版中用 `-SiZip` 指定祀 ZIP |
| [女管理员 AdminF](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1) | 技术测试版外观，无面罩开关。F7 隐藏头部及部分领口 | `Install-AdminF.ps1` → `vodka-AdminF.exe` | **只解压祀**，在祀包中用 `-AdminZip` 指定女版 ZIP |

两包都标为 v1.0.0-beta.1，下载时认准文件名前缀。玩家只需 Core，开发者另取对应的 Source。按各自发行页的 `SHA256SUMS.txt` 校验文件。

> **同一时间只能装一种组合。** 男女管理员占用同一个 Jason 槽位，不能同时使用。不要叠装单人包。请使用独立 App 和独立 VicePeds Importer，不同 App 也可能共用导入脚本。切换前先在 VicePeds 恢复所有被替换的主角，退出并等重建结束。切回 `vodka.exe`，关闭启动器，用原安装包卸载。

## 准备环境

Windows 10/11 x64、PowerShell、Python 3.11 或更新版本，Xbox 游戏数据 1.0.2.1。需要以下组件。

- [VODKA 0.9.0](https://github.com/skuza-oss/vodka)
- [VicePeds](https://github.com/FrosttysBots/VicePeds) + Importer 1.0.4 + Pillow
- [ViceHook](https://github.com/0x000NULL/vicehook) + Custom Characters + [vicerpf-modloader](https://github.com/0x000NULL/vicerpf-modloader)

先确认原版角色可以正常加载。使用隔离的测试数据，保留独立备份，并为角色重建预留至少 15 GiB 空间。安装包不含游戏和上述依赖。

## 男管理员 · 单人或与祀同场

解压 `AdminM-Core-v1.0.0-beta.1.zip`，在解压目录打开 PowerShell。双角色模式需要未修改的 `Si-Core-v1.0.2.zip`。**只选下面一条安装命令**，改好路径，预检通过后去掉 `-DryRun` 再执行该命令。

~~~powershell
$app = 'D:\Test\VODKA\App'
# 单人
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-EndminMod.ps1 -Vodka $app -DryRun
# 男管理员与祀
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-Dual.ps1 -Vodka $app -SiZip 'D:\Downloads\Si-Core-v1.0.2.zip' -DryRun
~~~

单人启动 `vodka-endmin.exe`，双角色启动 `vodka-dual.exe`。在 VicePeds 将 Jason 设为 `Endmin.character`，Lucia 保持原版或在双角色模式下设为 `Si.character`。按提示退出，等重建完成后重启。双角色卸载用**男版包内**的 `Uninstall-Dual.ps1`。[完整步骤](male/README_zh-CN.md)

男管原始 PMX 来源于互联网。部分第三方贴图来源于鹰角网络。角色出自鹰角网络《明日方舟：终末地》，由 DaydreamStarRiver 适配。免费非商业，请勿单独分发模型。[男版署名](male/CREDITS.md)

**男版测试范围**　单人和双角色均已验证开场、视线口型、面罩开关及记忆、男管 F7 往返和卸载还原。四轮关闭窗口时均出现挂起超时，随后运行时终止进程。存档完整性尚未验证，请保留独立备份。

## 女管理员 · 技术测试版外观

![女管理员静息与五元音口型](media/face02.png)

*Face02 开发版实机截帧。测试插件依次触发静息和五元音，展示各口型的形状。单人包尚未实机验证。*

- [cy174 转制的《女管理员 技术测试版模型》](https://www.aplaybox.com/details/model/jEku8mg1zrSn) · 游戏适配由 DaydreamStarRiver 完成。
- 支持定时眨眼、视线跟随、眉眼与嘴角联动。下颌动作控制 A、I、U、E、O 五种口型的混合，无法逐音素同步。
- 调整脸部贴图位置，避开此前出现异常纹路的区域。使用 VODKA 的 F7 第一人称时隐藏头部及部分领口，切回第三人称时延迟恢复，减少头发闪入。

### 女版双角色安装 · 女管理员与祀

1. 下载[本仓库女版 Core](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1) 和[祀 v1.0.2 Core](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.2)。按各自发行页的 `SHA256SUMS.txt` 校验。**只解压祀的 ZIP**，保留 `AdminF-Core-v1.0.0-beta.1.zip` 原文件。
2. 如已安装单人版，先在 VicePeds 恢复原版角色，退出并等待重建完成。切回 `vodka.exe`，关闭启动器，用旧版卸载脚本还原。
3. 在祀的解压目录中，按[双角色指南](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/blob/v1.0.2/docs/DUAL.md)用 `installer/Install-Dual.ps1` 通过 `-AdminZip` 指定女版 ZIP。先用 `-DryRun` 预检，通过后再正式安装。无需运行 `Install-AdminF.ps1` 或 `Install-SiMod.ps1`。
4. 使用 `vodka-dual.exe` 启动。将 Jason 设为 `AdminF.character`、Lucia 设为 `Si.character`，按提示退出，等待重建结束再启动。

卸载双角色模式时，先恢复两位主角并等待重建，切回 `vodka.exe`，关闭启动器，然后用祀包里的 `Uninstall-Dual.ps1`。女版单人包及其卸载器保持原样。

### 女版单人安装 · 只替换 Jason

1. 在下载目录打开 PowerShell，核对下面两行输出中的文件名和 SHA-256。校验一致后，将 Core 解压到空目录。Source 只供开发使用。

~~~powershell
Get-FileHash .\AdminF-Core-v1.0.0-beta.1.zip -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
~~~

2. 关闭游戏、启动器和角色工具。在解压目录打开 PowerShell。将示例路径换成包含原版 `vodka.exe` 和 `mods` 的 App 目录，先预检。

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Verify-Checksums.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-AdminF.ps1 -Vodka $app -DryRun
~~~

3. 确认校验通过且预检显示 `Dry run OK. No writes.`，再在同一窗口安装。

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-AdminF.ps1 -Vodka $app
~~~

4. 在启动器选择 `vodka-AdminF.exe`。进入 VicePeds，将 Jason 设为 `AdminF.character`，Lucia 保持原版。按提示退出，等重建完成，再启动游戏。第一人称只启用 VODKA 的 F7。
5. 安装器在 `.endmin-core` 保存状态和三个原始脚本，另加两份剧情服装文件。保留该目录及本版卸载器。不要手动清空 `mods/rpf`。

### 女版单人卸载与升级

在 VicePeds 恢复原版 Jason，退出游戏并等待重建结束。将启动器切回 `vodka.exe`，关闭启动器。在本版解压目录重新设置 App 路径并执行预检。

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app -DryRun
~~~

预检通过后在同一窗口卸载。升级前请先卸载旧版。

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app
~~~

### 女版已知限制

祀 v1.0.2 双角色模式已在开场过场和女管理员阳台 F7 切换中验证。单人包尚未实机验证，驾驶、战斗、换装和长时间游玩仍可能出现遮挡或穿模。此前测试关闭窗口时出现过挂起超时后进程终止，原因未定位，未验证存档写入。请勿用于唯一存档。

本项目免费、非商业。请保留署名，不单独分发模型。参阅[构建指南](BUILD.md)、[代码许可](LICENSE)和[第三方声明](THIRD_PARTY_NOTICES.md)。
