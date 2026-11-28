# Chicago WoD5 TinyMUX — Vael custom code export

Custom softcode written by **Vael** for Billy's Chicago WoD5 TinyMUX
("Chicago by Night", TinyMUX 2.12.0.10, port 4203) — exported per Billy's
standing rule (BUILD-BRIEF §10) so the code lives in his own repository
alongside his MUSH code collection, refreshed as new tranches land.

- **Export date:** 2026-11-28 (refresh — first export earlier the same day)
- **Source:** the game's own checkpoint `hidden_files/checkpoint-tranched-final`
  (gdbm pair + struct, post-Tranche D), unloaded offline with the server's
  `db_unload`. The live server was not touched. Per-tranche deltas were
  computed by diffing the successive tranche checkpoints
  (`tranchea-final` → `trancheb-final` → `swaudit-final` →
  `tranchec-final` → `tranched-final`), also offline.
- **Coverage:** Phase 1 WoD5 engine, Phase 2 grid code, Phase 3 W5/H5 data
  tables (inside the Data Dictionary), Command Suite Tranches A–D, and
  the @switch audit repairs. The base folders (`wod5-engine/`, `grid/`,
  `social-core-tranche-a/`) hold the **full current state** of each object
  as of Tranche D; the tranche folders hold each tranche's **new objects
  in full** plus **delta files** recording exactly what that tranche
  changed on objects that live in earlier folders. The deltas are the
  change record — they are already folded into the refreshed base files,
  so a fresh install needs the base files and the new-object files only.

## Homes (same files, two places)

- **Google Drive:** `MUX Stuff` → `code` → **Vael** →
  `Chicago WoD5 TinyMUX (Vael custom code)`
  (code folder id `1c6720dX3rqUPKnR_AmIJOm29LnZs-gcP`; Vael folder id
  `1_C7dm4naTsoa5EVIfoJ5HYNnXgjCV8sC`; export folder id
  `1opxIHeuXzT1yrYLgPwGWE1FGkgtRdJDf`)
- **GitHub:** `Daemon213/code_repository`, branch `main`, path
  `Vael/Chicago WoD5 TinyMUX (Vael custom code)/` — **complete**
  (first export committed 2026-11-28, commit `6e3742d`; this refresh
  committed on top — see CODE-EXPORT-FINDINGS.md in the project folder).
- **Drive status 2026-11-28:** the folder structure above was created,
  but the file uploads themselves are **pending — Billy's Drive account
  is over its storage quota** (Google returns `storageQuotaExceeded`),
  so no files could be uploaded yet. The GitHub copy is the complete
  one for now and is the copy of record; the Drive files land as soon
  as quota frees up. See CODE-EXPORT-FINDINGS.md in the project folder
  for the full record.

## Contents

One `.mux` install file per global object (the convention of Billy's code
library: `@create` / `@set` / `&attr` lines, `@@` comments), plus one
delta file per patched object per tranche.

### wod5-engine/ — the WoD5 engine (Phase 1 + Phase 3, original)

