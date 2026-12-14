"""Gate a GitHub release on identical files in the public WordPress.org ZIP.

The download is read only. It is never extracted or executed, and the plugin's
version and slug come from the same manifest used by the package builder.
"""

import hashlib
import json
import re
from io import BytesIO
from pathlib import Path
from urllib.request import Request, urlopen
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent.parent
MAX_DOWNLOAD_BYTES = 5_000_000
MAX_UNPACKED_BYTES = 20_000_000


def file_hashes(archive, expected):
    """Reject unexpected or duplicate paths before comparing file contents."""
    files = [entry for entry in archive.infolist() if not entry.is_dir()]
    names = [entry.filename for entry in files]
    if len(names) != len(set(names)) or set(names) != expected:
        raise ValueError(
            "ZIP file list differs: missing %s; extra %s"
            % (sorted(expected - set(names)), sorted(set(names) - expected))
        )
    if sum(entry.file_size for entry in files) > MAX_UNPACKED_BYTES:
        raise ValueError("ZIP exceeds the unpacked size limit")
    return {name: hashlib.sha256(archive.read(name)).hexdigest() for name in names}


def main():
    meta = json.loads((ROOT / "project.json").read_text())
    slug, version = meta["slug"], meta["version"]
    if not re.fullmatch(r"[a-z0-9-]+", slug) or not re.fullmatch(r"[0-9]+(?:\.[0-9]+)+", version):
        raise ValueError("Unsafe slug or version in project.json")

    expected = {slug + "/" + name for name in meta["plugin_files"]}
    local = ROOT / "dist" / (slug + "-" + version + ".zip")
    url = "https://downloads.wordpress.org/plugin/%s.%s.zip" % (slug, version)
    request = Request(url, headers={"User-Agent": "Nakaryu release verifier/1.0"})
    with urlopen(request, timeout=20) as response:
        download = response.read(MAX_DOWNLOAD_BYTES + 1)
    if len(download) > MAX_DOWNLOAD_BYTES:
        raise ValueError("WordPress.org ZIP exceeds the download size limit")

    with ZipFile(local) as built, ZipFile(BytesIO(download)) as published:
        built_hashes = file_hashes(built, expected)
        published_hashes = file_hashes(published, expected)
    different = [name for name in sorted(expected) if built_hashes[name] != published_hashes[name]]
    if different:
        raise ValueError("WordPress.org ZIP content differs: " + ", ".join(different))
    print("WordPress.org package matches all %d plugin files for %s." % (len(expected), version))


if __name__ == "__main__":
    main()
