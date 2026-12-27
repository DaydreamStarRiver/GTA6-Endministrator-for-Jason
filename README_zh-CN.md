# 女管理员替换 Jason · v1.0.0-beta.1

**单人版**　[English](README.md) · [发布说明](docs/RELEASE.md) · [排错](docs/FAQ.md) · [署名](CREDITS.md)

在《GTA VI》离线故事模式中，以《明日方舟：终末地》的女管理员替换 Jason。保留原版 Lucia 和游戏原声。

**[下载女版单人包](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.1)**　选择 `AdminF-Core-v1.0.0-beta.1.zip` 和 `SHA256SUMS.txt`。编译运行时请另取同版 Source 包，内含对应的源码快照及面部数据表。

![女管理员静息与五元音口型](media/face02.png)

*Face02 开发版实机截帧。测试插件依次触发静息和五元音，展示各口型的形状。单人包尚未实机验证。*

- [cy174 转制的《女管理员 技术测试版模型》](https://www.aplaybox.com/details/model/jEku8mg1zrSn) · 游戏适配由 DaydreamStarRiver 完成。
- 支持定时眨眼、视线跟随、眉眼与嘴角联动。下颌动作控制 A、I、U、E、O 五种口型的混合，无法逐音素同步。
- 调整脸部贴图位置，避开此前出现异常纹路的区域。使用 VODKA 的 F7 第一人称时隐藏头部及部分领口，切回第三人称时延迟恢复，减少头发闪入。

> **兼容边界**　请单独使用一套干净的 App 和 VicePeds Importer。不要与祀、男管理员或双角色包叠装。两个 App 目录也可能共用同一个 Importer。本版没有面罩切换和配音包。

## 准备环境

Windows 10/11 x64、PowerShell、Python 3.11 或更新版本，Xbox 游戏数据 1.0.2.1。需要以下组件。

- [VODKA 0.9.0](https://github.com/skuza-oss/vodka)
- [VicePeds](https://github.com/FrosttysBots/VicePeds) + Importer 1.0.4 + Pillow
- [ViceHook](https://github.com/0x000NULL/vicehook) + Custom Characters + [vicerpf-modloader](https://github.com/0x000NULL/vicerpf-modloader)

先确认原版角色可以正常加载。使用隔离的测试数据，保留独立备份，并为角色重建预留数 GB 空间。安装包不含游戏和上述依赖。

## 安装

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

## 卸载与升级

在 VicePeds 恢复原版 Jason，退出游戏并等待重建结束。将启动器切回 `vodka.exe`，关闭启动器。在本版解压目录重新设置 App 路径并执行预检。

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app -DryRun
~~~

预检通过后在同一窗口卸载。升级前请先卸载旧版。

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-AdminF.ps1 -Vodka $app
~~~

## 已知限制

此前验证的是双角色开发环境中的开场过场及阳台 F7 切换。单人包尚未实机验证，驾驶、战斗、换装和长时间游玩仍可能出现遮挡或穿模。此前测试关闭窗口时出现过挂起超时后进程终止，原因未定位，未验证存档写入。请勿用于唯一存档。

本项目免费、非商业。请保留署名，不单独分发模型。参阅[构建指南](BUILD.md)、[代码许可](LICENSE)和[第三方声明](THIRD_PARTY_NOTICES.md)。
