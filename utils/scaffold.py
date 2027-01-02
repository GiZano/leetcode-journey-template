"""Create an empty solution from a local starter template."""

import argparse
import re
from datetime import date
from pathlib import Path

TOOLS = Path(__file__).resolve().parent


def main():
    templates = {p.suffix[1:]: p for p in TOOLS.glob("template.*") if p.is_file()}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-i", "--id", required=True, type=int, help="positive problem number")
    parser.add_argument("-t", "--title", required=True, help="problem title")
    parser.add_argument("-d", "--difficulty", required=True, choices=["easy", "medium", "hard"])
    parser.add_argument("-l", "--lang", required=True, choices=sorted(templates))
    parser.add_argument("--force", action="store_true", help="replace an existing solution")
    args = parser.parse_args()

    if args.id < 1:
        parser.error("--id must be positive")
    title = " ".join(args.title.split())
    slug = re.sub(r"[\W_]+", "-", title.lower()).strip("-")
    if not slug or '"""' in title or "*/" in title:
        parser.error("provide a title with letters or digits and no comment terminators")

    template = templates[args.lang]
    folder = TOOLS.parent / "solutions" / args.difficulty
    target = folder / f"{args.id:04d}-{slug}.{args.lang}"
    try:
        text = template.read_text(encoding="utf-8")
        header = re.search(r"(?m)^([ \t]*(?:// |# )?)Problem: \[Number\]\.? \[Title\]", text)
        if not header:
            parser.error(f"{template.name} has no problem header")
        prefix = header.group(1)
        filled = f"{prefix}Problem: {args.id}. {title}\n{prefix}Date: {date.today().isoformat()}"
        text = text[: header.start()] + filled + text[header.end() :]

        folder.mkdir(parents=True, exist_ok=True)
        if target.is_symlink():
            parser.error(f"refusing to write through a symlink: {target.name}")
        with target.open("w" if args.force else "x", encoding="utf-8") as stream:
            stream.write(text)
    except FileExistsError:
        parser.error(f"{target.name} exists. Use --force to replace it.")
    except OSError as exc:
        parser.error(str(exc))
    print(target.relative_to(TOOLS.parent).as_posix())


if __name__ == "__main__":
    main()
