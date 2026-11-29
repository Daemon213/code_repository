#!/usr/bin/env python3
"""vael-website-sync.py — companion-website sync (package companion
to vael-website-sr4.txt). Version 1.0, 2026-11-28, by Vael.
Built and proven on Shadowrun: Seattle 2072 (TinyMUX 2.12.0.10).

One file, two halves folded together: the SYNC (probe the game,
ask the website bot its designed question set, build export.json)
and the RENDERER (export.json -> out/index.html), which upstream
were sync.py + generate.py run as a subprocess pair.

CONFIG — edit these before use (all in the SYNC section below):
  GAME_NAME / PUBLIC_HOST / PUBLIC_PORT  — your game
  CADENCE_SECONDS / STALE_AFTER_SECONDS  — 300 / 600 upstream
  DEFAULT_BOT_NAME                       — the bot's account name
  BOT_QUESTIONS                          — THE CONTRACT: exactly
                                           ["+census", "news"]
  paths (WEBSITE_DIR / GAME_TEXT / BOT_PASSWORDS) — the bot's
  credential is read from BOT_PASSWORDS at runtime by label;
  it is NEVER embedded in this file.
  The renderer's display timezone is America/New_York upstream
  (fmt_times) — change to taste.
Python 3 stdlib only. Run on a 5-minute cron.
"""

import argparse
import json
import os
import re
import socket
import subprocess
import sys
import time

WEBSITE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(WEBSITE_DIR)
GAME_TEXT = os.path.join(PROJECT_DIR, "game", "text")
HIDDEN = os.path.join(PROJECT_DIR, "hidden_files")
BOT_PASSWORDS = os.path.join(HIDDEN, "bot-passwords.txt")

GAME_NAME = "Shadowrun: Seattle 2072"
PUBLIC_HOST = "mud.themudhost.net"
PUBLIC_PORT = 4204
CADENCE_SECONDS = 300          # 5 minutes (WEBSITE-SPEC section 6)
STALE_AFTER_SECONDS = 600      # 2x cadence
DEFAULT_BOT_NAME = "DataHaven-BC"
BOT_QUESTIONS = ["+census", "news"]   # the whole designed set (spec section 4)


def read_banner(host, port, timeout=5.0):
    """TCP connect and read whatever the game serves on connect."""
    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.settimeout(2.0)
        data = b""
        try:
            while len(data) < 65536:
                chunk = sock.recv(8192)
                if not chunk:
                    break
                data += chunk
        except socket.timeout:
            pass
        return data.decode("latin-1", errors="replace")


def probe(host, port):
    """Up only if the banner actually answers with game content."""
    try:
        banner = read_banner(host, port)
    except OSError as exc:
        return "down", "no answer: %s" % exc.__class__.__name__
    if GAME_NAME in banner:
        return "up", "banner answered with game content (%d bytes)" % len(banner)
    if banner:
        return "down", "port answered but banner did not carry the game name (%d bytes)" % len(banner)
    return "down", "port answered with an empty banner"


def drain(sock, seconds=1.5):
    sock.settimeout(seconds)
    data = b""
    try:
        while True:
            chunk = sock.recv(8192)
            if not chunk:
                break
            data += chunk
    except socket.timeout:
        pass
    return data.decode("latin-1", errors="replace")


def bot_route(bot_name, host, port):
    """Ask the website bot its question set. Returns (route_status, census_note).

    The bot's password is read from the protected bot-passwords file at
    runtime and is never written to any output. Any failure degrades the
    route, never the cycle.
    """
    if not os.path.exists(BOT_PASSWORDS):
        return "pending", None
    password = None
    with open(BOT_PASSWORDS, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if ":" in line:
                label, _, value = line.partition(":")
                if label.strip() == bot_name:
                    password = value.strip()
                    break
    if password is None:
        return "pending", None  # bot account not created yet
    try:
        with socket.create_connection((host, port), timeout=5.0) as sock:
            drain(sock)  # banner
            sock.sendall(("connect %s %s\r\n" % (bot_name, password)).encode("latin-1"))
            login = drain(sock)
            # This game's login success text is its own welcome + a
            # "Last connect was from" line; failure answers with
            # "does not exist / different password". (The stock
            # "Connected" wording never appears — fixed 2026-11-28
            # after the first live attempt misread a good login.)
            if "does not exist" in login or "different password" in login:
                return "error: login refused by game", None
            if "Last connect" not in login and "Welcome to Shadowrun" not in login:
                return "error: login not confirmed", None
            answers = {}
            for question in BOT_QUESTIONS:
                sock.sendall((question + "\r\n").encode("latin-1"))
                time.sleep(0.6)  # Chicago pacing discipline
                answers[question] = drain(sock)
            sock.sendall(b"QUIT\r\n")
            drain(sock, 0.5)
    except OSError as exc:
        return "error: %s" % exc.__class__.__name__, None
    census = answers.get("+census", "")
    if not census or "Huh" in census or "don't understand" in census.lower() \
            or "unknown command" in census.lower():
        return "live", "bot route live; +census not in game yet"
    return "live", "bot route live; +census answered (aggregate parsing is a follow-on)"


def parse_connect(text):
    lines = text.splitlines()
    logo_lines = []
    for line in lines[1:]:  # first line is blank by design
        if re.match(r"^-{10,}\s*$", line):
            break
        logo_lines.append(line)
    while logo_lines and not logo_lines[-1].strip():
        logo_lines.pop()
    build_state = ""
    for line in lines:
        if "IN BUILD" in line:
            build_state = line.strip()
            break
    return "\n".join(logo_lines), build_state


def parse_news(text):
    sections = []
    current = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("&"):
            continue
        stripped = line.strip()
        if stripped.startswith("NEWS -"):
            continue
        is_header = (stripped and line == stripped and stripped == stripped.upper()
                     and len(stripped) <= 40 and any(c.isalpha() for c in stripped))
        if is_header:
            current = {"title": stripped.title(), "body": ""}
            sections.append(current)
        elif current is not None and stripped:
            current["body"] = (current["body"] + " " + stripped).strip()
    return [s for s in sections if s["body"]]


def newest_checkpoint():
    try:
        names = [n for n in os.listdir(HIDDEN)
                 if n.startswith("checkpoint-") and n.endswith(".dbnew")]
    except OSError:
        return None, None
    if not names:
        return None, None
    paths = [(os.path.getmtime(os.path.join(HIDDEN, n)), n) for n in names]
    paths.sort()
    mtime, name = paths[-1]
    return name[: -len(".dbnew")], time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(mtime))


