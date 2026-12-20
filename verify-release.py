"""Verify the International French audio release before uploading the Pages artifact."""

import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen

audio = Path("site/audio")
release = json.loads((audio / "audio-intl.latest.json").read_bytes())
legacy = json.loads((audio / "audio-intl.bin.parts.json").read_bytes())
layout = json.loads(Path("layout.json").read_bytes())

def require(condition, message):
    if not condition:
        raise SystemExit(message)

require(release["releaseVersion"] == 1 and release["voiceId"] == "intl",
        "Unknown International release format")
require(release["generations"] == layout["generations"], "The release and layout disagree")
index_bytes = (audio / f'audio-intl.index.{release["indexSha256"]}.json').read_bytes()
require(hashlib.sha256(index_bytes).hexdigest() == release["indexSha256"], "Incorrect index checksum")
index = json.loads(index_bytes)
for field in ("releaseVersion", "voiceId", "textKeyVersion", "format", "generations"):
    require(index[field] == release[field], f"The index and release disagree on {field}")
require(index["blobBytes"] == release["totalBytes"] == legacy["totalBytes"], "Pack sizes differ")
require(index["blobSha256"] == release["sha256"] == legacy["sha256"], "Pack checksums differ")
require(
    [{key: part[key] for key in ("name", "bytes", "url") if key in part}
     for part in release["parts"]] == legacy["parts"],
    "The release and restore manifests list different parts",
)

whole = hashlib.sha256()
total = 0
for i, part in enumerate(release["parts"]):
    name = f"audio-intl.bin.{i:03}"
    require(part["name"] == name, f"Expected {name}")
    if "url" in part:
        url = urlsplit(part["url"])
        require(url.scheme == "https" and url.hostname and not url.username and not url.password
                and not url.query and not url.fragment and url.path.endswith(f"/{name}"),
                f"Invalid host URL for {name}")
        with urlopen(f'{part["url"]}?sha256={part["sha256"]}', timeout=60) as response:
            data = response.read(part["bytes"] + 1)
    else:
        data = (audio / name).read_bytes()
    require(len(data) == part["bytes"], f"Incorrect size for {name}")
    require(hashlib.sha256(data).hexdigest() == part["sha256"], f"Incorrect checksum for {name}")
    whole.update(data)
    total += len(data)
require(total == release["totalBytes"] and whole.hexdigest() == release["sha256"],
        "The parts do not reconstruct the named pack")
print(f"Verified {total:,} bytes across {len(release['parts'])} parts and the matching index.")
