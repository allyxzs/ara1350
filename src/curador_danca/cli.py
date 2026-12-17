"""cli.py — demo | curate <file.json> | grafico [out.svg] | serve | --version"""
import json, sys
from . import __version__
from .core import curate, DanceError, load_json
from .demo import run_demo, demo_report
from .grafico import chart_svg
from .server import serve, PORT

HELP = f"""ARA 1350 · Dance Curator {__version__}
A ballet barre for dance archives — local and private.

Usage:
  ./bin/ara1350 demo [--json]              offline demo (fictional archive)
  ./bin/ara1350 curate exemplo/acervo.json [--json]
  ./bin/ara1350 grafico [out.svg]          deterministic programme chart
  ./bin/ara1350 serve [--porta {PORT}]     barre at http://127.0.0.1:{PORT}/
  ./bin/ara1350 --version

Input JSON: {{items:[{{id,title,choreographer?,year,style,region?,durationMin,
format?,condition,rights: cleared|pending|unknown,rarity 1-5,themes?[]}}],
targetMinutes?, maxItems?, onlyClearedRights?, preferredStyles?, preferredThemes?}}
"""

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd, rest = (argv[0] if argv else "help"), argv[1:]
    try:
        if cmd in ("--version", "-v"):
            print(f"ara1350 {__version__}")
        elif cmd in ("help", "--help", "-h"):
            print(HELP)
        elif cmd == "demo":
            r = run_demo()
            print(json.dumps(r, indent=2, ensure_ascii=False) if "--json" in rest else demo_report(r), end="" if "--json" not in rest else "\n")
        elif cmd in ("curate", "curar"):
            if not rest:
                raise DanceError("usage: curate <file.json>")
            with open(rest[0], encoding="utf-8") as f:
                r = curate(load_json(f.read()))
            print(json.dumps(r, indent=2, ensure_ascii=False) if "--json" in rest else demo_report(r), end="" if "--json" not in rest else "\n")
        elif cmd == "grafico":
            svg = chart_svg()
            if rest:
                open(rest[0], "w", encoding="utf-8").write(svg)
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            port = int(rest[rest.index("--porta") + 1]) if "--porta" in rest else PORT
            serve(port)
        else:
            print(f"unknown command: {cmd}\n{HELP}", file=sys.stderr); return 2
        return 0
    except (DanceError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
