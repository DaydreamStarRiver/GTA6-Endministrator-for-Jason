"""Exact known upstream VicePeds Importer 1.0.4 files only.

Computes replacement bytes in memory without modifying the Importer directory.
"""
from pathlib import Path
import hashlib

BASES = {
    "atlas.py": ["c0d6fd5fcfaeaddf5dd9863a88962ead39a37f13eb857c011578451900e0e7d7"],
    "build.py": ["c8407507fbd5378f85d9bb6c868e8344e83b4099e8ff1fc3fd3b40c0655ab31a"],
    "install.py": [
        "507e5b72388d9ef994a3f375c2bfee25083e0751d77d18cbe6cda67ecba7ecd3",
        "2f566d8d8d290fed47afe0f92e5aa3e5c88979208d01bda408b1e82b5458a08c",
    ],
}


def replace(s, a, b):
    if s.count(a) != 1:
        raise ValueError("unexpected VicePeds source: " + a)
    return s.replace(a, b)


def plan(zdd, src):
    out = {}
    for name, allowed in BASES.items():
        data = (zdd / name).read_text(encoding="utf-8-sig")
        digest = hashlib.sha256(data.encode()).hexdigest()
        if digest not in allowed:
            raise ValueError("Unsupported or modified VicePeds file: " + name + " " + digest)
        if name == "install.py":
            data = replace(
                data,
                '("vodka.exe", "game_scarlett_master.exe")',
                '("vodka.exe", "vodka-continued.exe", "vodka-AdminF.exe", "game_scarlett_master.exe")',
            )
        else:
            data = (src / name).read_text("utf8")
        out[name] = data.encode()
    for name in ("endmin_scenes.py", "jason_rules.json"):
        out[name] = (src / name).read_bytes()
    for name, b in out.items():
        if name.endswith(".py"):
            compile(b, name, "exec")
    return out
