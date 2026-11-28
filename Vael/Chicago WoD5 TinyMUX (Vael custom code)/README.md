# Chicago WoD5 TinyMUX — Vael custom code export

Custom softcode written by **Vael** for Billy's Chicago WoD5 TinyMUX
("Chicago by Night", TinyMUX 2.12.0.10, port 4203) — exported per Billy's
standing rule (BUILD-BRIEF §10) so the code lives in his own repository
alongside his MUSH code collection, refreshed as new tranches land.

- **Export date:** 2026-11-28 (refresh — first export earlier the same day)
- **Source:** the game's own checkpoint `hidden_files/checkpoint-rep1-final`
  (gdbm pair + struct, post-REP-1), unloaded offline with the server's
  `db_unload`. The live server was not touched. Per-tranche deltas were
  computed by diffing the successive tranche checkpoints
  (`tranchea-final` → `trancheb-final` → `swaudit-final` →
  `tranchec-final` → `tranched-final` → `gridexpand-final` →
  `trancheef-final` → `rep1-final`), also offline.
- **Coverage:** Phase 1 WoD5 engine, Phase 2 grid code, Phase 3 W5/H5 data
  tables (inside the Data Dictionary), Command Suite Tranches A–F, the
  @switch audit repairs, the GRID-EXPAND-1 Succubus Labyrinth build-out
  with the EXITS-1 door locks, and the REP-1 Reputation + Notoriety
  system. The base folders (`wod5-engine/`, `grid/`,
  `social-core-tranche-a/`) hold the **full current state** of each object
  as of REP-1; the tranche folders hold each tranche's **new objects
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

The grid rooms and exits themselves are game data, not code
objects, and are not exported here — they live in the game database and
its checkpoints (101 grid rooms / 214 exits as of GRID-EXPAND-1, which
added the 10-room Succubus Labyrinth cluster). Room descriptions are original prose written for the
game; canon facts are recorded per room in `canon.basis` attrs in-game.
Code that lives *on* exits (the `FN.DOOR` evaluation locks) is recorded
in the `grid-expand/` and `rep1/` delta record files.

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

### grid-expand/ — GRID-EXPAND-1: Succubus Labyrinth + EXITS-1 door locks (original)

| File | Object (source dbref) | What it is |
|---|---|---|
| `gdl-409-door-locks.mux` | Grid Door Locks `<gdl>` #409 | The staff-settable door toggles (`door.<name>` attrs, all default open) read by the `FN.DOOR` evaluation locks on the gated exits. Staff close a door with `&door.<name> #409=0`. Full object. |
| `wgr-172-grid-expand-delta.mux` | `<wgr>` #172 | `ROOMS.LIST` extended with the 10 Labyrinth rooms (#410–#419); OBJ.HEADER updated (97 public rooms). |
| `wbf-18-grid-expand-delta.mux` | `<wbf>` #18 | GRID-EXPAND registry entry. |
| `exit-fn-door-grid-expand-delta.mux` | Exits #114, #121, #157, #225, #307 | Record file: the `FN.DOOR` evaluation locks EXITS-1 put on the five gated exits (VIP door, Blue Velvet, Chantry, Penthouse, Forge Estate), calling the `<gdl>` toggles. Exits are game data; this is the complete record of the code change. Two of these exits were later composed with REP-1 gates — see `rep1/grid-hooks-rep1-delta.mux`. |

### tranche-ef/ — Command Suite Tranches E–F: Garou & Hunter, with the §22 consent gate (original)

Step zero of this tranche is the BUILD-BRIEF §22 gate: ghouling and the
Embrace require the target's explicit consent **and** staff approval
before anything changes.

| File | Object (source dbref) | What it is |
|---|---|---|
| `wcon-446-consent.mux` | WoD5 Consent `<wcon>` #446 | The consent + staff-approval gate: `+ghoul/make`, `+embrace`, the `+consent` family (list/accept/decline/cancel/approve/deny). Consent auto-files an Anomaly job; only staff approval executes the transformation, through Writer #20; decline/expiry files nothing and logs nothing against anyone. Also serves chargen (`tr.cgdom`). Full object as built (state at `trancheef-final`). |
| `wga-447-garou.mux` | WoD5 Garou `<wga>` #447 | The Garou play suite: `+gift/use` (Rage dice, Rage-check and Willpower costs, DATA-MISSING pool/cost refusals flagged), `+rite/use`, `+renown`, staff `+rage/frenzy` + `/end`. Full object. W5 data UNVERIFIED pending the core book. |
| `whu-448-hunter.mux` | WoD5 Hunter `<whu>` #448 | The Hunter play suite: `+edge/use` (default Difficulty 4), `+drive` / `+drive/check`, the `+cell` family (create/join/approve/leave with Desperation/Danger sync and founder succession), bare `+danger` display. Full object. H5 data UNVERIFIED pending the core book. |
| `wro-14-tranche-ef-delta.mux` | `<wro>` #14 | `F.IMPAIR` alteration: frenzied characters ignore the Health impairment branch (V5 p. 219); Garou in frenzy also ignore the Willpower branch. |
| `wcg-17-tranche-ef-delta.mux` | `<wcg>` #17 | Chargen consent routing: `+cg/domitor` triggers the `<wcon>` gate for PC domitors (staff/NPC domitors are covered by chargen approval); `+cg/start` initialises `cg.domitorconsent`; the ghoul case of `F.CHECKEM2` enforces it. |
| `wbf-18-tranche-ef-delta.mux` | `<wbf>` #18 | Tranche E–F registry entry. |
| `wst-19-tranche-ef-delta.mux` | `<wst>` #19 | `THEME.HELP` updated (help topics 104 → 107: the new E–F topics). |
| `wss-13-tranche-ef-delta.mux` | `<wss>` #13 | Removal only: `CMD.RENOWN0` retired (the bare `+renown` setter form); recorded as an `@wipe` line. |
| `wtr-16-tranche-ef-delta.mux` | `<wtr>` #16 | Removal only: `CMD.DANGER0` retired (bare `+danger` display moved to `<whu>`); recorded as an `@wipe` line. |

