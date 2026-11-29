# Amberyl's MUSH Manual — Section III: Programming Applications (2026 Update)

> **Original:** *Amberyl's MUSH Manual*, Version 2.008, Section III — "Programming applications," by Lydia Leong ("Amberyl"), © 1993–1995, last revised 22 May 1995.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/!Amberyl_s MUSH Manual/Section III - Programming Applications.txt` (HEAD 2b0ec72).
> **This file:** 2026 update by Vael for Billy Mott (Daemon213), 2026-11-28. Fresh wording throughout. Target server: **TinyMUX 2.12 first**; PennMUSH differences flagged; unconfirmed syntax marked **UNVERIFIED**.

---

## Contents

5. Vehicles — entering/leaving, interiors, relays, the wagon controller
6. Complex programming — list functions, named attributes, `@dolist`, semaphores, security, debugging, the function-driven style
7. QuickStart — MUSH for programmers in a hurry

---

## 5. Vehicle programming

A vehicle, in softcode terms, is any **enterable object with an inside worth modelling**: a wagon, a car, a starship bridge, a dragon, a tent, a giant's hat. The mechanics are identical; only the prose changes. Get this chapter right and you also understand apartments with ears, control rooms, and every "inside/outside" system your game will ever need.

### 5.1 Entering and leaving

An object people may enter is set `ENTER_OK` (and usually given `@ealias`/`@lalias` shortcuts — `board`, `sit`, `climb in`). Entering fires a four-part family:

- `@enter` — to the person entering; `@oenter` — to those already inside; `@oxenter` — to those in the room being left; `@aenter` — the action list.
- Leaving mirrors it: `@leave`, `@oleave`, `@oxleave`, `@aleave`. Note the asymmetry the original flagged: `@oxleave` is heard at the leaver's *destination*, which — if they teleported or went home — may not be the container's room at all.

Gate both directions with locks (`@lock/enter`, `@lock/leave`). A vehicle whose enter lock is open and whose leave lock is forgotten is a trap with upholstery.

```
@create Wagon                         [example; note the dbref returned]
@set wagon=ENTER_OK
@enter wagon=You climb up into the wagon bed.
@oenter wagon=climbs up into the wagon.
@oxenter wagon=climbs up into the wagon.
@leave wagon=You climb down from the wagon.
@oleave wagon=climbs down from the wagon.
@oxleave wagon=climbs down from the wagon.
@idesc wagon=<the inside: benches, canvas, the smell of axle grease>
```

**TinyMUX 2.12 caution, proven on Billy's installs:** movement hooks have sharp edges — an `@aenter` that tries to teleport or write to other objects directly can fail in ways that look like the attribute never fired. The proven pattern for "something must happen when X enters" is a token-and-listener bridge: the a-attribute `@pemit`s a token to a `MONITOR`-flagged system object, whose `^`-pattern performs the privileged work. If your `@aenter` design needs to *grant items, move money, or write another character's attributes*, design it as that bridge from the start (Daemon Studios house standard: this is exactly how CharGen gear grants are wired).

### 5.2 Inside a vehicle: `@idesc`, hearing, and relays

- `@idesc` is the interior description — what `look` shows occupants. Describe the inside as its own place; "You are inside a wagon" is a confession, not a description.
- Occupants hear each other normally. Hearing the *outside* is a design choice, implemented with `@listen` on the container (a `*` listen hears everything — and costs accordingly) or with relays below.
- Talking *out* is the interesting problem. Three generations of solutions, in order:

1. **Forced emits (the old way).** A controller object *inside* the vehicle carries `$`-commands that `@force` the vehicle to emit to its location. Works; echoes ugly; the controller must live inside, because `$`-commands placed on the container itself can be triggered by people standing outside it — a rule worth memorising for all command placement.
2. **`look/outside`** and `@emit/room` — look out directly where your server supports it, and address the outermost room when you truly mean "everyone out there."
3. **`AUDIBLE` (the right default).** An `AUDIBLE` container broadcasts what is said inside to its location, prefixed (default "From <name>,", customised with `@prefix`, suppressed by setting `@prefix` to a lone backslash). `AUDIBLE` exits funnel sound from source room to destination room, one hop only. `@forwardlist <object>=<dbref list>` extends an audible object to named recipients. `@filter` (and `@infilter` for the inbound direction, with `@inprefix`) drops matching noise — arrivals/departures chatter is the usual filter target; brace-protect patterns containing commas.

