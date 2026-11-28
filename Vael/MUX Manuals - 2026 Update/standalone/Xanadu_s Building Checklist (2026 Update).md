# Xanadu's Building Checklist — 2026 Update

> **Credit block**
> - Original: *Xanadu's Building Checklist* — originally a TinyTIM help topic, "Xanadu, or Why People Generally Don't Visit Your Laundry Room"
> - Original author: Xanadu (TinyTIM)
> - Source: Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/Xanadu_s Building Checklist.txt`
> - 2026 update by Vael for Billy Mott (Daemon213)
> - Date: 2026-11-28
> - This is a new manual in fresh wording on the same topic and scope. It is not a reprint of the original. Short command syntax and help-style examples are shown for teaching; the prose is new.
> - Platform: TinyMUX 2.12 first. Where PennMUSH or TinyMUSH differ, the difference is flagged. Anything not verified against a running TinyMUX 2.12 server is flagged **UNVERIFIED**.
> - **Form note:** the original was a prose essay in checklist clothing. This update is what its title always promised — a working checklist. Tick items off, in order, per room / per area / per tranche. Items marked **[GATE]** fail the build if unchecked.

---

## How to use this checklist

- **Per room:** Sections 1–6. No room ships with an unchecked [GATE] item.
- **Per area / tranche:** Sections 7–9, plus the verification walk in Section 10.
- **Before opening / handover:** Section 10 in full, and Section 11 signed off by a second person.
- Keep the ticked copy with the build's findings file. An unticked checklist found later is a finding, not a formality.
- Items flagged *Daemon Studios house standard* are Billy's rules for his games (from `~/MUX-STANDARDS.md`). Other games: adopt, adapt, or consciously decline them — but decide, don't drift.

**The Xanadu principle, in one line, before the boxes:** a place built only for its builder, filled with rooms that exist because digging them was easy, will be visited once and never again. Every item below is that sentence made checkable.

---

## 0. Before you dig anything

- [ ] I can state, in one sentence, what this place is *for*: who comes here, and what happens here that cannot happen somewhere already built.
- [ ] I have checked whether the game already has a place that does this job. (If yes: extend it, or write down why a second one is justified.)
- [ ] I know whether I am building for **other people to visit** or as a private space — and the build matches that answer. Private shorthand in a public place is a defect; public polish in a private room is my own time to spend.
- [ ] I have a plan on paper / in a file first: rooms as boxes, exits as lines, one line per room saying what it is for. *(The original's advice, unchanged in substance: sketch it outside the game. A plan on paper survives a lost evening; twenty empty rooms in the database just embarrass everyone.)*
- [ ] I know my quota budget for this build, and the plan fits inside it with room to spare.
- [ ] I have read the game's building policy (grid standards, theme rules, approval process) *before* digging, not after.
- [ ] **[GATE]** No room in the plan exists "because the building felt like it should have one." Every planned room has a stated purpose from the first item on this list.

## 1. Purpose and place in the whole

- [ ] Every room contributes something distinct: a function, a mood, a piece of information, a route — at least one, named in the plan.
- [ ] No room is filler between two real rooms when an exit would do. (If the corridor has nothing in it, nothing to learn from it, and no choice in it, it is an exit wearing a room's quota.)
- [ ] No duplicate rooms: two rooms with the same purpose and near-identical descriptions have been merged, or the difference between them is written down and visible to a visitor.
- [ ] The area reads as a whole: a visitor can tell, within three rooms, what kind of place this is and who it belongs to (a faction, a business, a household, a neighbourhood).
- [ ] Scale matches purpose: a bedsit is not twelve rooms; a spaceport is not two. Size is a claim about importance — make it honestly.

## 2. Descriptions — every room, no exceptions

- [ ] **[GATE]** Every room has a description. IC, OOC, staff, chargen, utility — no category exempt. An undescribed room fails this build. *(Daemon Studios house standard, MUX-STANDARDS §9.)*
- [ ] The description gives a visitor, on first reading: what the place is, its dominant sensory impression (light, sound, smell, weather, crowd), and at least one thing that can be done, used, or noticed here.
- [ ] The description is written for a **guest's** eyes, not the builder's memory: no shorthand, no private references, no "nice room, stuff here" placeholders, no lorem-ipsum-by-another-name.
- [ ] Spelling and grammar have been read over once, aloud if possible, *after* the room was otherwise finished.
- [ ] Descriptions are original prose. Canon facts may be used; published book text has **not** been copied in. Staff-created locations are marked staff-created in the build record. *(Daemon Studios house standard, MUX-STANDARDS §2, §9.)*
- [ ] Where the game codes territory / ownership / canon basis on rooms, those attributes are set on this room, not merely implied by its prose. *(Daemon Studios house standard, MUX-STANDARDS §9.)*
- [ ] Nothing secret lives in the description: no staff notes, no plot spoilers, no unguarded code. Descriptions are public by definition — anyone can read them, and coded descriptions can be invoked by readers. (See *Ian's Big Guide to Securing Your MUX or MUSH (2026 Update)*, §IV.)
- [ ] The description survives plain text: it makes full sense with colour off and on a screen reader. Colour underlines; it never carries meaning alone.

### 2a. Dynamic descriptions — time of day and seasons

*(Daemon Studios house standard, MUX-STANDARDS §9: IC room descriptions change with the time of day and with the seasons, driven by the game's coded time/season system, with the base description as fallback. OOC rooms are the one exception and may be static.)*

- [ ] **[GATE]** This room is classified: **outdoor**, **indoor with windows/light**, or **indoor sealed** — and its variant set matches the classification.
- [ ] Base description written first and complete on its own (it is the fallback; it must never read as a stub).
- [ ] Outdoor rooms: time-of-day variants written — dawn / day / dusk / night as the standard target; day/night at absolute minimum.
- [ ] Outdoor rooms: seasonal variants written (season × day/night combined set where the game's room parent supports it — on Billy's games, *every* field the parent supports is filled; a partial variant set fails the census).
- [ ] Indoor-with-windows rooms: variants only where light, weather, or street life through the window would genuinely change what a visitor perceives. No fake variation for its own sake.
- [ ] Indoor sealed rooms and OOC rooms: static description, classification recorded so the exception is a decision, not an omission.
- [ ] Variants differ in what would actually change — light, temperature cues, sounds, crowd, business hours, weather — not in adjectives swapped at random.
- [ ] No variant hard-codes a time or season in a way that fights the coded system; the description engine reads the game's `+time` / season / weather state.
- [ ] **[GATE]** Variant census for this room recorded: fields filled ÷ fields the room parent supports. Under-capacity is a defect, listed in the findings, not a to-do.
- [ ] I have stood in this room (on a test character) at two different in-game times and confirmed the description actually changes as designed.

## 3. Objects in the room

- [ ] Every object present earns its existence by at least one of: it can be **used**, it can be **examined** for something the room description does not say, or its separate presence is itself the point (a memorial, a locked door's keypad, the cat).
- [ ] Nothing is built as an object merely because the room description mentions it. Mentioned furniture stays in the prose unless it is interactive.
- [ ] Every object has a description (`@desc`). No naked objects.
- [ ] Objects meant to be noticed have the other senses set where the game supports them (listen / smell / touch attributes — check `help senses`-equivalent on your server; exact attribute names **UNVERIFIED** across codebases).
- [ ] Objects that should not wander off are locked against being taken (`@lock` get/basic as appropriate); objects meant to be taken are deliberately takeable, and that decision is written in the build record.
- [ ] Interactive objects actually work: every `$`-command, `@use`, and listen on them has been triggered by a test character who is not the builder.
- [ ] No dead interactives beside live ones: a room where one object responds richly and three sit mute teaches visitors to stop trying. Either finish the mute ones, demote them into the room description, or remove them.
- [ ] Object code follows the game's organisation standard — behaviour on parents, instance data on the child — rather than bespoke code copied per object. *(Daemon Studios house standard, MUX-STANDARDS §5.)*
- [ ] Puppets / NPCs stationed here have a purpose, a greeting or behaviour, and an owner who maintains them; no orphaned puppets from abandoned projects.

## 4. Exits — working the way travellers expect

- [ ] **[GATE]** Every exit has `@succ`, `@osucc`, and `@odrop` set, written as narration: the traveller sees where they are going, the room left sees them leave, the room entered sees them arrive *from somewhere*.
- [ ] Every exit has a `@desc`, so `look <exit>` tells a hesitant traveller where it leads and what to expect.
- [ ] Exit names include the aliases players will actually type: full name, direction, and short forms (`north;n;no` style), without colliding with another exit's aliases in the same room.
- [ ] One-way exits are one-way **for a stated in-fiction reason** (a drop, a slide, a locked vault door, a current) — and the reason is legible in the exit or room description before a player is stranded by it.
- [ ] Exit locks behave as intended: locked doors say so gracefully (a fail / `@afail` message that explains, in character, why passage failed), rather than dumping a raw system error.
- [ ] No exit leads to a room that does not exist yet, a staff area, or a private home — unless that is its documented purpose and its lock enforces it.
- [ ] Exits are `UNFINDABLE` where the game's security standard requires it, so the exit network cannot be traced remotely into a map of private places. (See *Ian's Big Guide*, §I.14.)
- [ ] Secret exits are genuinely secret: not listed, not aliased to an obvious word, and their existence is not given away by the room description's wording.

## 5. Topology — the map in the visitor's head

- [ ] **[GATE]** Compass honesty: going north then south returns the traveller to the room they started in, unless Section 4's stated-reason exception applies and is legible in-fiction.
- [ ] The layout can be drawn from the exits alone, and the drawing matches the plan from Section 0.
- [ ] Vertical movement is consistent: up/down exits pair, and a building's floors stack in the same compass shape unless architecture says otherwise.
- [ ] Distances feel right: adjacent rooms read as adjacent; a "long road" is either several rooms with purpose each, or one exit with a description that carries the distance.
- [ ] Zone / district assignment is set on every room, so `+map`, zone effects, weather, and territory systems agree with the physical exits. *(Daemon Studios house standard, MUX-STANDARDS §9.)*
- [ ] No orphan rooms: every room in the area is reachable by walking from the area's entrance, and the entrance is reachable from the game's public grid by an intended route.
- [ ] No trap rooms: from every room, a visitor can reach an exit route out without staff help, a teleport, or knowledge they could not have.
- [ ] Teleport destinations, if any, are deliberate and locked per the game's security standard — the grid is not quietly `JUMP_OK` end to end. (See *Ian's Big Guide*, §I.1.)

## 6. IC / OOC and accessibility

- [ ] IC rooms are IC: no OOC signage, build notes, or meta-commentary in descriptions or object names.
- [ ] OOC areas are marked OOC in name and description, and are not reachable by accident from IC space.
- [ ] Content that needs a warning has one, placed where a visitor meets it *before* the content (room description header, entrance object), in the game's house style.
- [ ] The area is navigable and readable with colour off, at 80-column width, and by screen reader: no information carried by colour, ASCII art, or timing alone.
- [ ] Long descriptions are broken into paragraphs a client can wrap; no single wall of text longer than a screen without a break.
- [ ] Names of rooms, exits, and objects are typeable: no unpronounceable strings, no characters a standard client or a mobile keyboard cannot produce, where a player must type the name to use it.

## 7. Code and systems touchpoints (per area)

- [ ] Any system this area plugs into (economy, housing, vehicles, weather, jobs, scenes) is the game's single coded system for that job — no local re-implementation bolted onto a room. *(Daemon Studios house standard: one system = one global object, MUX-STANDARDS §4.)*
- [ ] Local code, where genuinely needed, lives on the area's designated object(s) or on parents — never scattered through room descriptions or hidden in exit attributes.
- [ ] New commands introduced by this build each have a help topic written. **[GATE]** A command without help does not ship. *(Daemon Studios house standard, MUX-STANDARDS §10.)*
- [ ] Access for each new command is declared (any player / approved only / staff / group-gated / self-only) and enforced by lock or code check, not by obscurity.
- [ ] Repository-first check recorded: the code repository and the game's existing systems were searched before anything new was written, and the findings note what was reused versus built new, and why. *(Daemon Studios house standard, MUX-STANDARDS §5–§6.)*
- [ ] Nothing in this build stores player free text on a command object, builds attribute names from player input, or `@force`s a string built from player input. (See *An Introduction to MUSH Security (2026 Update)*, §4–§5.)

## 8. Safety, locks, and privacy (per area)

- [ ] Private spaces (homes, faction rooms, staff rooms) have enter locks set deliberately, and the lock's audience matches the space's stated audience.
- [ ] **[GATE]** Channel locks for any channel belonging to this area tested **both ways**: an eligible test character joins; an ineligible one is refused. *(Daemon Studios house standard, MUX-STANDARDS §10, §14.)*
- [ ] No `LINK_OK`, `ABODE`, or `JUMP_OK` set on any room in this area except entries on the game's approved-uses list, recorded in the findings. (See *Ian's Big Guide*, §I.1–§3.)
- [ ] Listening objects, cameras, logs, and scene recorders in this area are disclosed to visitors in the room description or house rules. No covert logging of players, ever.
- [ ] Consent tooling works here: scene systems, fade/pause conventions, and any content-warning objects the game provides are present and functional in this area, not just in the game's flagship rooms.

## 9. Nothing left "for later"

- [ ] **[GATE]** Zero placeholder rooms in this area: no empty rooms, no "under construction" rooms, no rooms whose description is a promise. Unfinished work stays in the plan file, off the grid. *(The original's cardinal sin, verbatim in substance: do not build a lot of empty rooms intending to fill them later. Visitors cannot tell your intentions from your ruins, and staff may not preserve ruins indefinitely.)*
- [ ] Zero placeholder objects, exits to nowhere, or `@desc`s reading "TBD" anywhere in the area — searched for explicitly (the strings `TBD`, `TODO`, `placeholder`, `coming soon`, `wip`) before sign-off.
- [ ] Temporary building scaffolding (test objects, teleport markers, note objects) removed, or converted into finished, described parts of the build.
- [ ] If the build must open in phases, the phase boundary is physical: unfinished areas are unlinked, not merely unsigned. A visitor cannot wander into phase two by taking a wrong turn.

## 10. Verification gate — the walk

*(Daemon Studios house standard, MUX-STANDARDS §14: nothing ships on a claim. This section is that gate, specialised for building. The walker should not be the builder, where staffing allows.)*

- [ ] **[GATE]** Every exit in the area walked **both ways**, by a test character, and the walk logged. Failures (missing return, wrong destination, broken message) are defects, fixed and re-walked.
- [ ] **[GATE]** Description audit on the walk: every room entered was described, correctly variant-rendered for the in-game time/season, and free of placeholders. The census from §2a is attached to the findings.
- [ ] **[GATE]** A **non-wizard** test character, newly created, has entered the area by the public route, used its interactive objects and commands, and left by walking out. (Wizard characters see a different, more forgiving game; they do not count as proof.)
- [ ] `+map` / zone display for the area agrees with the walked reality: rooms, connections, and district boundaries match.
- [ ] The game's landing/connect experience is unaffected or, if this build changed it, the landing screen was viewed on a real fresh connection and renders as intended within ~78 columns, plain-text safe.
- [ ] Regression: neighbouring areas and earlier tranches still pass their own walks after this build landed; shared parents and globals touched by this build were re-tested at their other use sites.
- [ ] Database checkpoint taken at this tranche boundary, and the build's code exported to the game's code repository location in the house format. *(Daemon Studios house standard, MUX-STANDARDS §14–§15.)*
- [ ] Findings file for this build is complete and current: what was built, the reuse ledger (§7), the desc census (§2a), the walk log, and every defect found and fixed. Stale "unproven" notes struck where this walk superseded them.

## 11. Pride, maintenance, and sign-off

The original's last question was whether you had built a place you were proud to put your name on — and its last observation was that you are never really done. Both survive, as maintenance duties:

- [ ] My name (as builder of record, in the build record / room header attributes the game uses) is on this area, and I am content for it to stay there.
- [ ] A maintenance owner exists for this area after I step back: a named person or staff role who can fix a broken exit, update a stale description, and answer for the area in reviews.
- [ ] A review date is set (seasonal is a good cadence): descriptions re-read, seasonal variants still apt, interactives re-tested, dead content pruned or revived.
- [ ] The area is expected to *change*: seasonal touches, wear, news, and the traces of scenes played here are added over time. A living place is maintained like a garden, not archived like a document.
- [ ] Sign-off: Builder ____________  Date ________  Walker (verification) ____________  Date ________

---

### Appendix — the seven original questions, mapped

For readers coming from the TinyTIM original, its questions live on here:

| Original question (paraphrased) | Where it lives now |
|---|---|
| Building for yourself, or for visitors? | §0, §1 |
| Is every room part of the whole, or useless? | §1 |
| Does everything have a description, a use, a part to play? | §2, §3 |
| Do all exits function as others expect? | §4 |
| Does the topology make sense? | §5 |
| Are you leaving much of it undone? | §9 |
| Are you proud to put your name on it? | §11 |

*2026 update: Vael, for Billy Mott (Daemon213), 2026-11-28. The laundry room of the original title remains, in spirit, the canonical example of a room that should not exist — unless, of course, something wonderful happens in yours.*
