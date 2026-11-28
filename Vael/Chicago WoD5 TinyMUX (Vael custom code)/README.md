# Chicago WoD5 TinyMUX — Vael custom code export

Custom softcode written by **Vael** for Billy's Chicago WoD5 TinyMUX
("Chicago by Night", TinyMUX 2.12.0.10, port 4203) — exported per Billy's
standing rule (BUILD-BRIEF §10) so the code lives in his own repository
alongside his MUSH code collection, refreshed as new tranches land.

- **Export date:** 2026-11-28
- **Source:** the game's own checkpoint `hidden_files/checkpoint-tranchea-final`
  (gdbm pair + struct, post-@dump 2026-11-28 08:00 UTC), unloaded offline
  with the server's `db_unload`. The live server was not touched.
- **Coverage:** Phase 1 WoD5 engine, Phase 2 grid code, Phase 3 W5/H5 data
  tables (inside the Data Dictionary), and Command Suite Tranche A.
  **Tranche B (Kindred) was building in the live game at export time and
  is NOT in this export** — it will be added on the next refresh, as will
  each later tranche. The checkpoint predates nothing else in scope.

## Homes (same files, two places)

- **Google Drive:** `MUX Stuff` → `code` → **Vael** →
  `Chicago WoD5 TinyMUX (Vael custom code)`
  (code folder id `1c6720dX3rqUPKnR_AmIJOm29LnZs-gcP`; Vael folder id
  `1_C7dm4naTsoa5EVIfoJ5HYNnXgjCV8sC`; export folder id
  `1opxIHeuXzT1yrYLgPwGWE1FGkgtRdJDf`)
- **GitHub:** `Daemon213/code_repository`, branch `main`, path
  `Vael/Chicago WoD5 TinyMUX (Vael custom code)/` — **complete**
  (first export committed 2026-11-28, commit `6e3742d`).
- **Drive status 2026-11-28:** the folder structure above was created,
  but the file uploads themselves are **pending — Billy's Drive account
  is over its storage quota** (Google returns `storageQuotaExceeded`),
  so no files could be uploaded yet. The GitHub copy is the complete
  one for now; the Drive files land as soon as quota frees up. See
  CODE-EXPORT-FINDINGS.md in the project folder for the full record.

## Contents

One `.mux` install file per global object (the convention of Billy's code
library: `@create` / `@set` / `&attr` lines, `@@` comments).

### wod5-engine/ — the WoD5 engine (Phase 1 + Phase 3, original)

| File | Object (source dbref) | What it is |
|---|---|---|
| `wdd-12-data-dictionary.mux` | WoD5 Data Dictionary `<wdd>` #12 | All shared data tables: attributes, skills, disciplines, clans, predator types; W5 tribes/auspices/Renown/126 Gifts/43+ Rites/forms; H5 creeds/drives/Edges; XP costs. Data only, no commands. W5/H5 tables are UNVERIFIED pending the core books. |
| `wss-13-stat-setter.mux` | WoD5 Stat Setter `<wss>` #13 | `+cg`-family stat setting and validation. Its STARTUP retains the legacy `wod5set`/`wod5wipe` @function registrations (unused since the Writer pattern replaced them). |
| `wro-14-roller.mux` | WoD5 Roller `<wro>` #14 | `+roll`, `+roll/nh`, `+roll/desp`, `+vs`, `+reroll` (Tranche A extension included). Hunger/Rage/Desperation dice. |
| `wsh-15-sheet.mux` | WoD5 Sheet `<wsh>` #15 | `+sheet` rendering for all templates. |
| `wtr-16-tracks.mux` | WoD5 Tracks `<wtr>` #16 | Health/Willpower/Hunger/Rage tracks, `+hurt`/`+heal`, Humanity stains. |
| `wcg-17-chargen.mux` | WoD5 Chargen `<wcg>` #17 | The `+cg` command family (start/clan/age/predator/check/approve…). |
| `wbf-18-boot-fixups.mux` | WoD5 Boot Fixups `<wbf>` #18 | Boot fixups, the four @flag aliases (approved/unapproved/npc/storyteller), and the system registry. **Re-run its fixups after any server restart.** |
| `wwr-20-writer.mux` | WoD5 Writer `<wwr>` #20 | The write choke-point: global commands validate and read, then `@trigger` the Writer for all stat writes. INHERIT SAFE. |

