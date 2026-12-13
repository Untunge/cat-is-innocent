"""Copy this entry's picture to /output/entry.png (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally). The picture itself is drawn
by draw.py; this entrypoint is stdlib-only."""
import os
import shutil


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"),
                    os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