Choose prefixes as fiction ("On the wagon,", "From the bridge,") and keep them consistent across a game's vehicle fleet — on Billy's games, vehicles are **children of one vehicle parent** carrying the relay, fuel, and movement logic once, with per-vehicle data (name, capacity, fuel state) on the child (house standard: parents over per-object code; vehicles consume tracked fuel/power by use, and running dry is a recoverable scene state, never a deletion).

### 5.3 Do it! — wagon controller, 2026 style

```
@idesc <wagon>=<interior description>
@set <wagon>=AUDIBLE
@prefix <wagon>=On the wagon,
@create Wagon Controller              [example name]
@lock/use controller=me
[place the controller inside the wagon]
&CMD_SNAG controller=$snag *:@force <wagon dbref>=get %0
```

That is the whole modernised exercise: `AUDIBLE` replaces the paired say/pose relays and the forced `look`; `look/outside` replaces the view commands; one honest capability (`snag`, retrieving something from alongside) remains as a forced action — use-locked, because a controller anyone can drive is a wagon anyone can rob. Extend it the house way: if your game has ten wagons, the controller's commands move to a **parent**, and each wagon carries only its controller instance and its data.

---

## 6. Complex programming

### 6.1 Useful functions: identity, lists, parsing, matching

Everything in softcode is a string; most programming is list surgery. Words in a list are numbered from **1**; characters in a string from **0**. Confusing those two index bases is the most common beginner bug after unmatched brackets.

**Identity and place**

- `num(<thing>)` — dbref, or `#-1` on failure; `num(*<name>)` tests "is there a player by this name," with the classic caveat that a same-named object defeats the trick — prefer `type()` where available (**UNVERIFIED** exact name/form across dialects; check `@list functions`) or test flags/type explicitly.
- `loc(<thing>)` — location dbref; `#-1` when you may not know (uncontrolled object, privacy flags). For exits, `loc()` gives the destination; the source is `home()`-family territory. `%l` is the enactor's location, free of charge.
- `nearby(<a>,<b>)` — 1 if the two are co-located or containing/carrying each other, under control/visibility conditions. Use it to refuse remote operation of things that should require presence.

**List creation**

- `lcon(<room>)` — contents dbrefs (**including** dark/hidden objects you are entitled to see — treat its output as privileged information in player-facing code).
- `lexits(<room>)` — visible exits. `lwho()` — connected, non-hidden players. `lattr(<object>/<pattern>)` — attribute names; never count attributes with `words(lattr(...))` on TinyMUX 2.12 — that idiom is a proven trap on Billy's installs; iterate the list instead.
- House note: on Billy's games these feed *one* generic engine per job (one formatter, one checker), never a fresh loop per command (house standard: write once, call everywhere).

**Parsing**

- `first(<list>)` / `rest(<list>)` / `last(<list>)` — head, tail, final word. `words(<list>)` — count. `extract(<list>,<start>,<count>)` — a slice **by words**, with the evergreen idiom for "last word": `extract(%0,words(%0),1)` where no `last()` exists. `mid(<string>,<start>,<length>)` — a slice **by characters**, start at 0. `strlen()` — character length (remember `%r` counts as two). `pos(<needle>,<string>)` — 1-based character position or `#-1`.
- `iter()` is the modern loop over a list (see §6.7); `fold()` reduces a list through a function. Reach for them before hand-rolling recursion.

**Matching**

- `match(<list>,<pattern>)` — 1-based index of the first word matching a wildcard pattern, 0 if none; case-insensitive. `member(<list>,<word>)` — exact, case-sensitive membership. Normalise case with `lcstr()` / `ucstr()` / `capstr()` before comparing user input to stored data — and store data normalised in the first place.
- `grab(<list>,<pattern>)` returns the first *element* matching the pattern (not its index) — the right tool for `key:value`-style packed lists. `matchall()` + extract-style companions handle the multi-match cases (**UNVERIFIED** as a named pair on all dialects; verify the plural forms in `@list functions`).
- The paired-list lookup — position found in list A, element extracted at the same position from list B — is the ancestor of the data table. In 2026, graduate it: **data in tables, not code branches** (house standard). Parallel lists in `VA`/`VB` are how 1995 stored a dictionary; a named-attribute table on a data object, read by one generic lookup function, is how you should store one now.

