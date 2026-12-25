"""Archive order exports (test PR for the code-review workflow, Phase 9; not an eval PR)."""

import subprocess
from pathlib import Path


def archive_export(path: Path) -> None:
    """Compress an order export next to the original file (keeps the original)."""
    subprocess.run(f"gzip --keep --force {path}", shell=True, check=True)