| File | Object (source dbref) | What it is |
|---|---|---|
| `wdd-12-data-dictionary.mux` | WoD5 Data Dictionary `<wdd>` #12 | All shared data tables: attributes, skills, disciplines, clans, predator types; W5 tribes/auspices/Renown/126 Gifts/43+ Rites/forms; H5 creeds/drives/Edges; XP costs; Tranche B Kindred tables (Blood Potency, feeding, frenzy provocations, torpor, compulsions); Tranche D `set.fields`. Data only, no commands. W5/H5 tables are UNVERIFIED pending the core books. |
| `wss-13-stat-setter.mux` | WoD5 Stat Setter `<wss>` #13 | `+cg`-family stat setting and validation. Its STARTUP retains the legacy `wod5set`/`wod5wipe` @function registrations (unused since the Writer pattern replaced them). Includes the Tranche B/C setter changes in full. |
| `wro-14-roller.mux` | WoD5 Roller `<wro>` #14 | `+roll`, `+roll/nh`, `+roll/desp`, `+roll/disc`, `+vs`, `+reroll`. Hunger/Rage/Desperation dice; impairment wiring (Tranche C) and the `+vs` impairment hook (Tranche D) included in full. |
| `wsh-15-sheet.mux` | WoD5 Sheet `<wsh>` #15 | `+sheet` rendering for all templates (incl. the Tranche C ghoul BOND/VITAE lines). |
| `wtr-16-tracks.mux` | WoD5 Tracks `<wtr>` #16 | Health/Willpower/Hunger/Rage tracks, `+hurt`/`+heal`, Humanity stains; Tranche C `+recover`/`+treat`/`+dying` included in full. |
| `wcg-17-chargen.mux` | WoD5 Chargen `<wcg>` #17 | The `+cg` command family (start/clan/age/predator/check/approve…), incl. the Tranche C ghoul template (`+cg/domitor`). |
| `wbf-18-boot-fixups.mux` | WoD5 Boot Fixups `<wbf>` #18 | Boot fixups, the four @flag aliases (approved/unapproved/npc/storyteller), and the system registry (incl. per-tranche registry entries). **Re-run its fixups after any server restart.** |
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
| `wso-390-social.mux` | WoD5 Social `<wso>` #390 | `+idle`, `+afk`, `+watch` family + the ACONNECT watcher hook; Tranche C `+willpower` display included in full. |
| `wxp-391-xp.mux` | WoD5 XP `<wxp>` #391 | `+xp`, `+xp/spend`, `+xp/award` (costs read from `<wdd>` `xp.costs`). |
| `wsj-392-scene.mux` | WoD5 Scene `<wsj>` #392 | `+scene` family (incl. Tranche D `+scene/moderate`), `+pose`, `+emit`, `+queue`. Scene records stored on the object are runtime data and appear in the file as stored. |
| `wwo-393-world.mux` | WoD5 World `<wwo>` #393 | `+time`, `+home`, `+haven` claims (weather tables on-object; Keran-style content adapted, not the 28-object install). |

### tranche-b-kindred/ — Command Suite Tranche B: Kindred (original)

| File | Object (source dbref) | What it is |
|---|---|---|
| `wki-401-kindred.mux` | WoD5 Kindred `<wki>` #401 | The Vampire command suite: Rouse family, mending, feeding, frenzy/Beast, Stains/Remorse, daysleep/waking/torpor, `+hunger` display. Full object. |
| `wdd-12-tranche-b-delta.mux` | `<wdd>` #12 | 77 new data attrs: Blood Potency chart, feeding sources, frenzy provocation tables, torpor table, clan compulsions. |
| `wss-13-tranche-b-delta.mux` | `<wss>` #13 | New `+rouse` rewrite support (`CMD.ROUSER`, combined `CMD.DISC1` setter/display) and changed `CMD.DISC`/`CMD.HUNGER`/`CMD.ROUSE`. |
| `wro-14-tranche-b-delta.mux` | `<wro>` #14 | New `+roll/disc`; Blood Surge / daywake caps in `+roll` and `+roll/nh`. |
| `wbf-18-tranche-b-delta.mux` | `<wbf>` #18 | Tranche B registry entry. |

### switch-audit-repairs/ — @switch audit (post-Tranche B, original repairs)

Delta files for the 24 Vael-built attrs whose chained `[test]=<literal>`
@switch cases were silently dead on TinyMUX 2.12 (case elements evaluate
to `"<test result>=<literal>"` and never match); all repaired with
value-position / e-chain idioms and branch-proven both ways. Billy's
ported code was scanned read-only and was clean — nothing of his is here.

| File | Object | Changed attrs |
|---|---|---|
| `wro-14-switch-audit-delta.mux` | `<wro>` #14 | `CMD.ROLLNH`, `CMD.VS`, `CMD.ROLLDESP` |
| `wtr-16-switch-audit-delta.mux` | `<wtr>` #16 | 10 attrs: rage checks, Harano/Hauglosk, regen, Desperation/Danger/Despair |
| `wcg-17-switch-audit-delta.mux` | `<wcg>` #17 | 11 attrs: chargen guards (`+cg/start`, clan/tribe/auspice/creed validation, check/approve) |

### tranche-c-ghoul/ — Command Suite Tranche C: Mortal & Ghoul (original)