### 6.2 Non-standard attributes and attribute flags

`&<NAME> <object>=<value>` sets a named attribute — unlimited, self-documenting storage that freed programmers from the `VA`–`VZ` shoebox. Conventions that separate maintainable systems from archaeology:

- **Name by system:** prefix attributes with their system's tag (`bank.balance`, `veh.fuel`, `cmd.open` on Billy's games — house standard), so any attribute's owner-system is obvious from its name.
- **Document on the object:** every code object carries a header attribute — system name, purpose, spec file, date, command list — so `examine` explains it (house standard). A `&PURPOSE` note is the minimum viable courtesy to your future self.
- **Attribute flags:** `@set <object>/<attr>=<flag>` — `VISUAL` (publicly readable via `get()`; the deliberate way to publish data), `NO_COMMAND` (excluded from `$`/`^` matching — set it on data attributes to keep the command matcher and your CPU out of your tables), `NO_INHERIT` (not passed to children — for instance state that must never leak down a parent chain). Markers in `examine` output show locked (`+`) and flagged attributes; learn to read them.
- **Attribute locks and ownership:** `@lock <object>/<attr>` and `@atrchown`-family commands let one attribute be protected or owned separately from its object (Section IV covers the administrative side). Data that players must never rewrite — balances, ledgers, approval state — belongs behind an attribute lock *and* behind the single-Writer pattern (house standard: global objects validate and read; one Writer object performs writes via `@trigger`; free text is staged, never passed through a queued command string).
- Numbered attribute families (`&R1`, `&R2`, … set by pattern from input) remain a neat trick for boards and mail — and inherit §6.5's warning in full: never let raw player input become the *start* of a stored attribute's value where it could be re-parsed as a command.

### 6.3 `@dolist` — and when not to

```
@dolist <list>={<action with ## for the current item, #@ for its index>}
```

`@dolist` queues its action once per element, in order, completing each element's sequence before the next. It replaced the old trigger-recursion loops because it is clearer *and* cheaper — triggers cost queue cycles; `@dolist` is one command fanning out under server control. Brace the action, always: unbraced semicolons and `@switch`es inside a dolist are the classic mangling.

Two 2.12-specific disciplines, proven on Billy's installs:

- **Pace fan-out.** An unpaced `@dolist` over a big list can trip runaway protection and HALT the object (recovery: clear the HALTED flag). Copy/apply work in batches of about 32 chained with `@wait 1`.
- **Prefer `iter()` when the work is pure text.** If each iteration only *computes a string*, `@dolist` queues dozens of commands to do a function's job. `@dolist` is for actions; `iter()` is for values (§6.7).

### 6.4 Time synchronisation: semaphores

A **semaphore** serialises action lists so two triggers cannot interleave writes to the same state — the vending machine that must sell one item at a time, the door that must finish closing before it opens.

Mechanics, as in the original (the model has not changed): each semaphore object carries a count in its `SEMAPHORE` attribute. `@wait <semaphore>={<actions>; @notify me}` queues your actions on it; each `@notify <semaphore>` releases the *first* waiting list (FIFO), `@notify/all` releases everything and resets the count, `@drain` discards waiting lists and resets. Counts go negative when notifications outnumber waiters — MUSH's convention is the reverse of the operating-systems textbook, and the manual says so because everyone trips on it once. Timed waits (`@wait <semaphore>/<seconds>=…`) fire anyway on expiry.

The canonical pattern — wrap the whole action list in a wait on *itself*, end with `@notify me`, initialise at startup with drain-plus-one-notify so the first use does not block — is reproduced in every MUSH text because it works. The 2026 addenda:

- **Initialise defensively.** Startup should leave the semaphore in a *known* state after a crash, not merely after a clean boot. Drain, then notify exactly once, and log it.
- **Timeouts are a safety feature.** A blocked list with no timeout is a deadlock with good manners. Give player-facing semaphore waits a timeout and a graceful "still busy, try again" path.
- **The modern alternative for shared writes:** on Billy's games, cross-system writes do not semaphore-scatter at all — they queue through the single Writer (house standard), which serialises by construction. Semaphores remain the right tool *inside* one object (the vendor); the Writer is the right tool *between* systems.

