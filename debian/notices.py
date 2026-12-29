"""Collect notices shipped with the locked Rust workspace dependencies."""
import json
from pathlib import Path
import subprocess
import sys

metadata = subprocess.check_output([
    "cargo", "metadata", "--locked", "--format-version=1",
    "--manifest-path", "plank-reloaded/violet/Cargo.toml",
])
notices = []
for package in json.loads(metadata)["packages"]:
    if not package["source"]:
        continue
    base = Path(package["manifest_path"]).parent
    notices.append(f"{package['name']} {package['version']} ({package['license']})")
    files = [p for p in sorted(base.iterdir()) if p.is_file() and
             p.name.lower().startswith(("license", "licence", "copying", "notice", "unlicense"))]
    if files:
        notices.extend(path.read_text() for path in files)
    elif package["name"].startswith("cpp"):
        notices.append(", ".join(package["authors"]) +
                       "\nSee /usr/share/common-licenses/Apache-2.0")
    else:
        header = (base/"src/lib.rs").read_text().split("*/", 1)[0]
        if "Permission is hereby granted" not in header:
            raise ValueError(package["name"])
        notices.append(header.removeprefix("/* "))

for name in {"violet-dock", "violet-live-icon-tools"}.intersection(sys.argv[1:]):
    dest = Path("debian")/name/"usr/share/doc"/name/"Rust-notices"
    dest.write_text("\n\n".join(notices))
