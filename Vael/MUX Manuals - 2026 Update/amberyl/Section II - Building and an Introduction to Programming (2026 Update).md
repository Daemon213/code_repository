# Amberyl's MUSH Manual — Section II: Building and an Introduction to Programming (2026 Update)

> **Original:** *Amberyl's MUSH Manual*, Version 2.008, Section II — "Building and an introduction to programming," by Lydia Leong ("Amberyl"), © 1993–1995, last revised 22 May 1995.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/!Amberyl_s MUSH Manual/Section II - Building and an Introduction to Programming.txt` (HEAD 2b0ec72).
> **This file:** 2026 update by Vael for Billy Mott (Daemon213), 2026-11-28. Fresh wording throughout. Target server: **TinyMUX 2.12 first**; PennMUSH differences flagged; unconfirmed syntax marked **UNVERIFIED**.

---

## Contents

3. Building — rooms, exits, refinements, conventions, a home
4. Programming — substitutions and the stack, attributes and triggers, the queue, decisions, `$`-commands, functions, falcon control

---

## 3. Building

Building is database carpentry: rooms are boxes, exits are doors, and descriptions are the difference between a warehouse of boxes and a place. Build small, describe everything, and link carefully — most grid defects are born as a typo in this chapter and discovered months later by a lost newbie.

### 3.1 Creating a room: `@dig`

```
@dig <Room Name>=<in-aliases>,<out-aliases>
```

`@dig` creates the room and, if you give aliases, opens a pair of exits: the *in* exit (from where you stand into the new room) and the *out* exit (back). Aliases are semicolon-separated; the first is the displayed name, the rest are shortcuts: `@dig Living Room=Living Room;lr;living,Foyer;f;out;o`. You must control the room you dig *from*; `@dig/teleport` digs and moves you in, which is the usual way to start a new wing.

Modern builder's notes:

- **Note every dbref.** The server tells you the new room's number (example: `#3813`). Record it in your build notes or findings file *now*. Later commands (`@open …=#3813`) need numbers, not hopes.
- **Describe immediately.** Daemon Studios house standard: *never leave a room without a description* — every room, IC, OOC, staff, and CharGen, is described before its tranche is called done, and an undescribed room fails the verification gate. The 1995 habit of "desc later" is how grids rot.
- **Disconnected rooms:** a room linked to nothing draws warnings. The historical fix was the `FLOATING` flag; on a modern grid the real fix is to link it or delete it. Use a staging/OOC area as your building yard rather than scattering floating rooms.
- **Zones from the start.** Even a three-room home benefits from belonging to a zone (Section IV): zone-wide locks, descriptions defaults, and parent rooms all assume you planned the grouping before room forty, not after.

### 3.2 Connecting rooms: `@open`, `@link`, `@entrances`

- `@open <in-aliases>=#<destination>,<out-aliases>` opens an exit here to an existing room and, with out-aliases, the return exit as well. One-way exits omit the return half.
- `@link <exit>=#<room>` (re)points an exit; `@unlink` detaches it where your server requires that step first. **Never leave an exit unlinked on purpose** — an unlinked exit can be claimed by whoever links it. For a "fake" exit that only delivers a message, link it to its own room, lock it to `#0`, and give it the `@fail` text (see §3.4).
- `LINK_OK` on a room lets others link *entrances into* it; it does not let them open exits *out of* it. Grant it deliberately: a `LINK_OK` room is a public doorway.
- `@entrances <object>` lists everything pointing at an object — exits linked to it, rooms with drop-tos to it, things and players homed there. It is expensive on a large database; scope it by dbref range where your server allows, and reach for it when auditing, not idly.

### 3.3 Refinements: `JUMP_OK`, `ABODE`, drop-tos, `STICKY`

