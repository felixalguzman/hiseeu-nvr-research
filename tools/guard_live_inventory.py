"""Compare fixed compatibility markers in a local Guard Live Android bundle."""

import argparse
import hashlib
import io
import json
import re
from pathlib import Path
from zipfile import ZipFile

BASE = "com.guardlive.mobile.phone.apk"
ARM = "config.arm64_v8a.apk"
# A string is a lead for manual review, never evidence of a working feature.
MARKERS = (
    "LongHaulEnabled",
    "IsPoEPort",
    "PoePortStatus",
    "/System/BasicInfo",
    "/Image/Enhance",
    "/Image/LampCtrl",
    "/PTZ/Guard",
    "/PTZ/Orientation",
    "/PTZ/LensAngle",
    "/PTZ/Presets",
    "/PTZ/Patrols/WeekPlan",
    "/Smart/ObjTrack/WeekPlan",
    "/System/NetworkTomography",
    "/LAPI/V1.1/System/ShieldLinkage",
    "startOperatePTZWithChannelId",
    "stopOperatePTZWithChannelId",
    "queryImageConfigLampCtrl",
    "queryPlaybackFileList",
)


def bounded(archive, name, limit):
    info = archive.getinfo(name)
    if info.file_size > limit:
        raise ValueError(f"Oversized member: {name}")
    with archive.open(info) as stream:
        data = stream.read(limit + 1)
    if len(data) != info.file_size:
        raise ValueError(f"Bad member length: {name}")
    return data


def inspect(path):
    """Read only the two relevant APKs. Never execute or extract app files."""
    hashes = {}
    matches = {key: [] for key in MARKERS}
    with ZipFile(path) as bundle:
        for name in (BASE, ARM):
            data = bounded(bundle, name, 256 << 20)
            hashes[name] = hashlib.sha256(data).hexdigest()
            with ZipFile(io.BytesIO(data)) as apk:
                for member in apk.namelist():
                    if name == BASE:
                        if not re.fullmatch(r"classes[0-9]*\.dex", member):
                            continue
                    elif member not in {
                        "lib/arm64-v8a/libapp.so",
                        "lib/arm64-v8a/libNetDEVSDK.so",
                    }:
                        continue
                    content = bounded(apk, member, 128 << 20)
                    for key in MARKERS:
                        if key.encode() in content:
                            matches[key].append(member)
    return {"apk_sha256": hashes, "literal_substrings": matches}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xapk", type=Path)
    print(json.dumps(inspect(parser.parse_args().xapk), indent=2, sort_keys=True))