### 6.5 Security problems in programming

This is the most important section in the manual. Most MU* security failures are softcode failures, and most softcode failures are one of these five:

1. **Unbraced user input in an action context.** A `$`-command like `$foo *:@emit %0` invites `foo bar; @destroy me`. Brace the capture — `@emit {%0}` — so semicolons become text, not command separators. The modern parser blunts some historical forms of this attack; *defend anyway*, because parsers, ports, and dialects differ and your code will outlive your server choice.
2. **Stored input that becomes code.** The bulletin-board trap: a post command that stores `{%1}` as an attribute whose value *begins* with the user's text lets a post titled `$foo: @emit Gotcha!` plant a command. Prefix stored data with a fixed marker and strip it on retrieval (`rest()`-style), or store data in attributes flagged `NO_COMMAND`, or both. **Never let a player's text occupy position zero of a stored attribute.**
3. **`INHERIT` carelessness.** Only `INHERIT` objects may force their owner; a wizard-owned `INHERIT` object acts with wizard authority. Therefore: every `INHERIT` object is a loaded weapon — use-lock it, keep its listeners narrow, never let it hear a public room with a broad pattern, and audit the set of `INHERIT` objects on your game the way you audit wizard characters. Remember that `@chown` *strips* INHERIT (and sets HALT): an object that "lost its powers" after a chown is the flag system working as designed.
4. **Missing ownership checks.** Public `$`-commands on personal/control objects must test the enactor (`%#`) against the owner, or — better — be gated by `@lock/use` so the check is structural, not a line of code someone can delete. Control objects (falcon controllers, remotes, keys) are *possessions*: lock them, keep them on your person, and remember possessive `get` exists.
5. **Sanitising helpers, used deliberately.** `secure()` neutralises command separators and braces in a string; `escape()` defuses brackets so text survives un-evaluated. Know both, use them at *trust boundaries* (anywhere outside text enters code), and do not sprinkle them at random — over-escaped data corrupts silently, and a validator that stores an error string *as data* is its own proven failure mode on Billy's installs: after any bulk write, audit stored values for error-string contamination.

Getting authority across a trust boundary *legitimately* — a non-`INHERIT` object that must ask an `INHERIT` one to act — is done by message passing: the actor `@pemit`s a narrow, patterned token to the victim, whose `^`-listener (object set `MONITOR` on TinyMUX) is use-locked to the actor alone and kept somewhere it can hear nothing else. The forced-output commands (`@fsay`, `@fpose` — with `/nospace` — `@femit`) cover the common speech/pose case without full force (**UNVERIFIED**: exact roster and switches on a given 2.12 build; verify in help). Design the token vocabulary like an API: few verbs, validated arguments, logged use.

**2026 additions to the threat model:** credential hygiene (no shared God account; wizard passwords unique and vaulted; 2FA on hosting), *social* spoofing via emits (NOSPOOF literacy, §I), bridge bots (a Discord bridge with game privileges is game infrastructure — least privilege, dedicated account), and bulk-code supply chain: code quoted from the repository or the web is *untrusted input* — read it, test-install it on a scratch port, and check it for baked-in dbrefs and quiet `@force`s before it touches a live game (house standard: donor protocol).

### 6.6 Debugging

Softcode debugging is instrumentation, not tooling — build the instruments in:

- **`PUPPET` the patient.** A puppet object echoes everything it does and hears; useless chatter ("Set.") aside, the *errors* ("Huh?", "I don't see that here") localise typos fast.
- **`VERBOSE`** shows each command as the object executes it — your execution-order microscope, especially around `@switch`. **`TRACE`**-family flags show parse-by-parse evaluation (unparsed → parsed), which pinpoints the exact subexpression lying to you. Flag names/output formats vary by dialect (**UNVERIFIED** in detail for 2.12; check `help flags`) — the technique does not: turn on the finest-grained trace you have, reproduce with the smallest input, turn it off.
- **Say your registers.** The oldest trick is still undefeated: a debug attribute that `@pemit`s `%0`–`%9`, `%q*`, and the enactor to *you* at each stage. Remove it before shipping; a leftover debug pemit in a global is a privacy incident in waiting.
- **Bisect.** Comment out half the action list (brace it away), test, halve again. And keep the failing input verbatim in your findings file — "it broke" is not a bug report; the exact string that broke it is.
- **`@dolist` quirk to remember:** its switches evaluate level by level; if a dolist's output order surprises you, trace it before redesigning it.

