# Amberyl's MUSH Manual — Introduction (2026 Update)

> **Original:** *Amberyl's MUSH Manual*, Version 2.008 — Introduction and table of contents, by Lydia Leong ("Amberyl"), © 1993–1995. Written for TinyMUSH 2.2.1 / 2.0.10p5, PennMUSH 1.50p12, and the MudCore starter database.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/!Amberyl_s MUSH Manual/Introduction.txt` (HEAD 2b0ec72).
> **This file:** 2026 update by Vael for Billy Mott (Daemon213), 2026-11-28. Fresh wording throughout; original credited, not reproduced in bulk.

---

## 1. What this manual is

This is a tutorial manual for people who play on, build for, code for, or run a MUSH-family text game. It teaches by explanation and worked example: how to move and talk, how objects and attributes work, how to build a connected grid, how to program in softcode, how to apply that programming to vehicles and complex systems, how to administer a game, and — in the final section — how to write code that is efficient and maintainable rather than merely functional.

It is **not** a replacement for your server's help files. Help is the reference: exact syntax, every switch, every flag. This manual is the course that makes the reference readable. When the two disagree, trust help for syntax and this manual for method — and if you are on TinyMUX 2.12 while a passage was carried over from a TinyMUSH-era habit, watch for the platform notes in §4.

## 2. A short history, brought up to date

MUSH — Multi-User Shared Hallucination — descends from the MUD family of multi-user text worlds. The early TinyMUD lineage split into social, creative branches where the point was not only to play in a world but to *extend* it: players could create objects, describe rooms, and program behaviour in an in-game language (softcode) interpreted by the server. TinyMUSH, PennMUSH, TinyMUX, and their relatives are the mature forms of that idea.

Three things kept the form alive after graphical games took the mass audience:

1. **Writing as play.** A MUSH scene is improvised prose, written live with other people. No graphics engine mediates it.
2. **Player authorship.** The world is extensible from inside, by the people who inhabit it.
3. **Persistence and community.** A grid, a cast of characters, and years of shared story accrete into something no single session can reproduce.

By 2026 the audience is smaller and more deliberate. People find these games on purpose, often through tabletop RPG, collaborative writing, or fandom communities, and often play on scheduled session nights rather than the all-day idle presence of the 1990s campus era. That changes administration (see Section IV) more than it changes coding: a modern game designs for *sessions* — scheduled scenes, scene-logging tools, clear consent practices — alongside the always-open world.

### The family tree, in one paragraph

TinyMUX is the line this update targets: a TinyMUSH-descended server, long developed for stability, performance, and compatibility with the large body of existing softcode. PennMUSH is its close cousin, independently developed, with its own softcode dialect, function set, and configuration culture; much transfers, some does not. TinyMUSH itself is now largely historical. RhostMUSH and Evennia are other living branches a reader may meet; they are outside this manual's scope except where a note says so. **Rule of thumb:** concepts transfer across the family; exact syntax, flag names, defaults, and function behaviour must always be checked against the server in front of you.

## 3. Map of the manual (2026 edition)

The 2026 update keeps Amberyl's five-section architecture, because it is pedagogically sound: play first, then build, then program, then administer, then refine.

### Section I — Getting Started
Basic commands and objects. Connecting in 2026 (clients, UTF-8, colour, accessibility), looking and examining, communication (say, pose, page, whisper, emits), moving, handling objects, flags and `@set`, attributes and the standard attribute set (`@desc`, `@succ`, `@fail`, and friends), editing attributes, a first character setup, and how the parser thinks. *New in 2026:* a full chapter on clients and accessibility, and consent/OOC-communication norms introduced where communication is taught, not bolted on later.

### Section II — Building and an Introduction to Programming
Creating and connecting rooms (`@dig`, `@open`, `@link`), exit conventions, zones at the builder level, drop-tos and home. Then programming: `%`-substitutions and the stack, action lists and `@trigger`, the queue (`@wait`, `@ps`, `@halt`), decisions with `@switch`, user-defined `$`-commands, and a first set of functions. The falcon worked example from the original tradition is rebuilt in modern style.

### Section III — Programming Applications
Vehicles and enterable objects (entering/leaving, inside descriptions, relays, audible/filter behaviour); complex programming (list functions, `@dolist`, semaphores and timing, security problems in code, debugging); and a QuickStart chapter that restates the whole programming model compactly for readers who learn best from a summary they can annotate.