### grid/ — the Chicago grid code (Phase 2, original)

| File | Object (source dbref) | What it is |
|---|---|---|
| `wgr-172-grid.mux` | WoD5 Grid `<wgr>` #172 | `+map` / `+map <zone>` and the room list. |
| `zp-*-28..34-zone-parent.mux` | Zone Parents #28–#34 | One parent object per zone (OOC & CharGen, Downtown Loop, North, South, West, Collar & Lakefront, Labyrinth); each carries its `grid.zone`. Rooms are parented to these and carry their own `grid.zone`/`canon.*` attrs. |

The 91 grid rooms and 188 exits themselves are game data, not code
objects, and are not exported here — they live in the game database and
its checkpoints. Room descriptions are original prose written for the
game; canon facts are recorded per room in `canon.basis` attrs in-game.

### social-core-tranche-a/ — Command Suite Tranche A (original)

| File | Object (source dbref) | What it is |
|---|---|---|
| `wso-390-social.mux` | WoD5 Social `<wso>` #390 | `+idle`, `+afk`, `+watch` family + the ACONNECT watcher hook. |
| `wxp-391-xp.mux` | WoD5 XP `<wxp>` #391 | `+xp`, `+xp/spend`, `+xp/award` (costs read from `<wdd>` `xp.costs`). |
| `wsj-392-scene.mux` | WoD5 Scene `<wsj>` #392 | `+scene` family, `+pose`, `+emit`, `+queue`. |
| `wwo-393-world.mux` | WoD5 World `<wwo>` #393 | `+time`, `+home`, `+haven` claims (weather tables on-object; Keran-style content adapted, not the 28-object install). |

### jobs-port-adaptations/ — NOT Vael-original

`jobs-port-adaptations.mux` records **only the deliberate edits** Vael
made while porting Billy's own Anomaly Jobs v6.5 + Myrddin's BBS from his
2019–2022 game (the staff-test widening to 4203's `storyteller` flag and
the board-group access widening). The Jobs/BBS systems themselves are
Billy's code and are not re-exported. The SGP starter code is likewise
not included — it is not Vael's.

## Install order (fresh TinyMUX 2.12)

1. `wod5-engine/` in file order (wdd → wss → wro → wsh → wtr → wcg →
   wbf → wwr).
2. `grid/` (zone parents before `<wgr>`), then build/parent rooms.
3. `social-core-tranche-a/` in file order.
4. `jobs-port-adaptations/` only applies on top of a full Anomaly Jobs
   install; it is a delta record, not an install.

**Dbref warning:** the code contains absolute dbref references to the
source game's globals (notably `@trigger #20/…` for the Writer and grid
data references). On a fresh database, create the objects in the order
above starting from an empty db so dbrefs land identically, or remap the
references to your new dbrefs. After any server restart, re-run the
`<wbf>` boot fixups (the four @flag aliases) as God.

## Format notes

- Stored newlines/tabs are written as `%r`/`%t` (the platform's own
  @decompile convention, matching Billy's library files).
- The flatfile encodes non-default attribute ownership inline; that
  prefix has been stripped, and any file where it occurred says so in a
  `@@ NOTE` (reinstalling assigns those attrs to the installer).
- Server-maintained timestamp attrs (CREATED/MODIFIED) are omitted.
- Raw header flag words from the source game are recorded in each file's
  header comment; the `@set` line uses the flags from the project's build
  record. One anomaly is flagged in `wss-13-stat-setter.mux` itself.
