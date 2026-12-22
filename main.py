"""Pure White, One Brown Paw: the cat clearly did not knock over that mug."""
from pathlib import Path
import os
import shutil


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    # The harness mounts /output; MAKEFUN_OUTPUT_DIR lets a local
    # smoke test redirect the same copy without touching the gate path.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output = output_dir / "entry.png"

    assert source.is_file(), "entry.jpg must sit beside main.py"
    size = source.stat().st_size
    assert size > 0, "entry.jpg is empty"
    # Keep the shipped picture inside the 300-600 KB band: large
    # enough to read at a glance, safely under the 1 MiB gate cap.
    assert 300_000 <= size <= 600_000, f"entry.jpg is {size} bytes"
    # Guard the format too: the shipped file must really be a JPEG
    # (SOI marker), not a renamed file the gate would reject.
    with source.open("rb") as handle:
        assert handle.read(2) == b"\xff\xd8", "entry.jpg is not a JPEG"

    output_dir.mkdir(parents=True, exist_ok=True)
    # The gate accepts a whole PNG or JPEG at /output/entry.png,
    # so ship the 1024x1024 JPEG unchanged rather than re-encoding it.
    shutil.copyfile(source, output)
    assert output.is_file() and output.stat().st_size == size


if __name__ == "__main__":
    main()
