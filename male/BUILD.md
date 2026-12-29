# AdminM v1.0.0-beta.2 · Native build / 构建

Windows x64, Python 3.11+, Rust 1.100.1 x86_64-pc-windows-gnu with Cargo, MinGW-w64 16.2 and DXC on PATH. Set DXC to the compiler path and use the ViceHook 0.37.0 SDK containing inc/nativecaller.h and lib/ViceHook.lib. Use external build folders. Add --offline for cached Cargo dependencies. The two runtimes use their own pinned VODKA Continued 1.1.3 source trees. Preserve their contents.

从 Source 包根目录执行。准备上述工具，把路径改成实际位置。输出目录请使用不存在的新目录。最后一步使用配套 Core 的 Endmin.character。Source 未包含该角色文件、原始 PMX 或祀角色。双角色里附带的祀表情和视角查找表用于运行时构建。

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\snapshot\vodka\scripts\fetch-ffx.ps1 -Dest D:\Build\ffx
$env:LARP_FFX_DIR = 'D:\Build\ffx'
python -B .\scripts\runtime.py build .\snapshot D:\SDK\ViceHook D:\Build\Solo -j 8
python -B .\dual\scripts\runtime.py build .\dual\snapshot D:\SDK\ViceHook D:\Build\Dual -j 8
python -B .\scripts\assemble.py D:\Build\Solo D:\Build\Dual D:\Core\payload\core\Endmin.character D:\Build\Release
~~~

Run from a fresh Source extraction. Use the matching Core model as the last build input. Source includes the derived lookup tables for the two runtimes, excluding the character files and original PMX. All model-derived assets are subject to their own terms. See [credits](CREDITS.md).
