"""Embed the tagged Endministrator GLB (locked face + toggleable mask) into Endmin.character."""
import hashlib
import json
import struct
import sys
from pathlib import Path

BASE_CHAR_SHA = "4b33282629662f52c50cc9f0fa3373bcbb8f098b15e8aa14695762f3da2638a6"
MASK_GLB_SHA = "84f223005ac8874a7fdc6e9eab172a6b99934a4e25c6ba4af48606bb630d3d51"


def digest(b):
    return hashlib.sha256(b).hexdigest()


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def tag_glb(glb):
    require(digest(glb) == MASK_GLB_SHA, "EndminMask.glb input mismatch")
    n = struct.unpack_from("<I", glb, 12)[0]
    doc = json.loads(glb[20 : 20 + n])
    data = glb[28 + n :]
    doc.setdefault("asset", {}).setdefault("extras", {})["EndminFace"] = "v1"

    tagged_face = 0
    tagged_mask = 0
    for node in doc["nodes"]:
        m = node.get("mesh")
        if m is None:
            continue
        if m == 0:
            node["name"] = "endmin_face_0_skin"
            tagged_face += 1
        elif 1 <= m <= 6:
            node["name"] = f"endmin_face_{m}"
            tagged_face += 1
        elif m == 10:
            node["name"] = "endmin_mask"
            tagged_mask += 1
    require(tagged_face == 7 and tagged_mask == 1, f"unexpected mesh tags ({tagged_face}, {tagged_mask})")

    js = json.dumps(doc, separators=(",", ":")).encode("utf8")
    js += b" " * (-len(js) % 4)
    return (
        struct.pack("<4sIII4s", b"glTF", 2, 28 + len(js) + len(data), len(js), b"JSON")
        + js
        + struct.pack("<I4s", len(data), b"BIN\0")
        + data
    )


def make(base_character, mask_glb, destination):
    b = base_character.read_bytes()
    require(digest(b) == BASE_CHAR_SHA, "base Endmin.character mismatch")
    n = struct.unpack_from("<I", b, 12)[0]
    d = json.loads(b[16 : 16 + n])
    source = tag_glb(mask_glb.read_bytes())
    start = (n + 31) // 16 * 16
    at, length, h = d["parts"]["source"]
    require(start + at + length == len(b) and digest(b[start + at :]) == h, "source part must be last")
    d["parts"]["source"] = [at, len(source), digest(source)]
    header = json.dumps(d, ensure_ascii=False).encode("utf8")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("xb") as out:
        out.write(b[:12] + struct.pack("<I", len(header)) + header + bytes(-len(header) % 16) + b[start : start + at] + source)
    print("Endmin.character", digest(destination.read_bytes()))


if __name__ == "__main__":
    make(*map(Path, sys.argv[1:]))
