"""Verify the supplied Si v1.0.2 or v1.0.3 Core ZIP, then extract only its pinned character."""
import argparse
from contextlib import contextmanager
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import manage


SI_ARCHIVES = frozenset({
    "5df662298009232a8029c627e1e440e6ca3b0b60748af4a5d128f4ad5eeab812",  # v1.0.2
    "cf61b7c53c6c18ff608429b77c641fe4932d7d71098f0edf9d3178a8d4f9e697",  # v1.0.3
})


def extract_model(archive, name, dest):
    member = "payload/core/" + name
    with zipfile.ZipFile(archive) as z:
        entries = [i for i in z.infolist() if i.filename == member]
        manage.need(len(entries) == 1, "Missing or duplicate " + member)
        info = entries[0]
        manage.need(0 < info.file_size <= 64 * 1024**2, "Invalid character size")
        with z.open(info) as src, dest.open("xb") as out:
            shutil.copyfileobj(src, out)
        manage.need(dest.stat().st_size == info.file_size, "Incomplete " + member)


@contextmanager
def assemble(si):
    source = HERE.parents[1] / "payload/dual"
    male = HERE.parents[1] / "payload/core/Endmin.character"
    manage.need(manage.sha(manage.plain(male)) == "43b32309b47ce9166a7c2bcb15b07f6811a92ed1804ada5c75c8f932c0f84327", "Wrong Endmin.character")
    manage.need(manage.sha(manage.plain(si)) in SI_ARCHIVES, "Expected the original Si Core ZIP from v1.0.3 or v1.0.2")
    manage.need(shutil.disk_usage(tempfile.gettempdir()).free > 256 * 1024**2, "Free 256 MiB in TEMP first")
    with tempfile.TemporaryDirectory(prefix="dual-import-") as tmp:
        core = Path(tmp) / "core"
        (core / "importer").mkdir(parents=True)
        for name in [*manage.CORE, "core.sha256"]:
            if name == "Si.character":
                extract_model(si, name, core / name)
            elif name == "Endmin.character":
                shutil.copyfile(male, core / name)
            else:
                shutil.copyfile(source / name, core / name)
        manage.verify(core)
        yield core


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--si", type=Path, required=True)
    p.add_argument("--app", type=Path)
    p.add_argument("--dry", action="store_true")
    args = p.parse_args()
    with assemble(args.si) as core:
        print("Both model hashes and dual payload verified.", flush=True)
        if args.app:
            cmd = [sys.executable, "-I", "-B", str(HERE / "manage.py"),
                   "install", "--app", str(args.app), "--payload", str(core.parent)]
            return subprocess.call(cmd + (["--dry"] if args.dry else []))
        print("No App supplied. Verification only.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, zipfile.BadZipFile) as exc:
        sys.exit("Dual import: " + str(exc))