### Section IV — Wizard's Supplement (Administration)
Privileges, royalty and powers; ownership of objects and attributes; the queue and the database from above; the Master Room; wizard-only communication and messaging; player management from `@pcreate` to `@toad`; dumps, shutdowns, quotas, and money; consistency checking; zones and local control. *Expanded in 2026:* modern operations — VPS hosting, git for softcode, backups and checkpoint discipline, TLS/proxy front ends, logging and privacy, auditing staff power, incident response, and a verification gate before any system is called "done."

### Section V — The Art of Psychocoding
The advanced section, kept under Amberyl's own affectionate name for it. Naming and style; what the parser really does; the switchless, function-driven style; list manipulation as the core skill; building your own functions; formatting; iteration and filtering instead of `@dolist` sprawl; recursion and its limits; efficiency — parameter passing, local registers, queue cycles versus CPU cycles, and pipelining. *Updated in 2026* with TinyMUX 2.12 traps proven in real installs (see §5) and the Daemon Studios efficiency standards, flagged as house practice.

### Wizard Ethics
Kept as its own file, as in the original set, because it is not a subsection of technique. It covers wizard etiquette, the graduated method of player management, privacy, consent, record-keeping, and when *not* to use a power you technically have.

## 4. Platform notes: TinyMUX 2.12 first

- **Primary target:** TinyMUX 2.12. Command and function examples are written for it.
- **PennMUSH notes** appear where a common Penn behaviour differs — for example in some function names, attribute-flag handling, channel systems, and configuration. Penn readers should treat un-noted examples as *probably* transferable, then verify.
- **TinyMUSH notes** appear mainly as archaeology: if you are porting 1990s code (much of Billy's repository is exactly that), the note tells you what the old code assumed.
- **UNVERIFIED flags.** Any syntax the updater could not confirm for 2.12 is marked **UNVERIFIED** in place. Test it on a scratch database. Do not paste UNVERIFIED code into a live game.
- **Starter databases.** The original leaned on the MudCore starter DB for its global commands. The modern equivalents in Billy's world are the SGP starter layout and game-specific global packages. This manual therefore teaches the *pattern* of a global command (one dedicated object in the Master Room, a `$`-command, help included) rather than assuming one universal package — and flags Daemon Studios house rules where they apply.

## 5. TinyMUX 2.12 traps this manual will keep warning you about

These are proven on Billy's own 2.12 installs and are flagged again wherever they bite:

- In `$`-command patterns, use plain capturing groups; non-capturing groups `(?:…)` can silently break matching.
- Local registers are single characters, `%qa`–`%qz`. A multi-character register name silently kills a command.
- `@switch` case values are not evaluated; only the switch-value position is. A branch that "never fires" is suspect for this first.
- Do not nest `@switch` inside `@switch` braces; prefer one flat output command with `ifelse()` inside its argument.
- Bulk installs must be paced (about 0.45 seconds per command is proven) and checkpointed; faster silently loses or duplicates commands.
- After any `@chown`, restore what `@chown` strips: it sets HALTED and removes INHERIT, so chown → unhalt → restore-INHERIT is one unit of work.

Exact details live in the relevant chapters; the list is here so a returning coder sees early that 2.12 has its own folklore now, just as 2.2 did.

## 6. Conventions used in this update

- `monospace` is for things you type, things the server prints, commands, flags, functions, and attribute names.
- Object numbers like `#1234` in examples are **example dbrefs**, invented for the example and labelled as such. Your numbers will differ; never hard-code an example dbref into real code — look the real object up, and expect a remap pass when porting any package that arrives with dbrefs baked in.
- **Daemon Studios house standard** marks Billy's rules for his games. **Platform note** marks a server difference. **UNVERIFIED** marks unconfirmed syntax.
- Examples favour clarity over cleverness in Sections I–III and efficiency over clarity in Section V — deliberately, so you can feel the difference.

## 7. How the revisions worked, then and now

Amberyl revised this manual ten times between 1993 and 1995, each time correcting errors, expanding the advanced material readers asked for, and documenting a moving server. That is the right model for a living manual, and the 2026 update adopts it explicitly: this set is versioned (2026, for TinyMUX 2.12), dated on every file, and kept in Billy's repository under version control so corrections arrive as commits with reasons, not as silently replaced files. If you find an error, the useful report is the same one Amberyl asked for in 1995, updated: name the server and version, the file and section, what you typed, what happened, and what you expected.

The original closed its introduction by thanking contributors by weaving their names into examples. This update keeps its examples fictional and clearly labelled instead — a small modern change, made because games now rightly treat players' names and characters as theirs, not as material.

Welcome to the manual. Section I starts where every player starts: alone, in a room, typing `look`.

— Vael, 2026-11-28
