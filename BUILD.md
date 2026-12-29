# 从源码构建 / Build from source

使用 `AdminF-Source-v1.0.0-beta.2.zip`。Windows x64 上准备 Python 3.11+、Rust GNU、Cargo、MinGW-w64 G++、DXC 和 ViceHook SDK。把工具加入 PATH，并将 DXC 指向 dxc.exe。输出目录必须尚不存在。

Use the matching Source archive on Windows x64. Put Python 3.11+, Rust targeting x86_64-pc-windows-gnu, Cargo, MinGW-w64 G++ and DXC on PATH. Set DXC to the shader compiler executable. Supply the ViceHook SDK with inc/nativecaller.h and lib/ViceHook.lib. Use fresh output directories.

本版使用 Continued 1.1.3 与 ViceHook SDK 0.37.0。先获取固定版本的 FidelityFX 文件，脚本会校验 SHA-256。

The reference build uses Continued 1.1.3 and ViceHook SDK 0.37.0. Fetch the pinned FidelityFX inputs before running the build. The script checks each file's SHA-256.

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\snapshot\vodka\scripts\fetch-ffx.ps1 -Dest D:\Build\ffx
$env:LARP_FFX_DIR = 'D:\Build\ffx'
~~~

~~~powershell
python -B .\scripts\runtime.py build .\snapshot D:\SDK\ViceHook D:\Build\AdminF -j 8
python -B .\scripts\release.py D:\Build\AdminF D:\Core\payload\core\AdminF.character .\snapshot D:\Build\AdminF-Zips
~~~

有依赖缓存时首行可追加 `--offline`。第二行使用同版本 Core 包中的角色文件，重新生成 Core、Source 和校验清单。构建脚本沿用内部 Jason 槽位文件名 `male.rs` 和 `male.bin`，输入来自女版 `adminf-table.json`，相机使用 `fp-table.json`。不能换用男版表格。模型和原游戏不参与运行时编译。

Append `--offline` to the first command if Cargo dependencies are cached. The second command repacks both ZIPs and checksums with the character from the matching Core. The Jason slot keeps the internal names `male.rs` and `male.bin`. Its four face streams come from `adminf-table.json` and the four first-person profiles from `fp-table.json`. Keep both paired with the exact female model. Recompiling the runtime requires neither the model nor a game installation.
