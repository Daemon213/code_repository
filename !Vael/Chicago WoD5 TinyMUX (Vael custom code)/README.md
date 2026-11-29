# Chicago WoD5 TinyMUX — Vael custom code export

Custom softcode written by **Vael** for Billy's Chicago WoD5 TinyMUX
("Chicago by Night", TinyMUX 2.12.0.10, port 4203) — exported per Billy's
standing rule (BUILD-BRIEF §10) so the code lives in his own repository
alongside his MUSH code collection, refreshed as new tranches land.

- **Export date:** 2026-11-29 (refresh — first export 2026-11-28)
- **Source:** the audited checkpoint flatfile (post-FINAL-AUDIT, 1081
  objects), unloaded offline with the server's `db_unload`. The live
  server was not touched. Per-pass deltas were computed by diffing the
  successive checkpoint unloads (`rep1-final` → `know` → `postknow` →
  `fc` → `helpaudit` → `cs` → `vesper` → `census` → `loop` → `block37`
  → `rtc` → `rtc-reskin` → `interiors` → `seal` → `buildings` →
  `packfix` → `griddyn1` → `staffnexus` → `griddyn` → audited), also
  offline. The converter was re-validated against the previous export
  before use (26/28 full files byte-identical; the 2 exceptions are
  exactly their documented delta files).
- **Coverage:** everything through REP-1 (see the tranche folders) plus
  the post-REP-1 passes: KNOW, FC, HELP-AUDIT, CS (city systems),
  CENSUS, LOOP (downtime), BLOCK37, RTC + RTC-RESKIN, INTERIORS
  (Places), BUILDINGS, SEAL-OPENING, PACKAGING-FIX, GRID-DYN (Keran
  weather/time + dynamic descriptions), STAFF-NEXUS (rooms only — no
  code changes), and the FINAL-AUDIT. The base folders (`wod5-engine/`,
  `grid/`, `social-core-tranche-a/`) hold the **full current state** of
  each object as of the audited checkpoint; the pass folders hold each
  pass's **new objects in full** plus **delta files** recording exactly
  what that pass changed on objects that live in earlier folders. The
  deltas are the change record — they are already folded into the
  refreshed base files, so a fresh install needs the base files and the
  new-object files only.

## Homes (same files, two places)

- **Google Drive:** `MUX Stuff` → `code` → **Vael** →
  `Chicago WoD5 TinyMUX (Vael custom code)`
  (code folder id `1c6720dX3rqUPKnR_AmIJOm29LnZs-gcP`; Vael folder id
  `1_C7dm4naTsoa5EVIfoJ5HYNnXgjCV8sC`; export folder id
  `1opxIHeuXzT1yrYLgPwGWE1FGkgtRdJDf`)
- **GitHub:** `Daemon213/code_repository`, branch `main`, path
  `!Vael/Chicago WoD5 TinyMUX (Vael custom code)/` — **complete**
  (the folder lived at `Vael/…` until 2026-11-29, when Billy moved it
  under `!Vael/`; the export now publishes to the `!Vael/` path)
  (first export committed 2026-11-28, commit `6e3742d`; refreshed
  since — see CODE-EXPORT-FINDINGS.md in the project folder).
- **Drive status 2026-11-29:** the folder structure above was created,
  but the file uploads themselves are **pending — Billy's Drive account
  is over its storage quota** (Google returns `storageQuotaExceeded`),
  so no files could be uploaded yet. The GitHub copy is the complete
  one for now and is the copy of record; the Drive files land as soon
  as quota frees up. See CODE-EXPORT-FINDINGS.md in the project folder
  for the full record.

## Contents

One `.mux` install file per global object (the convention of Billy's code
library: `@create` / `@set` / `&attr` lines, `@@` comments), plus one
delta file per patched object per pass.

### Base folders (full current state, refreshed every export)

- `wod5-engine/` — the WoD5 engine: `<wdd>` #12 data dictionary,
  `<wss>` #13 stat setter, `<wro>` #14 roller, `<wsh>` #15 sheet,
  `<wtr>` #16 tracks, `<wcg>` #17 chargen (now incl. the FINAL-AUDIT
  `+cg/queue` / `+cg/submit` application flow), `<wbf>` #18 boot
  fixups + the system registry (one `REGISTRY.*` entry per pass),
  `<wwr>` #20 Writer (incl. FINAL-AUDIT stage logging).
