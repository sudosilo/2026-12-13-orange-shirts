"""ORANGE PHONE EDIT: made-by log for every shirt.

Reads the git history of this repo and writes, on each shirt in shirts.json,
who made it and when, plus who last redrew the art and when.

Evidence, strongest first:
  1. the commit message carries a phone marker, like ORANGE PHONE EDIT
  2. the lines that commit added under designs/ or tools/ carry one phone marker
If neither holds, the maker is "Not recorded" and the commit's own author name is
kept as a note. It never guesses a phone from a folder name, a date or an email.

A shirt whose made_source is "recorded when added" was filled in by the session
that made it, and is left alone. Run it from anywhere:

    python3 -I tools/made_by.py
"""
import datetime
import json
import os
import re
import subprocess
import sys
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACIFIC = ZoneInfo("America/Los_Angeles")
MARK = re.compile(r"\b(ORANGE|BLUE|GREEN|PURPLE|RED|YELLOW|PINK|WHITE|BLACK|SILVER|GOLD) PHONE EDIT\b")
ART = re.compile(r"^(?P<folder>[^/]+)/(front|back)\.svg$")


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], check=True, capture_output=True, text=True).stdout


def commits():
    """Every commit, oldest first, with its date, author and message."""
    out = git("log", "--reverse", "--format=%x1e%H%x1f%aI%x1f%an%x1f%B")
    found = []
    for rec in out.split("\x1e")[1:]:
        h, when, author, msg = rec.split("\x1f", 3)
        found.append({"hash": h, "when": datetime.datetime.fromisoformat(when), "author": author, "msg": msg.strip()})
    return found


def art_changes():
    """folder -> list of (hash, status) for front.svg or back.svg, oldest first."""
    out = git("log", "--reverse", "--no-renames", "--format=%x1e%H", "--name-status")
    changes = {}
    for rec in out.split("\x1e")[1:]:
        lines = rec.strip().splitlines()
        h = lines[0]
        seen = set()
        for line in lines[1:]:
            parts = line.split("\t")
            if len(parts) != 2:
                continue
            status, path = parts
            m = ART.match(path)
            if not m or status not in ("A", "M"):
                continue
            folder = m.group("folder")
            if folder in seen:
                continue
            seen.add(folder)
            changes.setdefault(folder, []).append((h, status))
    return changes


_script_cache = {}


def script_colors(h):
    """Phone colors in the lines this commit added under designs/ or tools/."""
    if h not in _script_cache:
        try:
            diff = git("show", "--format=", "-U0", "--no-renames", h, "--", "designs", "tools")
        except subprocess.CalledProcessError:
            diff = ""
        added = [l for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
        _script_cache[h] = sorted({m.group(1) for l in added for m in MARK.finditer(l)})
    return _script_cache[h]


def maker(c):
    """(maker, source, note) for one commit."""
    day = c["when"].astimezone(PACIFIC).strftime("%b %-d, %Y")
    short = c["hash"][:7]
    msg_colors = sorted({m.group(1) for m in MARK.finditer(c["msg"])})
    if len(msg_colors) == 1:
        color = msg_colors[0].title()
        return f"{color} Claude", "commit marker", f"Commit {short} on {day} is marked {msg_colors[0]} PHONE EDIT."
    colors = script_colors(c["hash"])
    if len(colors) == 1:
        color = colors[0].title()
        return f"{color} Claude", "build script marker", f"Commit {short} on {day} added a build script marked {colors[0]} PHONE EDIT."
    if len(msg_colors) > 1 or len(colors) > 1:
        return "Not recorded", "not recorded", f"Commit {short} on {day} carries more than one phone marker, so the maker cannot be told."
    return "Not recorded", "not recorded", f"Commit {short} on {day} was signed {c['author']} and names no phone."


def added_commit_for(shirt_id, by_hash):
    """Fallback for a shirt with no art: the first commit that put its id in shirts.json."""
    try:
        out = git("log", "--reverse", "--format=%H", "-S", f'"id": "{shirt_id}"', "--", "shirts.json")
    except subprocess.CalledProcessError:
        return None
    hashes = out.split()
    return by_hash.get(hashes[0]) if hashes else None


def main():
    path = os.path.join(ROOT, "shirts.json")
    shirts = json.load(open(path))
    all_commits = commits()
    by_hash = {c["hash"]: c for c in all_commits}
    changes = art_changes()
    for s in shirts:
        if s.get("made_source") == "recorded when added":
            continue
        hist = changes.get(s.get("folder") or s["id"], [])
        first = by_hash[hist[0][0]] if hist else added_commit_for(s["id"], by_hash)
        for k in [k for k in s if k.startswith("made_") or k.startswith("redrawn_")]:
            del s[k]
        if first is None:
            s.update({"made_by": "Not recorded", "made_on": "", "made_source": "not recorded",
                      "made_note": "No commit for this shirt was found."})
            continue
        who, source, note = maker(first)
        s.update({"made_by": who, "made_on": first["when"].astimezone(PACIFIC).date().isoformat(),
                  "made_source": source, "made_note": note, "made_commit": first["hash"][:7]})
        later = [h for h, st in hist[1:] if st == "M" and h != first["hash"]]
        if later:
            last = by_hash[later[-1]]
            who, source, note = maker(last)
            s.update({"redrawn_by": who, "redrawn_on": last["when"].astimezone(PACIFIC).date().isoformat(),
                      "redrawn_source": source, "redrawn_note": note, "redrawn_commit": last["hash"][:7]})
    json.dump(shirts, open(path, "w"), indent=2, ensure_ascii=False)
    open(path, "a").write("\n")
    tally = {}
    for s in shirts:
        tally[s["made_by"]] = tally.get(s["made_by"], 0) + 1
    print(json.dumps(tally, indent=1))
    print("redrawn", sum(1 for s in shirts if "redrawn_by" in s), "of", len(shirts))


if __name__ == "__main__":
    sys.exit(main())