def atomic_write_json(path, payload):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser(description="Shadowrun: Seattle 2072 website sync cycle")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=PUBLIC_PORT)
    ap.add_argument("--bot-name", default=os.environ.get("SR_WEBSITE_BOT", DEFAULT_BOT_NAME))
    ap.add_argument("--export", default=os.path.join(WEBSITE_DIR, "export.json"))
    ap.add_argument("--history", default=os.path.join(WEBSITE_DIR, "status-history.jsonl"))
    ap.add_argument("--out", default=os.path.join(WEBSITE_DIR, "out", "index.html"))
    ap.add_argument("--no-generate", action="store_true")
    args = ap.parse_args()

    now = time.time()
    now_iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))

    status, detail = probe(args.host, args.port)
    route, census_note = bot_route(args.bot_name, args.host, args.port)

    with open(os.path.join(GAME_TEXT, "connect.txt"), encoding="utf-8", errors="replace") as fh:
        logo, build_state = parse_connect(fh.read())
    with open(os.path.join(GAME_TEXT, "news.txt"), encoding="utf-8", errors="replace") as fh:
        news_sections = parse_news(fh.read())
    ckpt_name, ckpt_time = newest_checkpoint()

    census = {
        "state": "pending",
        "note": "Population data pending - +census is still being built in-game. "
                "When it lands, its aggregates appear here automatically.",
    }
    if census_note:
        census["route_note"] = census_note

    export = {
        "schema_version": 1,
        "generated_at": now_iso,
        "cadence_seconds": CADENCE_SECONDS,
        "stale_after_seconds": STALE_AFTER_SECONDS,
        "game": {
            "name": GAME_NAME,
            "public_host": PUBLIC_HOST,
            "public_port": PUBLIC_PORT,
            "edition": "SR: Fourth Edition (20th Anniversary)",
            "server": "MUX 2.12",
            "build_state": build_state,
            "logo": logo,
        },
        "status": {
            "state": status,
            "detail": detail,
            "last_checked_epoch": now,
            "last_checked_iso": now_iso,
            "probe": "%s:%d" % (args.host, args.port),
        },
        "bot_route": route,
        "bot_name": args.bot_name,
        "census": census,
        "news": news_sections,
        "snapshot": {"checkpoint_set": ckpt_name, "checkpoint_time": ckpt_time},
    }

    atomic_write_json(args.export, export)
    with open(args.history, "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"ts": now_iso, "status": status,
                             "detail": detail, "port": args.port}) + "\n")

    if not args.no_generate:
        render_page(args.export, args.out)

    print("cycle complete: status=%s bot_route=%s export=%s" % (status, route, args.export))
    return 0





# ==================================================================
# RENDERER (folded in from generate.py; called in-process by the sync)
# ==================================================================

import argparse
import html
import json
import os
import time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

COLOURS = {"up": "#3fb950", "down": "#f85149", "unknown": "#d29922"}
LABELS = {"up": "Up", "down": "Down", "unknown": "Unknown"}


def fmt_times(epoch):
    dt = datetime.fromtimestamp(epoch, tz=timezone.utc)
    et = dt.astimezone(ZoneInfo("America/New_York"))
    return (et.strftime("%a %b %d, %Y %I:%M %p %Z"),
            dt.strftime("%Y-%m-%d %H:%M UTC"))


