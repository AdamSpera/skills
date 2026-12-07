#!/usr/bin/env python3
"""Find and read Hex meeting transcripts, live or finished. Standard library only.

  hex.py info                                   both transcript folders, with counts and the live call
  hex.py list [-n 10] [--internal|--exports]    directory of the Hex internal folder and the export folder
  hex.py show QUERY [--internal]                read one transcript: meeting id, title text, export file name, a file path, or `live` for the current call
  hex.py live [--peek|--all|--since MIN]        the call being recorded now (new lines since last run)
  hex.py search TEXT [-n 20]                    find text in both folders

Live lines look like `[mm:ss] ME/THEM: text`. ME is the microphone, THEM is everyone else.
`live` remembers its position, so each run prints only new lines.
`live` keeps its position in ~/.skill-cache/hex/. Set HEX_DATA_DIR to override the Hex data folder. Standard library only, Python 3.8+.
"""
import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

MERGE_GAP_MS = 2500


def data_dir():
    """Hex data folder. HEX_DATA_DIR overrides; Windows paths are unverified."""
    home = Path.home()
    env = os.environ
    candidates = []
    if env.get("HEX_DATA_DIR"):
        override = Path(env["HEX_DATA_DIR"])
        if (override / "meetings").is_dir():
            return override
        print(f"note: HEX_DATA_DIR={override} has no meetings folder, using the default", file=sys.stderr)
    if sys.platform == "darwin":
        candidates.append(home / "Library/Application Support/hex")
    elif sys.platform == "win32":
        for var in ("APPDATA", "LOCALAPPDATA"):
            if env.get(var):
                candidates.append(Path(env[var]) / "hex")
    else:
        candidates.append(Path(env.get("XDG_DATA_HOME", home / ".local/share")) / "hex")
    for path in candidates:
        if (path / "meetings").is_dir():
            return path
    return None


def cursor_dir():
    return Path.home() / ".skill-cache" / "hex"


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def export_dir(root):
    """The post-meeting folder set in Hex settings, or None."""
    folder = load_json(root / "settings.json").get("meetings", {}).get("output_folder")
    return Path(folder).expanduser() if folder else None


def meetings(root):
    """All meetings, newest first, each as (folder, manifest)."""
    found = [(d, load_json(d / "manifest.json")) for d in (root / "meetings").iterdir() if d.is_dir()]
    return sorted(found, key=lambda m: m[1].get("created_at_ms", 0), reverse=True)


def live_meeting(root):
    for folder, man in meetings(root):
        if man.get("status") == "recording":
            return folder, man
    return None, None


def clock(ms):
    return f"{ms // 60000}:{ms // 1000 % 60:02d}"


def read_segments(folder):
    path = folder / "transcript.ndjson"
    if not path.exists():
        path = folder / "transcript.rolling.ndjson"
    if not path.exists():
        return []
    segs = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            seg = json.loads(line)
        except ValueError:
            continue
        if "text" in seg:
            segs.append(seg)
    return sorted(segs, key=lambda s: s["start_ms"])


def merged_lines(segs):
    lines = []
    for s in segs:
        last = lines[-1] if lines else None
        if last and last["source"] == s["source"] and s["start_ms"] - last["end_ms"] <= MERGE_GAP_MS:
            last["text"] += " " + s["text"].strip()
            last["end_ms"] = s["end_ms"]
        else:
            lines.append({**s, "text": s["text"].strip()})
    return [
        f"[{clock(s['start_ms'])}] {'ME' if s['source'] == 'microphone' else 'THEM'}: {s['text']}"
        for s in lines
    ]


def header(man, folder, at_ms=None):
    when = f" | at {clock(at_ms)}" if at_ms is not None else ""
    return (f"# {man.get('title', folder.name)} | {man.get('app') or '?'} | "
            f"{man.get('status', '?')}{when} | {folder.name}")


def export_files(root):
    out = export_dir(root)
    if not (out and out.is_dir()):
        return []
    return sorted(out.rglob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)


def cmd_info(root, args):
    out = export_dir(root)
    internal = meetings(root)
    exported = export_files(root)
    print("Hex keeps two copies of each transcript.")
    print(f"internal folder: {root / 'meetings'}  ({len(internal)} meetings, written live)")
    if out:
        state = f"{len(exported)} files, written when a call ends" if out.is_dir() else "MISSING"
        print(f"export folder:   {out}  ({state})")
    else:
        print("export folder:   not set in Hex settings")
    folder, man = live_meeting(root)
    print(f"live call:       {man.get('title') + ' (' + folder.name + ')' if folder else 'none'}")
    print("next: `list` for the directories, `show <query>` to read one, `live` for the current call")


