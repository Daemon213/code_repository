# The Old MUX Manuals — Updated for 2026

**Source:** Billy Mott's code repository, `Daemon213/code_repository`, folder
`!MUX Files/Manuals/` (HEAD 2b0ec72).
**Update:** by Vael for Billy Mott (Daemon213), 2026-11-28.
**Originals:** preserved unchanged in the repository. Nothing in this set
replaces or alters them.

## What this set is

The classic MUSH/MUX manuals Billy preserved — Amberyl's, Moe's, and five
standalone guides — rewritten in fresh wording for today:

- **Target server:** TinyMUX 2.12 first, with PennMUSH / TinyMUSH differences
  flagged where they matter. Syntax that could not be confirmed against a live
  2.12 server is flagged **UNVERIFIED** in place, with a test procedure where
  one is needed — never presented as proven.
- **Modern practice folded in:** current clients (Mudlet, BeipMU, TinTin++,
  MUSHclient, web and mobile), UTF-8 and 256-colour, screen-reader and
  accessibility care, git version control for softcode, checkpoints and
  backups, VPS hosting, TLS/proxy front ends, Discord/community bridges,
  player-data privacy, strong passwords and 2FA, consent and RP-safety tools
  (lines and veils, OOC/IC separation), and smaller, scheduled-play communities.
- **Daemon Studios house standards** — one system = one global object, single
  Writer for writes, parents over per-object code, data in tables, headers and
  registry, repository-first donor protocol, dynamic room descriptions (time
  of day + seasons), every room described, channel locks tested both ways,
  and the verification/proof gate — are included where relevant and are
  **explicitly labelled as house standards**, not universal law.
- **Credits preserved.** Each file opens with its original author, title,
  and source path. Amberyl's manual is © 1993–1995 Lydia Leong; these updates
  are independently worded companions, not reproductions.

## Index — old → new

### Amberyl's MUSH Manual (`amberyl/`) — 8 files, 1,283 lines / 24,200 words

| Original | 2026 Update |
|---|---|
| Foreward.txt | Foreward (2026 Update).md |
| Introduction.txt | Introduction (2026 Update).md |
| Section I - Getting Started.txt | Section I - Getting Started (2026 Update).md |
| Section II - Building and an Introduction to Programming.txt | Section II - Building and an Introduction to Programming (2026 Update).md |
| Section III - Programming Applications.txt | Section III - Programming Applications (2026 Update).md |
| Section IV - Wizard_s Supplement.txt | Section IV - Wizard_s Supplement (2026 Update).md |
| Section V - The Art of Psychocoding.txt | Section V - The Art of Psychocoding (2026 Update).md |
| Wizard Ethics.txt | Wizard Ethics (2026 Update).md |

### Moe's MUSH Code Manual (`moe/`) — 7 files, 2,898 lines / 21,569 words

Step-by-step tutorials, kept as type-in-able builds: the `+mywho` command
built over three lessons, a multiple-item vendor over two, rooms and exits,
and an IC time system — the last now wired to dynamic room descriptions,
with Keran's Weather and Time noted as Billy's adopted donor for that work.

| Original | 2026 Update |
|---|---|
| Rules of Code - Beginning Commands.txt | Rules of Code - Beginning Commands (2026 Update).md |
| Basic Tutorial on Rooms and Exits.txt | Basic Tutorial on Rooms and Exits (2026 Update).md |
| Building on the mywho Command.txt | Building on the mywho Command (2026 Update).md |
| Finishing the mywho Command.txt | Finishing the mywho Command (2026 Update).md |
| Beginning a Multiple Item Vendor.txt | Beginning a Multiple Item Vendor (2026 Update).md |
| Finishing a Multiple Item Vendor.txt | Finishing a Multiple Item Vendor (2026 Update).md |
| Writing an IC Time System.txt | Writing an IC Time System (2026 Update).md |

### Standalone manuals (`standalone/`) — 5 files, 1,183 lines / 20,958 words

| Original | 2026 Update |
|---|---|
| Ian_s Big Guide to Securitying Your MUX or MUSH.txt | Ian_s Big Guide to Securing Your MUX or MUSH (2026 Update).md — title spelling corrected; original title noted in the credit block |
| An Introduction to MUSH Security.txt | An Introduction to MUSH Security (2026 Update).md |
| Introduction to MUSH.txt (Noltar) | Introduction to MUSH (2026 Update).md |
| Javin_s Mini MUSH Tutorial.txt | Javin_s Mini MUSH Tutorial (2026 Update).md |
| Xanadu_s Building Checklist.txt | Xanadu_s Building Checklist (2026 Update).md — delivered as a usable tick-box checklist with **[GATE]** items |

**Set totals:** 20 updated files (+ this index), 5,364 lines, 66,727 words.

## A note on the UNVERIFIED flags

The flags are a feature, not an apology. They mark exactly the points where a
scratch-database test on TinyMUX 2.12 should confirm a spelling, a flag name,
or a behaviour before a game relies on it — the same discipline as the
verification gate in the house standards. Notable clusters: Amberyl Section IV
zone-command spellings (concepts sound, 2.12 spellings unconfirmed), the
`@charges`/`@runout` firing count in Section I, strict is-lock spelling in
*An Introduction to MUSH Security*, and `timestring()` / `@cost` trigger
semantics in Moe's lessons.