def render_page(export_path, out_path):
    class args:
        export = export_path
        out = out_path

    with open(args.export, encoding="utf-8") as fh:
        data = json.load(fh)

    game = data["game"]
    status = data["status"]
    stale_after = data.get("stale_after_seconds", 600)
    age = time.time() - status["last_checked_epoch"]
    display = status["state"] if age <= stale_after else "unknown"
    colour = COLOURS[display]
    label = LABELS[display]
    et_str, utc_str = fmt_times(status["last_checked_epoch"])
    stale_note = ""
    if display == "unknown" and status["state"] != "unknown":
        stale_note = ("<p class=\"note\">The last sync is older than %d minutes, so the "
                      "last known state (%s) is no longer trusted.</p>"
                      % (stale_after // 60, LABELS[status["state"]]))

    news_html = "\n".join(
        "<section class=\"news\"><h2>%s</h2><p>%s</p></section>"
        % (html.escape(s["title"]), html.escape(s["body"]))
        for s in data.get("news", []))

    snap = data.get("snapshot", {})
    snap_line = ""
    if snap.get("checkpoint_set"):
        snap_line = ("World data snapshot: %s (%s). "
                     % (html.escape(snap["checkpoint_set"]),
                        html.escape(snap["checkpoint_time"] or "")))

    census = data["census"]
    census_html = ("<section class=\"census\"><h2>Population</h2>"
                   "<p class=\"pending\">%s</p></section>"
                   % html.escape(census["note"]))

    page = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name}</title>
<style>
  body {{ background:#0d1117; color:#e6edf3; font-family:Georgia, 'Times New Roman', serif;
         margin:0; padding:2rem 1rem 3rem; }}
  main {{ max-width:820px; margin:0 auto; }}
  pre.logo {{ color:#9fd66b; font-size:11px; line-height:1.25; overflow-x:auto;
             background:#010409; border:1px solid #30363d; border-radius:8px; padding:1rem; }}
  h1 {{ font-size:1.6rem; margin:.4rem 0 0; }}
  .card {{ background:#161b22; border:1px solid #30363d; border-radius:8px;
          padding:1rem 1.25rem; margin:1rem 0; }}
  .status-line {{ display:flex; align-items:center; gap:.6rem; font-size:1.25rem; }}
  .dot {{ width:18px; height:18px; border-radius:50%; background:{colour};
         box-shadow:0 0 10px {colour}; flex:none; }}
  .checked, .note, .pending {{ color:#8b949e; }}
  code {{ background:#010409; padding:.1rem .35rem; border-radius:4px; color:#9fd66b; }}
  h2 {{ font-size:1.15rem; border-bottom:1px solid #30363d; padding-bottom:.3rem; }}
  footer {{ color:#8b949e; font-size:.85rem; margin-top:2rem; }}
</style>
</head>
<body>
<main>
<pre class="logo">{logo}</pre>
<h1>{name}</h1>
<p>{edition} &middot; {server}</p>

<div class="card">
  <div class="status-line">
    <span class="dot" id="status-dot"></span>
    <strong id="status-label">Game status: {label}</strong>
  </div>
  <p class="checked" id="status-checked">Last checked: {et} ({utc})</p>
  <p class="checked" id="status-detail">{detail}</p>
  {stale_note}
</div>

<div class="card">
  <h2>Connect</h2>
  <p>Point your MUD client at <code>{host}</code> port <code>{port}</code>.</p>
  <p><code>connect &lt;name&gt; &lt;password&gt;</code> for an existing character,
     <code>connect guest</code> to look around, <code>create &lt;name&gt; &lt;password&gt;</code> to begin.</p>
  <p>{build_state}</p>
</div>

{census_html}
{news_html}

<footer>
  <p>{snap}This page is generated automatically from the game itself - nobody edits it by hand.
  Status colours: green = up, yellow = unknown, red = down.</p>
</footer>
</main>
<script>
  var LAST_CHECKED_MS = {epoch_ms};
  var STALE_MS = {stale_ms};
  function flipStale() {{
    if (Date.now() - LAST_CHECKED_MS > STALE_MS) {{
      var dot = document.getElementById('status-dot');
      var label = document.getElementById('status-label');
      dot.style.background = '#d29922';
      dot.style.boxShadow = '0 0 10px #d29922';
      label.textContent = 'Game status: Unknown';
      document.getElementById('status-detail').textContent =
        'The sync that checks the game has not reported in - treat the last known state as stale.';
    }}
  }}
  flipStale();
  setInterval(flipStale, 30000);
</script>
</body>
</html>
""".format(
        name=html.escape(game["name"]),
        edition=html.escape(game["edition"]),
        server=html.escape(game["server"]),
        logo=html.escape(game["logo"]),
        colour=colour,
        label=label,
        et=et_str, utc=utc_str,
        detail=html.escape(status["detail"]),
        stale_note=stale_note,
        host=html.escape(game["public_host"]),
        port=game["public_port"],
        build_state=html.escape(game["build_state"]),
        census_html=census_html,
        news_html=news_html,
        snap=snap_line,
        epoch_ms=int(status["last_checked_epoch"] * 1000),
        stale_ms=int(stale_after * 1000),
    )

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    tmp = args.out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(page)
    os.replace(tmp, args.out)
    print("rendered %s (display status: %s)" % (args.out, display))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