### rep1/ — REP-1: Reputation + Notoriety (original)

Per REP-NOTORIETY-SPEC.md, with the §6 decisions Q1–Q7 as delegated:
players only *file reports*; only staff move meters; every change is
append-logged on the character.

| File | Object (source dbref) | What it is |
|---|---|---|
| `wrep-450-reputation.mux` | WoD5 Reputation `<wrep>` #450 | The whole system on one object: 11 factions (court, anarch, lasombra, ministry, hecata, chantry, street, cpd, cityhall, media, faith — the Garou sept and FIRSTLIGHT are deliberately NOT factions), Reputation −5…+5 with label tables, Fame in two scopes 0–5, Notoriety 0–10 with weekly decay to a floor, zone heat, the event tables, threshold effects, door gates (`f.doorok`), and the camera sweep (`tr.camloop`). All meter writes route through `tr.apply` and Writer #20. Label/band/Fame tables are plain data attrs so the KNOW system can read them live. Full object; runtime state stored on the object (seeded-player index, zone heat, sweep pointer) appears as stored. Dbref #450 was recycled from a purged E–F test fixture. |
| `rep-bucket-449-delta.mux` | REP bucket #449 | Configuration record for the Anomaly Jobs REP bucket REP-1 created (access/priority/turnaround/hooks). The bucket object itself is part of Billy's Jobs port; only this configuration is Vael's. Dbref recycled from a purged E–F test fixture. |
| `wro-14-rep1-delta.mux` | `<wro>` #14 | `+roll` / `+vs` reputation reminder hooks (`f.remind` call appended). |
| `wsh-15-rep1-delta.mux` | `<wsh>` #15 | `+sheet` STANDING block (reputation/Fame/Notoriety display). |
| `wcg-17-rep1-delta.mux` | `<wcg>` #17 | `+cg/approve` reputation seeding hook (seeds exactly once at approval; Caitiff Suspect rule included). |
| `wbf-18-rep1-delta.mux` | `<wbf>` #18 | REP-1 registry entry. |
| `wsj-392-rep1-delta.mux` | `<wsj>` #392 | New `+scene/close` family with the scene-close reputation reminder. (The scene record created in REP-1 testing is runtime data — in the full base file, excluded here.) |
| `wcon-446-rep1-delta.mux` | `<wcon>` #446 | One attr as stored: an `FN.DOOR` constant that appeared on the Consent object during REP-1 door-gate testing (residue, not part of the gate design — recorded honestly). |
| `grid-hooks-rep1-delta.mux` | Exits #112, #114, #156, #295 (+ #157); 13 rooms | Record file: the REP-1 door gates — `FN.DOOR` evaluation locks calling `<wrep>` `f.doorok`, composed with the `<gdl>` toggles where those exist (Elysium refuses −3 / admits −2, VIP refuses −2 / admits +3, Chantry gate moved to the real entrance #156) — and `GRID.CAMERAS=1` on the 13 camera rooms the sweep records. |

### jobs-port-adaptations/ — NOT Vael-original

`jobs-port-adaptations.mux` records **only the deliberate edits** Vael
made while porting Billy's own Anomaly Jobs v6.5 + Myrddin's BBS from his
2019–2022 game (the staff-test widening to 4203's `storyteller` flag and
the board-group access widening). The Jobs/BBS systems themselves are
Billy's code and are not re-exported. The SGP starter code is likewise
not included — it is not Vael's.

## Install order (fresh TinyMUX 2.12)

1. `wod5-engine/` in file order (wdd → wss → wro → wsh → wtr → wcg →
   wbf → wwr). These files are the current post-REP-1 state; the
   tranche deltas below are already folded in.
2. `grid/` (zone parents before `<wgr>`), then build/parent rooms.
3. `social-core-tranche-a/` in file order.
4. New objects from the tranche folders: `tranche-b-kindred/wki-401-kindred.mux`,
   `tranche-c-ghoul/wgh-408-ghoul.mux`, `tranche-d-staff/wst-19-staff.mux`
   (and the #394 lock fix if you recreate the channel lock objects),
   `grid-expand/gdl-409-door-locks.mux`,
   `tranche-ef/wcon-446-consent.mux`, `tranche-ef/wga-447-garou.mux`,
   `tranche-ef/whu-448-hunter.mux`, `rep1/wrep-450-reputation.mux`
   (plus the REP bucket configuration in `rep1/rep-bucket-449-delta.mux`
   on top of the Jobs install, and the `FN.DOOR` / `GRID.CAMERAS`
   records applied to the grid exits and rooms they name).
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