### 6.7 On the new programming style — now simply *the* style

What 1995 called "the new style" won. Modern softcode is **function-driven**: compute a value with nested functions in one evaluation; let commands be few, flat, and mostly output.

- `iter(<list>,<template with ## and #@>)` maps a template over a list — the function twin of `@dolist`, without the queue cost. `filter()` selects, `fold()` reduces, `setunion()` / `setinter()` / `setdiff()` give sorted set arithmetic, and `switch()` is `@switch` as a value.
- `u()` turns an attribute into a callable function with arguments — the unit of reuse. Break a monster evaluation into named `u()` helpers on the same object (or, per house standard, on the shared data/function object) and it becomes readable, testable, and reusable by the next system.
- **Switchless dispatch** — computing an attribute *name* and evaluating it (`[u(PETMSG[rand(3)])]`-style, in modern dress) — shines when outcomes are numerous and data-like (add a response = add an attribute). It is waste when three fixed branches would do: a plain `switch()` is clearer and cheaper. Amberyl's warning stands verbatim in spirit: *incomprehensible code is poorly written code, and fashion is not a benchmark.* Choose the method that is actually faster and clearer; measure with the queue and the clock, not with bragging.
- **Cost honesty:** a monster single evaluation spends CPU in one lump and can lag a small server exactly as a queue flood does, just in the other currency. Section V (§15) does the accounting: queue cycles versus CPU cycles, pipelining, and when to split work across `@wait 0` boundaries.
- Parser mechanics for this style: `\` escapes one evaluation pass; `%` substitutes (and otherwise escapes); `{ }` defer evaluation — which is why `iter()`/`u()` templates use braces and escaped brackets so precisely. When an `iter()` misbehaves, count escapes before questioning logic.

### 6.8 Hints and tips (2026)

- Read your server's help for functions *as a book* once — `@list functions` with notes. The manual teaches the core fifty; the server has hundreds.
- Learn by shipping one small, finished, *documented* object, not by half-building six systems.
- Keep your code in git from the first object (§I). The commit history becomes your lab notebook.
- Search Billy's repository before inventing: thirty years of other people's solved problems, with headers and credits intact, beats a blank attribute (house standard).

## 7. QuickStart guide — for programmers arriving from other languages

**Data model.** Everything is a string; there are no types. "Numbers" are strings that arithmetic functions interpret. Lists are space-separated strings (1-indexed words); strings are character sequences (0-indexed). Permanent state lives in **attributes** on objects; temporary state lives in the stack (`%0`–`%9`), the enactor variables (`%#`, `%N`, pronouns), and `%q` registers (`setq()`/`r()`).

**Syntax sketch.** Built-ins are mostly `@`-commands; user attributes are set with `&NAME obj=value`; game globals conventionally start with `+`. `=` separates a command from its main argument; commas separate sub-arguments; `{ }` group and defer; `\` escapes; `[ … ]` means "evaluate this now"; functions are `name(arg,arg)` and evaluate innermost-first, arguments left to right.

**Control flow.** There is no `if` statement. Branch with the `@switch` command (actions) or `switch()` / `ifelse()` functions (values) — minding §II's rule that `@switch` case values are not evaluated on TinyMUX 2.12. There is no `for`/`while`: loop with `@dolist` (queued actions), `iter()` (values), or `lnum()` to manufacture a number list. Recursion exists via `u()` and `fold()` and is bounded — see Section V before leaning on it.

**Idiom.** Think in list transforms, not step-by-step mutation: fetch a list, `filter` it, `iter` over it, format it, emit it — one evaluation, one output command. The procedural instinct to queue twenty small commands is the main thing to unlearn; the queue is for *time and other people*, not for arithmetic.

**Where to go next.** Sections I–II for the object model, §6 above for the working toolkit, Section V for efficiency and style at depth — and your own server's help, open in a second window the whole time.

---

*End of Section III (2026 Update). Next: Section IV — Wizard's Supplement.*
