"""CLI: demo | explore <file.json> | grafico [path] | serve | --version."""
import json
import sys

from .core import explore, demo_input
from .grafico import grafico_svg
from .server import serve


def main(argv=None):
    raw = list(sys.argv[1:] if argv is None else argv)
    args, i = [], 0
    while i < len(raw):
        if raw[i] == "--lang":
            if i + 1 >= len(raw) or raw[i + 1] not in ("en", "pt", "es"):
                print("error: --lang must be en|pt|es", file=sys.stderr)
                return 2
            i += 2
        else:
            args.append(raw[i])
            i += 1
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1946 1.0.0")
        elif cmd == "demo":
            print(json.dumps(explore(**demo_input()), indent=2, ensure_ascii=False))
        elif cmd == "explore":
            if len(args) < 2:
                raise ValueError("usage: ara1946 explore <file.json>")
            with open(args[1], encoding="utf-8") as f:
                print(json.dumps(explore(**json.load(f)), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(grafico_svg())
            print(path)
        elif cmd == "serve":
            serve()
        else:
            print("usage: ara1946 demo|explore <file.json>|grafico [path]|serve|"
                  "--version [--lang en|pt|es]", file=sys.stderr)
            return 2
    except Exception as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    return 0