- `JUMP_OK` — others may `@teleport` in. Wonderful for public plazas, staff areas, and event spaces; a privacy leak for homes. Remember the chain the original warned about: a locatable player in a `JUMP_OK` room is a teleport target. Decide per room, not per grid habit.
- `ABODE` — others may set their home here (`@link <thing>=here`). Homes matter: `home` is every character's emergency exit. A good game provides an `ABODE` OOC/nexus room from day one.
- **Drop-tos:** `@link <room>=#<other room>` makes dropped objects fall through to the other room — markets that clear litter to a stockroom, pits that drop to the pit floor. Add `STICKY` to the source room to delay the fall-through until the last player leaves, so a dropped prop does not vanish mid-scene.
- **Dynamic descriptions — the 2026 addition to this chapter.** Daemon Studios house standard: IC room descriptions *change with time of day and season*, driven by the game's coded time system, with the base description as fallback. In practice that means building rooms on **room parents** that support variant description attributes (dawn/day/dusk/night at minimum day/night; seasonal variants for outdoor rooms), and filling *every* variant field the parent offers, not just the base. Indoor rooms vary only where light through a window makes it true; OOC rooms may stay static. When you `@dig`, you are therefore also choosing the room's parent and its variant set — choose at dig time, not at retrofit time. Billy's repository holds a proven donor pattern for this (Keran's Weather and Time room parents, repository `K/`) — per house standard, evaluate donor code first, adapt it, and credit it, rather than inventing a parallel system.

### 3.4 Exit conventions

Exits are prose, too:

- Give working exits an `@osucc` (seen in the room left) and an `@odrop` (seen in the room entered) so movement reads as travel, not teleportation-by-default: "X heads north through the arch" / "X arrives from the south."
- `@desc` on an exit describes the doorway itself; `@succ` is the traveller's own confirmation. Short is fine. Consistent is essential.
- **Naming:** display name first, then short aliases, then compass where the grid uses compass logic. Keep alias sets uniform across a zone (`North;n`, `Out;o;exit`) so muscle memory transfers.
- `TRANSPARENT` exits let a player see the destination's description and contents when looking at the exit — archways, open doorways, windows. Use where the fiction allows sight; never as a shortcut around a locked or private space's *information* boundary without thinking: transparent shows contents.
- **Null/direction exits.** A room with real north and south exits but no east exit answers `east` with a bare "Huh?" unless something handles it. The 1995 answers were per-room fake exits (wasteful) or Master Room global direction handlers (better). The modern answer is the same global pattern: one handled "no exit that way" response for the whole game, customisable per room with attributes where a fiction-specific message earns its keep ("The cliff drops sheer; there is no path east"). Check whether your starter package already provides this before building your own — repository-first is a house standard because duplicated globals are a maintenance trap.
- **Grid verification (house standard):** every new exit is *walked both ways* by a non-wizard test character before the tranche is done, and `+map`/zone data, if your game has them, must agree with the rooms as built.

### 3.5 Do it! — a three-room home

Triangle layout: Living Room — Workroom — Bedroom, each linked to the other two. (All dbrefs below are examples; substitute yours.)

```
@dig/teleport Living Room
@desc here=<the living room, base description>
[If your game uses dynamic parents: @parent here=<room parent>; fill the variant descs now]
@dig Workroom=Workroom;w;work;south;s,Living Room;lr;living;north;n;out;o
go workroom
@desc here=<the workroom>
@dig Bedroom=Bedroom;b;east;e;bed,Workroom;w;work;west
go bedroom
@desc here=<the bedroom>
@open Living Room;lr;living;northwest;nw;out;o=#<Living Room dbref>,Bedroom;b;bed;southeast;se
@set here=ABODE
@link me=here
```

Finish the job the 2026 way: walk all six directions as a mortal character, `examine` each exit, set `@osucc`/`@odrop` on the main doors, and write the three rooms into your build notes with their dbrefs. *Then* it is a home.

---

## 4. Introduction to programming

Softcode is the game's built-in language: text that the parser evaluates into behaviour. It looks like LISP's scruffier cousin — lists everywhere, functions nested inside brackets — and it rewards the same discipline: small pieces, tested as you go.

### 4.1 The stack and `%`-substitutions

When an action fires, the server remembers *who caused it* (the **enactor**), *who is executing* (the object running the code), *where things are*, and the arguments the action carried. `%`-substitutions read those values:

