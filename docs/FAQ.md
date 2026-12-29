# 女版单人排错 / AdminF standalone troubleshooting

[男版 / AdminM](https://github.com/DaydreamStarRiver/GTA6-Endministrator-for-Jason/blob/main/male/docs/FAQ.md) · [双角色 / Dual mode](https://github.com/DaydreamStarRiver/GTA6-Si-for-Lucia/blob/main/docs/DUAL.md)

| 现象 / Symptom | 处理方法 / Action |
| --- | --- |
| Importer busy | 等待 VicePeds 重建结束再试。不要删除锁文件。 / Let the rebuild finish. Keep the lock file. |
| Unsupported or modified | 用旧版卸载器恢复原脚本，核对 Importer 1.0.4。勿强行覆盖。 / Restore the previous installation and check the Importer build. Never force an overwrite. |
| 脸部静止 / Static face | 检查 `vodka-AdminF.exe` 和 `mods/Endmin.asi`。还原两位主角后仅为 Jason 重建 AdminF。 / Verify the runtime and plugin, restore both originals, then rebuild AdminF for Jason only. |
| 第一人称遮挡 / Obstructed view | 确认 `HeadCam.asi` 已加载，仅使用 F7。 / Confirm that HeadCam is loaded and use only VODKA F7. |
| Externally changed | 先保留 `.endmin-core` 备份，核对报错文件。 / Keep the backup and identify which file changed before retrying. |

[中文指南](../README_zh-CN.md) · [English guide](../README.md)