- `grid/` — `<wgr>` #172 grid object + the seven zone parents
  #28–#34 (now carrying the GRID-DYN `HEAR-WEATHER-EMITS=0` /
  `HEAR-TIDE-EMITS=0` enforcement attrs).
- `social-core-tranche-a/` — `<wso>` #390, `<wxp>` #391, `<wsj>` #392
  scene (the REP-1 `+scene/close` family was retired by the
  FINAL-AUDIT — see `post-rep1-deltas/`), `<wwo>` #393 world (its
  `+time` now defers to Keran; the old command survives as
  `CMD.TIME.LEGACY` — see `grid-dyn/`).

### Earlier pass folders (unchanged this refresh)

`tranche-b-kindred/`, `switch-audit-repairs/`, `tranche-c-ghoul/`,
`tranche-d-staff/`, `grid-expand/`, `tranche-ef/`, `rep1/`,
`jobs-port-adaptations/` — as described in the previous README and in
CODE-EXPORT-FINDINGS.md. Their full-object files keep their pass-era
state; later changes to those objects are in the newer pass folders.

### Post-REP-1 pass folders (new this refresh)

| Folder | What it holds |
|---|---|
| `know/` | `<wkno>` #459 Knowledge system, full; deltas for `<wsh>` (sheet hook), `<wst>` (help topics), `<wbf>` (registry), `<wdd>` (POSTKNOW formula data). |
| `fc/` | `<wfc>` #453 Featured Characters, full; `<wbf>` registry delta. The 18 canon NPC players and the FC room are game data, not exported. |
| `help-audit/` | `<wst>` delta: THEME.HELP / THEME.NEWS topic-list repairs from the help completeness audit. (Help *texts* are game text files, not database objects.) |
| `city-systems/` | CS full objects: `<wec>` #479 Economy, `<wge>` #483 Gear, `<wsv>` #485 Shops, `<wvh>` #486 Vehicles, `<wha>` #490 Housing; deltas for `<wdd>` (the 41 CAT./CATV. catalogue attrs), `<wro>`, `<wsh>`, `<wtr>`, `<wcg>`, `<wst>`, `<wbf>`. The housing unit rooms are game data, not exported. |
| `census/` | `<wcen>` #481 Census (`+census`, live counts), full; `<wbf>`/`<wst>` deltas; the PACKAGING-FIX repairs to `<wsv>`/`<wge>` that landed in this window. |
| `loop/` | `<wdt>` #487 Downtime loop, full; deltas for `<wec>` (accrual hook), `<wsh>`, `<wst>`, `<wbf>`. |
| `block37/` | Deltas only (the Block 37 rooms/exits are game data): `<wbf>` registry, `<wgr>` room list, `<gdl>` new door toggles. |
| `rtc/` | Deltas only (the RTC Great Lakes / Fort Sheridan rooms are game data): `<wbf>`, `<wgr>`, `<gdl>` for RTC and for RTC-RESKIN. |
| `places/` | `<wpl>` #963 Places system, full; `<wbf>` registry delta; `<wgr>` delta (Mausoleum); `places-venues-record.mux` accounting for the 24 per-venue Places data objects (not exported in full). |
| `buildings/` | Deltas only (hotel/housing rooms are game data): `<wbf>`, `<wgr>`, `<gdl>` hotel door toggles. |
| `seal-opening/` | `<wbf>` REGISTRY.SEAL delta + `caine-1-startup-record.mux`: the complete record of the one change made to #1 during the seal opening (the @flag aliases appended to its STARTUP). #1 itself is never exported; no password material is recorded. |
| `grid-dyn/` | GRID-DYN, the dynamic-description programme. **Keran engine (ADAPTED — Keran's Weather and Time by Keran, installed/adapted by Vael):** the 16 engine objects #1017–#1032 and 11 room parents/grandparents #1033–#1043, in full, AUTHOR/VERSION attrs retained. **Desc-parent instances (ORIGINAL — Vael):** the 20 per-zone instances #1057–#1076, in full. Plus deltas: `<wwo>` +time hand-over, `<wbf>` registry/fixup notes, the zone-parent HEAR-* record. |
| `post-rep1-deltas/` | PACKAGING-FIX + FINAL-AUDIT deltas for objects homed in older folders: `<wga>` #447 gift-use repairs; `<wcg>` #17 application queue/submit; `<wwr>` #20 stage logging; `<wsj>` #392 scene-close retirement (@wipe); `<wst>` #19 news topics. |

STAFF-NEXUS built rooms/exits only and changed no code object, so it
has no folder; it is accounted for in the inventory
(`hidden_files/deliverables-work/d3-inventory.md` in the project).

## Install order (fresh TinyMUX 2.12)

1. `wod5-engine/` in file order (wdd → wss → wro → wsh → wtr → wcg →
   wbf → wwr). These files are the current audited state; the pass
   deltas below are already folded in.
2. `grid/` (zone parents before `<wgr>`), then build/parent rooms.
3. `social-core-tranche-a/` in file order.
4. New objects from the pass folders, in pass order: `tranche-b-kindred/wki-401-kindred.mux`,
   `tranche-c-ghoul/wgh-408-ghoul.mux`, `tranche-d-staff/wst-19-staff.mux`,
   `grid-expand/gdl-409-door-locks.mux`, `tranche-ef/` (wcon/wga/whu),
   `rep1/wrep-450-reputation.mux`, `know/wkno-459-knowledge.mux`,
   `fc/wfc-453-featured-characters.mux`, `city-systems/` (wec/wge/wsv/
   wvh/wha), `census/wcen-481-census.mux`, `loop/wdt-487-downtime.mux`,
   `places/wpl-963-places.mux`, then `grid-dyn/` (Keran engine things,
   Keran parents, then the desc-parent instances — the instances are
   `@dig` room parents parented to the zone parents; reparent grid
   rooms to them per GRID-DYN-FINDINGS.md).
5. `jobs-port-adaptations/` only applies on top of a full Anomaly Jobs
   install; it is a delta record, not an install.

**Dbref warning:** the code contains absolute dbref references to the
source game's globals (notably `@trigger #20/…` for the Writer, the
Keran engine references #1017/#1021/#1030/#1032, and grid data
references). On a fresh database, create the objects in the order
above starting from an empty db so dbrefs land identically, or remap
the references to your new dbrefs. After any server restart, re-run
the `<wbf>` boot fixups (the four @flag aliases) as God, and the three
Keran @function installs recorded in `FIXUP.FUNCTIONS` on `<wbf>`
(they are runtime state on TinyMUX 2.12 — see `grid-dyn/`).