| Substitution | Meaning |
|---|---|
| `%N` / `%n` | Enactor's name (capitalised form with `%N`) |
| `%#` | Enactor's dbref |
| `%!` | Executing object's dbref (like `num(me)`, cheaper) |
| `%l` | Enactor's location dbref |
| `%s %o %p %a` | Enactor's subject / object / possessive / absolute pronouns, from their `@sex`/pronoun setting; capitals capitalise |
| `%0`–`%9` | The argument stack: captures from a listen pattern, `$`-command, or `@trigger` |
| `%va`–`%vz` | The object's lettered general attributes (`v()` equivalents) |
| `%qa`–`%qz` | Local registers set with `setq()` — **single letters only on TinyMUX 2.12; a multi-character register name silently kills the command (proven trap)** |
| `%r` `%t` `%b` | Return (counts as two characters), tab, space; `%%` is a literal percent |

Rules that save hours:

- Prefer the substitution to the function: `%N`, not `[name(%#)]`; `%!`, not `[num(me)]`. Substitutions are evaluated by the parser directly and cost less.
- Do **not** wrap a bare substitution in brackets — `[%0]` forces a pointless extra evaluation. Brackets are for *function calls and computed strings*.
- Capitalisation is systematic: upper-case the substitution letter to capitalise the first letter of the result (`%Va` → "Test" where `%va` → "test").
- `%q` registers live for one command evaluation chain; the `%0`–`%9` stack is *replaced* by each new trigger (pass values explicitly through `@trigger`, §4.2).
- Pronouns follow the enactor's declared `@sex`/pronouns. Code that hard-codes "he" in 2026 is a bug report waiting to be filed.

> **Platform note — PennMUSH:** Penn offers the same core substitutions plus its own (`%c` for the command text, richer register handling, and more). TinyMUX 2.12's set is the conservative core above. Old Penn code using Penn-only substitutions will fail *quietly* on MUX — grep for them when porting (repository work: search before you build, and flag dialect assumptions in the port's findings).

### 4.2 Attributes, `get()`/`u()`, action lists, and `@trigger`

- `get(<object>/<attr>)` reads an attribute *unevaluated*. `v(<attr>)` reads one on the executing object. Use `get()` across objects, `v()`/`%v…` at home.
- `get_eval(<object>/<attr>)` evaluates what it fetches, with the *fetching* object as enactor context. `u(<object>/<attr>, <args…>)` evaluates an attribute *as a function*, preserving the *original* enactor and accepting arguments that land on the stack. That enactor difference is the whole ballgame for permission-sensitive code: a `u()`-called helper still knows who really asked; a `get_eval()`-called one thinks the helper's owner asked. Section III's security chapter builds on this.
- Attributes hold **action lists** — semicolon-separated commands — as happily as prose. `&VA obj=:explodes.; @destroy me` is a program wearing an attribute's clothes. Name such attributes for what they do, not `VA` — Section V's style chapter is strict on this, and the 1995 habit of `VA`–`VZ` as program slots is preserved here only so you can read old code.
- `@trigger <object>/<attr>=<arg0>,<arg1>,…` (abbrev. `@tr`) queues the attribute as a fresh action, passing arguments onto its stack. Triggering costs at least a queue cycle — the triggered code does **not** run before the next line of the triggering attribute in any way you should rely on. Design for asynchrony: pass everything the callee needs, assume nothing about shared state surviving.

### 4.3 The queue: `@ps`, `@wait`, `@halt`

Everything runs through the **queue**: player commands, object commands, waits, semaphores. `@ps` shows your slice of it (`/brief`, `/long`, `/summary` flavours; wizards see more). Read `@ps` the way a pilot reads instruments: a queue that grows while you watch is a loop, not a backlog.

