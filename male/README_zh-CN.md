# 男管理员替换 Jason · AdminM v1.0.0-beta.2

[English](README.md) · [版本说明](docs/RELEASE.md) · [常见问题](docs/FAQ.md) · [署名](CREDITS.md)

**[下载男版 Core](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/adminm-v1.0.0-beta.2)** · [女版 Core](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/releases/tag/v1.0.0-beta.2) · 免费非商业，仅限离线故事模式。

**存档提示**　关闭窗口时可能挂起超时，运行时随后终止进程。存档完整性未经验证，请使用独立测试存档并保留备份。

保留游戏原声。`\` 切换面罩，选择保存在 `mods/EndminMask.ini`。使用运行时的 F7 第一人称以隐藏头部和面罩。避免同时启用其他第一人称功能。

## 准备

- 测试基线为游戏 1.0.2.1、VODKA Continued 1.1.3、VicePeds Importer 1.0.4（含 Pillow）。先装好 ViceHook、VicePeds、Custom Characters 和 vicerpf-modloader，确认原版角色能正常加载。另需 Python 3.11+、Windows PowerShell 和至少 15 GiB 重建空间。
- 使用独立的 App、独立导入器和测试数据。男管和女管共用 Jason 槽位，切换前须按原包说明恢复原角色、等待重建、切回原版运行时、关闭启动器并卸载旧版。请勿删除安装记录或覆盖安装。
- 请保留 Continued 1.1.3 的 `vodka-continued.exe` 和配套 `shader-replace`。VODKA 0.9.0 请沿用男版 beta.1 和祀 v1.0.2。
- 核对各自发行页的 SHA256SUMS.txt。只解压 AdminM Core，在其根目录打开 PowerShell。将以下路径改为真实路径。**两种模式只选其一。每次先预检，成功后在同一窗口去掉末尾的 `-DryRun` 再执行一次。**

## 单人 · 原版 Lucia

~~~powershell
$app = 'D:\Test\VODKA\App'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-EndminMod.ps1 -Vodka $app -DryRun
~~~

选择 `vodka-endmin.exe` 启动。进 VicePeds 把 Jason 设为 `Endmin.character`，Lucia 保持原版。按提示退出，等重建完成再启动。

## 双角色 · 祀替换 Lucia

另外下载 [祀 v1.0.3 Core](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/releases/tag/v1.0.3)。保留祀 ZIP 原样，**只使用男管包中的双角色安装器**。不要运行祀包里的女版兼容安装器，也不要叠装单人版。

已有 `Si-Core-v1.0.2.zip` 也可直接传给 `-SiZip`。安装器核对整个压缩包的 SHA-256，仅提取相同的 `Si.character`，不会安装旧内核。

~~~powershell
$app = 'D:\Test\VODKA\App'
$si = 'D:\Downloads\Si-Core-v1.0.3.zip'
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Install-Dual.ps1 -Vodka $app -SiZip $si -DryRun
~~~

使用 `vodka-dual.exe`。把 Jason 设为 `Endmin.character`，Lucia 设为 `Si.character`，按提示退出并等待重建完成后再启动。若出现校验失败，请核对 ZIP 版本，不要重压或改名冒充其他角色。

## 卸载和升级

在 VicePeds 恢复所替换的所有主角，退出并等重建结束。切回 `vodka-continued.exe`，关闭游戏、启动器和导入器。原包内仅运行对应模式的一条命令，预检成功后去掉 `-DryRun` 再运行。卸载会保留面罩偏好。

~~~powershell
# 单人
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-EndminMod.ps1 -Vodka $app -DryRun
# 双角色
powershell -NoProfile -ExecutionPolicy Bypass -File .\installer\Uninstall-Dual.ps1 -Vodka $app -DryRun
~~~
