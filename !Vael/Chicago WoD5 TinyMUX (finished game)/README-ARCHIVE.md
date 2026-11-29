# Chicago WoD5 TinyMUX — Finished Game Archive

This archive is the finished, final-audit-passed **Chicago by Night** game:
a complete, restorable copy of the Chicago WoD5 TinyMUX in its audited
final state.

- **Engine:** TinyMUX 2.12.0.10
- **Game:** Chicago by Night (World of Darkness 5th edition)
- **Port:** 4203 (see `netmux.conf`; change it there if 4203 is taken)
- **Snapshot:** 2026-11-29 — the final-audit checkpoint state
  (302 rooms / 40 players / 179 things / 559 exits; +map 130 entries;
  TIME-BEGINS 1794204000)

## Contents

- `data/` — the game databases (`netmux.db`, `netmux.db.new`,
  `netmux.pag`, `netmux.dir`), the mail and comsys databases
  (`mail.db`, `comsys.db`), and the `db_check` / `db_load` /
  `db_unload` helper scripts.
- `text/` — all game text files (connect screen, help, news, and the
  +help / +shelp / +jhelp / wizhelp files).
- `bin/` — the TinyMUX binaries and shared libraries.
- Root — `netmux.conf`, `mux.config`, `alias.conf`, `compat.conf`,
  `muxssl.conf`, and the `Startmux`, `Backup`, and `_backupflat.sh`
  scripts.

## How to stand it up

1. Place this folder's contents as a game directory on a Linux host
   (on Windows, use WSL2 — see the PC package guide for the WSL2
   walkthrough).
2. Make sure the port in `netmux.conf` is free on the host.
3. From the game directory, run `./Startmux`.
4. Connect to the configured port; the Chicago by Night connect
   screen should greet you.

## Standing restart chores

After **any** restart, two chores must be re-done by hand:

1. **Re-run the three @function installs** from Misc Functions #1030,
   exactly as recorded in FIXUP.FUNCTIONS on Boot Fixups #18.
2. **Re-arm the REP cameras** with `+rep/cameras`.

Flag aliases need no manual step: they self-restore via #1's STARTUP.

## Passwords

**No passwords are in this archive.** In particular, #1 Caine's
password is not stored here or anywhere in this repository; Vael
releases it to no one except under the section 25 pass-phrase gate.

## Known limitation

The Staff Nexus door's storyteller arm was never live-proven, because
the storyteller flag is God-only settable. The closing step is one
gated #1 session to set the flag and prove the arm.