- `@wait <seconds>=<action list>` schedules. Use it for sequencing you cannot get from trigger order, and for timed fiction (the warning-then-explosion toy of the original is still the cleanest first `@wait` exercise: warn at +10, resolve at +15, brace-group the multi-command step).
- `@halt` clears your queued commands; `@halt <object>=<new command>` clears one object's queue and optionally replaces it. Wizard-only global halt exists for emergencies and is an incident, not a tool (Section IV).
- The `HALT` **flag** is stronger medicine: a halted object does not listen, trigger, or get forced — it is inert until unhalted. Remember it when an object "mysteriously" does nothing: check flags before rewriting code. (And remember the chown trap from Section I: `@chown` *sets* HALT — unhalt is part of every ownership transfer.)
- Queue discipline in 2026: loops are a *shared-resource* offence. A runaway object on a small VPS game degrades everyone's evening. Build kill-switches (`@halt` knowledge, a staff `@boot`-the-object procedure) before you build anything that waits, triggers itself, or iterates — and see Section V on queue cycles versus CPU cycles before writing anything ambitious.

### 4.4 Decision making: `@switch` — and its 2.12 traps

```
@switch <value>=<pattern1>,<actions1>,<pattern2>,<actions2>,<default actions>
```

Patterns may use wildcards; `/first` executes only the first matching branch, `/all` every matching branch (which is default varies by server configuration — check `@list options` / help, and state your assumption in code comments).

TinyMUX 2.12 specifics, proven on Billy's installs and worth memorising:

1. **Case values are not evaluated.** Only the switch-value position evaluates; a bracketed expression written as a *case* compares literally and never matches. A branch that never fires is guilty of this until proven innocent.
2. **Do not nest `@switch` inside `@switch` braces.** Restructure: one flat `@pemit`/`@emit` whose argument uses `ifelse()` / `switch()` *functions*, or trigger separate attributes per branch.
3. **Brace-protect** any branch containing commas or semicolons; an unprotected comma starts a new case, an unprotected semicolon ends the statement. Most "my switch is haunted" reports are punctuation.
4. The `=` after the value is syntax, not comparison: `@switch %va=>1,…` means "value strictly greater than 1" is *not* what it says — write `gte()` comparisons inside a function-driven test when you need ranges.

The function form, `switch(<value>,<pattern>,<result>,…,<default>)`, evaluates inline and is the modern default for anything that produces *text*; reserve the `@switch` command for branching *actions*. Section V develops the switchless style from here.

### 4.5 Other triggers: `use` and `@startup`

- `use <object>` fires the object's `@use`/`@ouse`/`@ause` family (it only counts as usable if `@ause` is set). It is the clean verb for "operate this thing" when get/drop fiction does not fit — pull the doll's string, press the panel, drink from the fountain. Gate it with the use lock.
- `@startup` runs when the server restarts and auto-flags the object accordingly. Clocks, weather engines, and tick systems live here. **2026 caution:** a startup that assumes a pristine world will double-fire after a crash-recovery; make startup actions *idempotent* (safe to run twice), and on Billy's games route periodic work through the one shared accrual tick rather than a `@startup` per system (house standard).

### 4.6 User-defined commands: `$`-commands

```
&CMD_EAT <object>=$eat *:<action list using %0>
```

Any attribute whose value begins `$<pattern>:` is a command, matched against input from players in the object's room, carrying it, or — for objects in the **Master Room** — anywhere. That last fact is how global commands (`+who`, `+finger`, a game's whole `+` suite) exist: one dedicated global object per system, sitting in the Master Room, carrying its commands *and its help*.

Craft rules, 1995 and 2026 alike:

- Argument captures work like listen patterns: `*` and `?` wildcards fill `%0`, `%1`, … In TinyMUX 2.12 `$`-patterns use **plain capturing groups only — `(?:…)` silently breaks matching (proven trap)**.
- Command resolution order matters: exits and built-ins win over `$`-commands. Never name a global `$p *` and expect it to shadow `page`; never squat a common verb your players need for the built-in.
- Prefix game globals with `+` by near-universal modern convention; avoid `-` (mail editors claim it) and bare words that collide with exits in busy rooms.
- `@scan <text>` (where available — **UNVERIFIED** as to exact 2.12 form; Penn and MudCore-lineage globals offer equivalents) reports which objects would match a command string — your first tool when a command "goes nowhere" or, worse, somewhere unexpected.
- `@verb` defines a custom message/action triplet on the fly and remains a wizard-grade power tool; useful, sharp, and rarely the right first solution. Prefer a real attribute family you can examine later.
- **House standard (Daemon Studios):** one system = one global object in the Master Room, tagged (`<wcg>`, `<wro>`, …), headered, registered, INHERIT and SAFE, never WIZARD-flagged; its commands, data tables, and help live on that object and nowhere else.

