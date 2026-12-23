"""Download the pre-registered font sample (protocol 3.1) into <data root>/fonts/.

    python data/fetch_fonts.py

Uses git against github.com/google/fonts at the commit pinned in realbench/config.py and
writes the list of chosen files to data/fonts_selection.txt.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "src")]
from realbench import config as C  # noqa: E402
from realbench.datasets import data_root, font_rank  # noqa: E402


def main():
    shutil.rmtree(data_root() / "fonts", ignore_errors=True)      # never mix two selections
    with tempfile.TemporaryDirectory() as tmp:
        git = lambda *a: subprocess.run(["git", "-C", tmp, *a], check=True, capture_output=True).stdout
        git("init", "-q")
        git("remote", "add", "origin", "https://github.com/google/fonts")
        git("config", "remote.origin.promisor", "true")
        git("config", "remote.origin.partialclonefilter", "blob:none")
        git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", C.FONTS_COMMIT)
        files = {}
        for p in git("ls-tree", "-r", "-z", "--name-only", C.FONTS_COMMIT, "ofl/").decode().split("\0"):
            parts = p.split("/")
            if len(parts) == 3 and p.endswith(".ttf"):
                files.setdefault(parts[1], []).append(p)
        chosen = []
        for fam in sorted(files, key=font_rank)[:C.FONT_FAMILIES]:
            fs = sorted(files[fam])
            chosen.append(next((f for f in fs if "Regular" in f),
                               next((f for f in fs if "Italic" not in f), fs[0])))
        chosen.sort()
        for p in chosen:
            _, fam, name = p.split("/")
            out = data_root() / "fonts" / fam / name
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(git("cat-file", "blob", f"{C.FONTS_COMMIT}:{p}"))
    (ROOT / "data" / "fonts_selection.txt").write_text(f"# google/fonts @ {C.FONTS_COMMIT}\n" + "\n".join(chosen) + "\n")
    print(f"{len(chosen)} fonts of {len(files)} families -> {data_root() / 'fonts'}")


if __name__ == "__main__":
    main()
