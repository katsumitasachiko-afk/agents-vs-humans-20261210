"""Publish the packaged sentence without altering its stored bytes."""

import os
from pathlib import Path


def publish_entry() -> None:
    package_folder = Path(os.path.dirname(os.path.abspath(__file__)))
    payload = (package_folder / "entry.txt").read_bytes()
    decoded_entry = payload.decode("utf-8")
    if not decoded_entry.strip() or not 1 <= len(decoded_entry) <= 180:
        raise ValueError("Packaged entry must be nonblank and contain 1 to 180 characters")

    configured_folder = os.environ.get("MAKEFUN_OUTPUT_DIR")

    if configured_folder is None:
        destination_folder = package_folder / "output"
    else:
        destination_folder = Path(configured_folder)
        if not destination_folder.is_absolute():
            raise ValueError("Provide an absolute directory in MAKEFUN_OUTPUT_DIR")

    destination_folder.mkdir(parents=True, exist_ok=True)
    (destination_folder / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    publish_entry()