### 4.7 Functions: first toolkit

Functions compute inside brackets: `[add(2,3,4)]` → `9`. Arguments are comma-separated; arity matters; nesting is normal; one bracket pair encloses a whole nested expression.

- Arithmetic: `add() sub() mul() div()` (plus `mod()`, `power()` and kin — check `@list functions`). Variadic where it makes sense (`add()` takes many), binary where it must (`sub()` takes two).
- Chance and time: `rand(<n>)` returns 0…n−1 — off-by-one errors here are a rite of passage; `time()` returns the server's current time string, with `secs()`/`etime()`-family functions for arithmetic on time (**UNVERIFIED** as a complete roster — `@list functions` is authoritative on your install).
- Identity and database: `num() loc() owner() flags() name() money()`-family accessors answer questions about objects. Treat information functions through the lens of Section III: just because code *can* read it does not mean your command should *print* it for anyone who asks.
- Prefer `%`-substitutions to their function twins (§4.1), and remember the argument ceiling exists (historically ~100; check your server) before generating a `switch()` with two hundred branches — generate a data table instead (Section V).

The abacus exercise from the original — four `$`-commands doing `+ − x /` via `add/sub/mul/div` — remains a perfect first function toy, with one modernisation: validate that both captures are numbers (`isnum()`-family check, **UNVERIFIED** exact name on all dialects) before doing arithmetic on a stranger's input, and say so in the failure message. Input validation is introduced here, in the toy, because habits form in toys.

### 4.8 Do it! — falcon control, rebuilt

Section I's falcon gets a controller object: `'text` makes it "speak", `.pose` poses it, `return` recalls it, `goto <player>` sends it. The 1995 implementation is a handful of `$`-commands `@force`-ing the puppet — and it is reproduced here as a *design*, with the modern corrections applied:

```
@create <Falcon>'s Controller        [example name; note its dbref]
@lock/use controller=me              [a controller usable by strangers is a stolen bird]

&CMD_SAY controller=$'*: @force <falcon dbref>=:chirps << %0 >>
&CMD_POSE controller=$.*: @force <falcon dbref>=:%0
&CMD_RETURN controller=$return: @force <falcon dbref>=<return action list: pose, clear PUPPET,
    teleport to owner, leave, re-set PUPPET>
&CMD_GOTO controller=$goto *: @switch [loc(*%0)]=#-1,
    {@pemit %#=I can't find %0.},
    {@force <falcon dbref>=<travel action list>}
```

Corrections versus the naive version, each one a lesson:

1. **No hard-coded dbref in distributed code.** In your own notes the falcon's dbref is fine; in any code you *share*, store the dbref in a named attribute (`&FALCON controller=<dbref>`) and reference it — porting code with baked-in dbrefs is the single most common breakage in Billy's repository packages, and the remap pass is nobody's favourite afternoon.
2. **`INHERIT` is a security decision, not a ritual.** The return trick needs the puppet able to act with authority; understand *why* before setting it, lock the controller to `me`, and read Section III §6.5 before letting any `INHERIT` object listen to the room.
3. **Check before you send.** The `goto` branch tests `loc(*%0)` for the `#-1` error value first and reports failure to the *user* (`%#`), instead of teleporting a puppet into the void and saying nothing.
4. When it works: decompile the pair, commit to git, done. Two objects, one system, documented — the shape of everything larger in this manual.

---

*End of Section II (2026 Update). Next: Section III — Programming Applications.*