def cmd_list(root, args):
    if not args.exports:
        print(f"== internal: {root / 'meetings'}")
        for folder, man in meetings(root)[: args.n]:
            started = datetime.fromtimestamp(man.get("created_at_ms", 0) / 1000).strftime("%Y-%m-%d %H:%M")
            minutes = (man.get("duration_ms") or 0) // 60000
            print(f"{started}  {man.get('status', '?'):9} {minutes:>3}m  {folder.name}  {man.get('title', '')}")
    if not args.internal:
        out = export_dir(root)
        print(f"== export: {out or 'not set'}")
        for path in export_files(root)[: args.n]:
            print(path.relative_to(out))
    return 0


def read_text(path):
    return path.read_text(encoding="utf-8", errors="replace")


def cmd_show(root, args):
    query = args.query
    if query == "live":
        folder, man = live_meeting(root)
        if not folder:
            print("error: no live call", file=sys.stderr)
            return 1
        print(header(man, folder))
        print("\n".join(merged_lines(read_segments(folder))))
        return 0
    if Path(query).is_file():
        print(read_text(Path(query)))
        return 0
    folder, man = find_meeting(root, query)
    if folder:
        export = Path(man["export_path"]) if man.get("export_path") else None
        internal_md = folder / "transcript.md"
        segs = read_segments(folder)
        if args.internal:
            order = [internal_md, "rebuild", export]
        else:
            order = [export, internal_md, "rebuild"]
        for item in order:
            if item == "rebuild" and segs:
                print(header(man, folder))
                print("\n".join(merged_lines(segs)))
                return 0
            if isinstance(item, Path) and item.is_file():
                print(read_text(item))
                return 0
        print(header(man, folder))
        print("(no transcript)")
        return 0
    q = query.lower()
    for path in export_files(root):
        if q in path.name.lower():
            print(read_text(path))
            return 0
    print(f"error: no transcript matches {query!r}. Run `list` to see what exists.", file=sys.stderr)
    return 1


def cmd_live(root, args):
    folder, man = live_meeting(root)
    if not folder:
        print("no live call. Use `list` or `show` for finished meetings.")
        return 0
    segs = read_segments(folder)
    if not segs:
        print(header(man, folder) + "\n(no transcript yet)")
        return 0
    end = segs[-1]["end_ms"]
    cursor_file = cursor_dir() / folder.name
    cursor = -1
    if args.since is not None:
        cursor = end - int(args.since * 60000)
    elif not args.all and cursor_file.exists():
        cursor = int(cursor_file.read_text() or -1)
    new = [s for s in segs if s["start_ms"] > cursor]
    print(header(man, folder, end))
    print("\n".join(merged_lines(new)) if new else "(nothing new)")
    if new and not (args.peek or args.all or args.since is not None):
        cursor_file.parent.mkdir(parents=True, exist_ok=True)
        cursor_file.write_text(str(new[-1]["start_ms"]))
    return 0


def find_meeting(root, query):
    q = query.lower()
    for folder, man in meetings(root):
        names = f"{man.get('title', '')} {Path(man.get('export_path') or '').name}".lower()
        if q == folder.name.lower() or q in names:
            return folder, man
    return None, None


def cmd_search(root, args):
    folders = [root / "meetings", export_dir(root)]
    seen, hits, needle = set(), 0, args.text.lower()
    for base in filter(lambda p: p and p.is_dir(), folders):
        for path in sorted(base.rglob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True):
            try:
                lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            except OSError:
                continue
            key = (path.name, len(lines))
            if key in seen:
                continue
            seen.add(key)
            for n, line in enumerate(lines, 1):
                if needle in line.lower():
                    print(f"{path}:{n}: {line.strip()[:200]}")
                    hits += 1
                    if hits >= args.n:
                        return 0
    if not hits:
        print("no matches")
    return 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) == 1:
        sys.argv.append("--help")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("info").set_defaults(fn=cmd_info)
    live = sub.add_parser("live")
    live.add_argument("--peek", action="store_true", help="do not move the cursor")
    live.add_argument("--all", action="store_true", help="whole transcript")
    live.add_argument("--since", type=float, metavar="MIN", help="last MIN minutes")
    live.set_defaults(fn=cmd_live)
    ls = sub.add_parser("list")
    ls.add_argument("-n", type=int, default=10)
    ls.add_argument("--internal", action="store_true", help="only the Hex internal folder")
    ls.add_argument("--exports", action="store_true", help="only the export folder")
    ls.set_defaults(fn=cmd_list)
    show = sub.add_parser("show")
    show.add_argument("query", help="meeting id, title text, export file name, file path, or `live`")
    show.add_argument("--internal", action="store_true", help="prefer the internal copy")
    show.set_defaults(fn=cmd_show)
    search = sub.add_parser("search")
    search.add_argument("text")
    search.add_argument("-n", type=int, default=20)
    search.set_defaults(fn=cmd_search)
    args = p.parse_args()

    root = data_dir()
    if not root:
        print("error: Hex data folder not found. Is Hex installed? Set HEX_DATA_DIR to its folder.", file=sys.stderr)
        return 1
    return args.fn(root, args)


if __name__ == "__main__":
    sys.exit(main())
