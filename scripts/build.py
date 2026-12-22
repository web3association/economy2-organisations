"""Register Organisations in a disposable copy of the pinned topic exporter."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def build(tooling: Path, output: Path) -> None:
    root = Path(__file__).resolve().parents[1]
    sections = tuple(sorted(p.name for p in (root / "content").iterdir()
                            if p.is_dir() and any(p.rglob("*.md"))))
    with tempfile.TemporaryDirectory() as directory:
        tools = Path(directory)
        for path in tooling.glob("*.py"):
            shutil.copyfile(path, tools / path.name)
        # The exporter and its child checker import the same explicit registry.
        # Retire this registration once the shared release includes Organisations.
        with (tools / "sites.py").open("a", encoding="utf-8") as registry:
            registry.write(
                '\nif not any(s.repository == "economy2-organisations" for s in SITES):\n'
                '    SITES += (Site("economy2-organisations", "Organisations", "gitbook", '
                f'{sections!r}),)\n'
            )
        subprocess.run([sys.executable, tools / "build_sites.py", output, "--root", root],
                       check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tooling", type=Path, help="Path to the pinned docs-tooling checkout")
    parser.add_argument("output", type=Path, help="New output directory")
    args = parser.parse_args()
    build(args.tooling.resolve(strict=True), args.output.resolve())