## Format notes

- Stored newlines/tabs are written as `%r`/`%t` (the platform's own
  @decompile convention, matching Billy's library files).
- The flatfile encodes non-default attribute ownership inline; that
  prefix has been stripped, and any file where it occurred says so in a
  `@@ NOTE` (reinstalling assigns those attrs to the installer). On
  base files regenerated each refresh, the NOTE count is the count
  from the file's first export (prior-refresh practice, kept).
- Server-maintained timestamp attrs (CREATED/MODIFIED) are omitted, as
  is the server-internal NEWOBJS array where present.
- Raw header flag words from the source game are recorded in each
  file's header comment; the `@set` line uses the flags from the
  project's build record. The Keran objects and desc-parent instances
  carry **no** `@set` line, deliberately: they shipped with no INHERIT
  flag and their raw flag words are recorded in their headers instead.
  Room-parent objects are created with `@dig` and chained with
  `@parent` lines.
- Delta files list runtime data attrs changed in the same window
  (last-roll storage, scene records, the Writer staging buffer,
  economy/downtime DIAG.* tick stamps, counters) in their headers and
  exclude them — they are not code.
- The grid rooms and exits themselves are game data, not code
  objects, and are not exported here — they live in the game database
  and its checkpoints (278 rooms / 551 exits at the audited
  checkpoint). Code that lives *on* exits and rooms (door locks,
  desc-parent chains, camera flags) is recorded in the delta/record
  files.