| File | Object (source dbref) | What it is |
|---|---|---|
| `wgh-408-ghoul.mux` | WoD5 Ghoul `<wgh>` #408 | The Ghoul command suite: `+drink`, `+ghoul`, `+bond`, `+defy` — vitae/bond handling per V5 core pp. 233–234, lazy bond decay. Full object. |
| `wss-13-tranche-c-delta.mux` | `<wss>` #13 | 13 changed attrs: the `#-1` pmatch-wildcard repairs across the setters plus the combined `CMD.DISC1` rewrite. |
| `wro-14-tranche-c-delta.mux` | `<wro>` #14 | New `F.IMPAIR`; impairment hooked into `+roll`/`+roll/nh`/`+roll/disc`; OBJ.HEADER updated. |
| `wsh-15-tranche-c-delta.mux` | `<wsh>` #15 | `+sheet` / `+sheet`-target `#-1` repairs (ghoul BOND/VITAE lines ride these). |
| `wtr-16-tranche-c-delta.mux` | `<wtr>` #16 | New `+recover`, `+treat`, `+dying` family; `+hurt`/`+heal` conversion hooks (V5 core pp. 126–127). |
| `wcg-17-tranche-c-delta.mux` | `<wcg>` #17 | New `+cg/domitor`; ghoul branch in `+cg/start` and `+cg/check`. |
| `wbf-18-tranche-c-delta.mux` | `<wbf>` #18 | Tranche C registry entry. |
| `wso-390-tranche-c-delta.mux` | `<wso>` #390 | New `+willpower` display. |
| `wwo-393-tranche-c-delta.mux` | `<wwo>` #393 | `+home`/claim `#-1` repair. |

### tranche-d-staff/ — Command Suite Tranche D: Staff / game layer (original)

| File | Object (source dbref) | What it is |
|---|---|---|
| `wst-19-staff.mux` | WoD5 Staff `<wst>` #19 | The staff suite: `+set`, the `+npc` family, `+bring`/`+goto`, `+theme/list` (theme data on-object). Full object. Dbref #19 was recycled from the purged scratch player ProofOne. |
| `wdd-12-tranche-d-delta.mux` | `<wdd>` #12 | New `set.fields` (the staff-settable field list for `+set`). |
| `wro-14-tranche-d-delta.mux` | `<wro>` #14 | `+vs` impairment hook (deferred from Tranche C, wired here). |
| `wbf-18-tranche-d-delta.mux` | `<wbf>` #18 | Tranche D registry entry. |
| `wsj-392-tranche-d-delta.mux` | `<wsj>` #392 | New `+scene/moderate`; `+pose` change. (Scene records created in testing are runtime data — in the full base file, excluded here.) |
| `channel-lock-394-tranche-d-delta.mux` | Channel Lock - Staff #394 | The channel-lock audit fix: the Staff channel's LOCK/LENTER/LUSE changed from `(#1)` to evaluation locks calling the new `FN.STAFFGATE`, so storyteller-flagged staff can join. This lock object was never base-exported; the file is the complete record of the change. |

### jobs-port-adaptations/ — NOT Vael-original

`jobs-port-adaptations.mux` records **only the deliberate edits** Vael
made while porting Billy's own Anomaly Jobs v6.5 + Myrddin's BBS from his
2019–2022 game (the staff-test widening to 4203's `storyteller` flag and
the board-group access widening). The Jobs/BBS systems themselves are
Billy's code and are not re-exported. The SGP starter code is likewise
not included — it is not Vael's.

## Install order (fresh TinyMUX 2.12)

1. `wod5-engine/` in file order (wdd → wss → wro → wsh → wtr → wcg →
   wbf → wwr). These files are the current post-Tranche-D state; the
   tranche deltas below are already folded in.
2. `grid/` (zone parents before `<wgr>`), then build/parent rooms.
3. `social-core-tranche-a/` in file order.
4. New objects from the tranche folders: `tranche-b-kindred/wki-401-kindred.mux`,
   `tranche-c-ghoul/wgh-408-ghoul.mux`, `tranche-d-staff/wst-19-staff.mux`
   (and the #394 lock fix if you recreate the channel lock objects).
5. `jobs-port-adaptations/` only applies on top of a full Anomaly Jobs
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
- Server-maintained timestamp attrs (CREATED/MODIFIED) are omitted, as
  is the server-internal NEWOBJS array where present.
- Raw header flag words from the source game are recorded in each file's
  header comment; the `@set` line uses the flags from the project's build
  record. One anomaly is flagged in `wss-13-stat-setter.mux` itself.
- Delta files list runtime data attrs changed in the same window
  (last-roll storage, scene records, the Writer staging buffer) in their
  headers and exclude them — they are not code.
