# 安装排查 / Troubleshooting

**只有外观 / Static face**  
单人应启动 `vodka-endmin.exe`，双角色应启动 `vodka-dual.exe`。核对 `Endmin.asi`、`HeadCam.asi`，双角色还要 `SiFace.asi`。切换面罩时游戏窗口应处于前台，按美式键盘的反斜杠键。  
Launch the matching runtime above, check the matching plugins, focus the game and use the backslash key (VK_OEM_5).

**导入器冲突 / Conflicts**  
两套 App 仍可能共用同一导入器。先用旧版还原并卸载，等待重建锁释放。不要手删 `.endmin-core`、`.si-core` 或 `.dual-core`。若卸载器报告外部改动，请保留备份并核对原安装路径及版本。  
Two App folders can share an Importer. Use the original uninstaller after restoring characters and waiting for the rebuild. Preserve recovery folders. On a file mismatch check the original installation path and package version.

**双人贴图 / Dual atlas**  
重建日志应有 `Dual: moved face tile endmin_face_0_skin (1536, 0)`。仅更换程序不会更新已生成的贴图。  
Look for the line above in the rebuild log. Changing the executable alone does not update built textures.

**校验 / Verification**  
用 PowerShell `Get-FileHash -Algorithm SHA256` 对照当前目录的 SHA256SUMS.txt。解压后执行 `python -I -B .\installer\manage.py verify` 检查单人文件，双人模式用 `python -I -B .\installer\dual\pair.py --si "D:\Downloads\Si-Core-v1.0.2.zip"` 验证合装文件，不提供 App 参数不会安装。  
Compare SHA-256 before extracting. The first Python command checks standalone files. The second verifies the dual payload without installing when no App is provided.
