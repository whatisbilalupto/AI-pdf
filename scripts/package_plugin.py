"""Package plugins/io.github.whatisbilalupto.pdf-ai-trust into dist/io.github.whatisbilalupto.pdf-ai-trust-1.0.0.zip
and update registry/io.github.whatisbilalupto.pdf-ai-trust.json with its SHA-256 checksum."""

import hashlib
import json
import zipfile
from pathlib import Path

PLUGIN_ID = "io.github.whatisbilalupto.pdf-ai-trust"
PLUGIN_VERSION = "1.0.0"


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    plugin_dir = root / "plugins" / PLUGIN_ID
    dist_dir = root / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    zip_path = dist_dir / f"{PLUGIN_ID}-{PLUGIN_VERSION}.zip"
    registry_path = root / "registry" / f"{PLUGIN_ID}.json"

    if not (plugin_dir / "lib" / "pdf-ai-trust-embedder.jar").is_file():
        raise FileNotFoundError("Missing shaded JAR in plugin lib/; build embedder first.")

    files = sorted(p for p in plugin_dir.rglob("*") if p.is_file())
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            rel = f.relative_to(plugin_dir).as_posix()
            # Normalize ZIP timestamps for reproducible deterministic archive checksums
            info = zipfile.ZipInfo(rel, date_time=(2026, 12, 17, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, f.read_bytes())

    sha256 = hashlib.sha256(zip_path.read_bytes()).hexdigest()

    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    registry[0]["cksum"] = sha256
    registry_path.write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")

    print(f"Packaged: {zip_path} ({zip_path.stat().st_size} bytes)")
    print(f"SHA-256 : {sha256}")


if __name__ == "__main__":
    main()
