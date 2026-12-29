"""Build the Endministrator Core and Source archives using explicit enumerations only."""
from pathlib import Path
import argparse
import json
import re
import sys
import zipfile

import runtime

ROOT = runtime.ROOT
VERSION = "v1.0.0-beta.2"
sys.path.insert(0, str(ROOT / "installer"))
import manage as m

READMES = ["README.md", "README_zh-CN.md"]
PREVIEWS = ["media/face02.png", "media/dual-adminm.jpg", "media/dual-adminf.jpg"]
DOCS = READMES + PREVIEWS + [
    "BUILD.md",
    "CHANGELOG.md",
    "CREDITS.md",
    "THIRD_PARTY_NOTICES.md",
    "LICENSE",
    "docs/FAQ.md",
    "docs/RELEASE.md",
]
TOOLS = ["installer/" + n for n in [
    "manage.py",
    "patch_importer.py",
    "Install-AdminF.ps1",
    "Uninstall-AdminF.ps1",
    "Verify-Checksums.ps1",
]]


def hashes(files):
    return "".join(m.sha(p) + "  " + n + "\n" for n, p in sorted(files.items()))


def archive(dest, files):
    with zipfile.ZipFile(dest, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as out:
        for name, p in sorted(files.items()):
            if isinstance(p, str):
                out.writestr(name, p)
            else:
                out.write(p, name)
    with zipfile.ZipFile(dest) as f:
        m.need(f.testzip() is None, "ZIP CRC failure")
        for name in READMES:
            refs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", f.read(name).decode("utf-8"))
            for ref in refs:
                if not ref.startswith(("http://", "https://")):
                    m.need(ref in f.namelist() and f.getinfo(ref).file_size > 0, f"{name} references missing or empty image: {ref}")
    print(dest.name, dest.stat().st_size)


def pack(build, model, snapshot, dest):
    expected = json.loads((build / "built.json").read_text("ascii"))
    m.need(set(expected) == set(m.CORE[:3]) and all(m.sha(build / n) == h for n, h in expected.items()), "Rebuild the binaries first")
    m.need(m.sha(model) == m.CHAR_SHA, "Unexpected AdminF.character digest")
    files = json.loads((ROOT / "scripts/runtime-inputs.json").read_text("utf8"))
    for n, h in files.items():
        if n in ("crates/larp-core/src/policy.rs", "crates/larp-gpu/build.rs"):
            m.need(m.sha(snapshot / "vodka" / n) == h, "Snapshot mismatch " + n)
        else:
            m.need(m.sha(snapshot / "vodka" / n) == h and m.sha(build / "vodka" / n) == h, "Source mismatch " + n)
    for dst, src in runtime.OVERLAY.items():
        m.need(m.sha(ROOT / "source" / src) == m.sha(build / "vodka" / dst), "Stale overlay " + src)
    m.need(
        json.loads((snapshot / "adminf-table.json").read_text("ascii"))
        == json.loads(json.dumps(runtime.parse_male((build / "vodka" / runtime.MALE_TABLE).read_bytes()))),
        "male.bin mismatch",
    )
    m.need(
        json.loads((snapshot / "fp-table.json").read_text("ascii"))
        == json.loads(json.dumps(runtime.parse_fp((build / "vodka" / runtime.FP_TABLE).read_bytes()))),
        "fp.bin mismatch",
    )

    core = {n: build / n for n in expected}
    core.update({"AdminF.character": model, **{"importer/" + n: ROOT / "source/endmin-scenes" / n for n in m.PATCH}})
    docs = {n: ROOT / n for n in DOCS + TOOLS}
    src = dict(docs)
    for n in [
        "scripts/runtime.py",
        "scripts/runtime-inputs.json",
        "scripts/release.py",
        "scripts/Make-ReleaseZips.ps1",
        "source/endmin-face/Endmin.cpp",
        "source/endmin-face/HeadCam.cpp",
        "source/endmin-face/indices.h",
        *["source/" + s for s in runtime.OVERLAY.values()],
        *["source/endmin-scenes/" + s for s in m.PATCH],
    ]:
        src[n] = ROOT / n
    for n in files:
        src["snapshot/vodka/" + n] = snapshot / "vodka" / n
    src["snapshot/adminf-table.json"] = snapshot / "adminf-table.json"
    src["snapshot/fp-table.json"] = snapshot / "fp-table.json"

    dest.mkdir(parents=True, exist_ok=False)
    archive(dest / f"AdminF-Source-{VERSION}.zip", src)
    archive(
        dest / f"AdminF-Core-{VERSION}.zip",
        {**docs, **{"payload/core/" + n: p for n, p in core.items()}, "payload/core/core.sha256": hashes(core)},
    )
    (dest / "SHA256SUMS.txt").write_text(hashes({p.name: p for p in dest.glob("*.zip")}), encoding="ascii")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for name in ("build", "model", "snapshot", "dest"):
        p.add_argument(name, type=Path)
    pack(**vars(p.parse_args()))
