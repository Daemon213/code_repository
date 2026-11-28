# Amberyl's MUSH Manual — Section V: The Art of Psychocoding (2026 Update)

> **Original:** *Amberyl's MUSH Manual*, Version 2.008, Section V — "The Art of Psychocoding," by Lydia Leong ("Amberyl"), © 1993–1995, last revised 22 May 1995.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/!Amberyl_s MUSH Manual/Section V - The Art of Psychocoding.txt` (HEAD 2b0ec72).
> **This file:** 2026 update by Vael for Billy Mott (Daemon213), 2026-11-28. Fresh wording throughout. Target server: **TinyMUX 2.12 first**; PennMUSH differences flagged; unconfirmed syntax marked **UNVERIFIED**.

---

## Contents

13. Basic concepts — naming and style, concatenation and the switchless style, what the parser really does, zones revisited
14. Tricks of the trade — list surgery, `u()` and `switch()` as building blocks, formatting, `iter()`/`filter()`, recursion and `fold()`
15. Efficiency — parameter passing, how the queue works, pipelining, queue cycles vs. CPU cycles

> This section assumes you can already code. It is about coding *well*: style, parser literacy, and the economics of other people's waiting time. Read it online, help open, scratch object in hand.

---

## 13. Basic concepts

### 13.1 Attribute naming and coding style

MUSH code's reputation for looking like line noise is earned by its authors, not its parser. Three habits separate maintainable code from archaeology:

**Name attributes as a system.** One prefix per system, one pattern per role:

- `CMD_<VERB>` for `$`-command attributes (the original's `DO_<verb>` convention, updated spelling — what matters is the consistency, not the letters);
- `<SYS>_<PURPOSE>_FN` for `u()` functions, `<SYS>_<PURPOSE>` for data, `<SYS>_HELP` for help text, `<SYS>_COMMENT` (or a standard header) for documentation;
- Suffixes that carry type: `_DBREF`, `_NAME`, `_LIST`, `_NUM`. A reader should be able to `examine obj/SYS_*` and understand the whole subsystem from the attribute list alone.

Daemon Studios house standard formalises this for Billy's games: attributes are prefixed per system (`bank.*`, `inv.*`, `veh.*` in dotted form), every global object carries a **header** (system, purpose, spec file, date built, command list), and a **registry** lists every global object, its dbref, tag, and purpose. Adopt the shape even if your game rejects the specifics: *the next reader of your code is you, in eight months, at 1 a.m., during an incident.*

**Comment, in the ways the medium allows.** Header attributes, `@@` comments where your dialect supports them inline (**UNVERIFIED** for exact behaviour in long action lists — test), and — the 2026 layer — **git commit messages** on the exported file. A change without a reason recorded is a future debugging session scheduled.

**Whitespace and braces are free.** Space after commas in function calls, around `=` in command arguments, before the opening brace of a `@switch` branch; brace every branch and every multi-command group even when the parser would forgive the omission. The braces you add for clarity today are the braces that prevent the comma-bug tomorrow.

**Cheap substitutions, honest dbrefs.** Use `%`-substitutions instead of their `v()` twins, `%b` instead of `[space(1)]`, and `%#` (the enactor's dbref) instead of `%N` or `*%N` whenever identity matters: name-matching costs a lookup, can match the wrong same-named thing, and *fails outright* for global commands when the enactor is not nearby. Dbrefs are identity; names are display.

**Brackets with intent.** One bracket pair encloses one evaluation. Nested brackets inside a large `switch()`/`iter()` are legitimate *punctuation* — they show grouping — but bracket-wrapping a bare substitution (`[%0]`) is pure waste. If a function is a command's whole argument, the command will evaluate it; add brackets to mark structure, not out of superstition.

### 13.2 String concatenation and the switchless style

Concatenation is what happens between brackets: evaluate a fragment, splice the result into the surrounding string. The switchless style is concatenation weaponised — compute a *name* (of an attribute, a message, a branch) and evaluate what it names, instead of queuing a `@switch` to choose.

The pet-cat example, in modern dress:

```
&CMD_PET_CAT cat=$pet cat:@pemit %#=[u(PETMSG[rand(3)],%#)]
&PETMSG0 cat=%0 gets a slow blink and a purr.
&PETMSG1 cat=%0 is head-butted, gently, in the ankle.
&PETMSG2 cat=%0 is regarded with enormous indifference.
```

Growing the toy from 3 responses to 10 edits one number and adds attributes — the data-driven payoff. The cautions from §III stand and deepen here: dispatch-by-computed-name is powerful exactly where outcomes are *data-like and numerous*; for three fixed action branches it is obfuscation wearing a clever hat. And every switchless evaluation spends CPU in one lump (§15.4) — the style trades other people's queue position for your elegance, so spend it where the trade is real.

Boolean outputs are the commonest computed names: functions returning `0`/`1` compose into attribute suffixes, table keys, and `setq`-indexed glyphs (`[r([u(CHECK_FN,…)])]` after stashing `-`/`+` in registers 0/1 — a 1995 trick that still reads beautifully).

### 13.3 What the parser really does

Discard the comforting myth first, as the original insisted: **the parser is not uniform.** Most commands evaluate their arguments and hand results to a handler; `@switch` evaluates its value but *defers* its cases; `@dolist` evaluates its list, then textually substitutes `##` into its action before evaluation; `iter()` and `switch()` evaluate lazily, only the arguments/branches actually needed. Knowing *which* regime a construct lives in is most of debugging.

Evaluation is recursive — the server's evaluator (call it *exec*) descends: a command's argument is exec'd; brackets strip and re-exec their contents; a function execs each argument, then applies itself. Walk the cat: `pet cat` → `@emit`'s argument execs → brackets re-exec → `v()` execs its argument → concatenation splices `rand(3)`'s result into a *name* → `v(PETMSG0)` fetches → `s()` forces a substitution pass over the fetched prose (`%N` becomes the enactor) → the handler prints. Ten-ish nested evaluations for one purr. Two lessons generalise:

1. **Substitutions are cheap because they skip execs.** `%N` costs no bracket-strip and no function-argument pass; `[v(N)]` costs both. Multiply by every line of a busy global.
2. **Identical subexpressions are re-evaluated every time.** The parser has no memoisation: two `rand(3)`s are two different rolls, and two copies of a monster expression are two monster bills. §15.1 is the cure.

**The comma trap.** Functions split arguments on commas *at parse time*. A space-list converted to commas *during* evaluation arrives too late — the outer function already decided where its arguments end. Hence the baroque but sound workaround family: delay with escapes and force a second pass (`s()` over an escaped call whose arguments an `iter(…, {##,})` has comma-joined), or avoid the conversion entirely with `fold()` (§14.5). When a variadic call returns a suspiciously small answer (the `max()` that answered 25 for a list containing 83), you have met this trap.

**Lazy functions and side effects.** Because `iter()`/`switch()` evaluate on demand, a branch that is not taken does not run its side effects. Never hide a *required* action inside a value-computation; actions belong in commands, values in functions, and the border between them is this section's whole religion.

**Randomness footnote, updated:** the 1995 advice to stretch `rand()` through a large modulus for better small-range distribution addressed a weak period RNG. Modern servers' generators are better; test distribution empirically if fairness matters (dice systems on Billy's games are single shared engines, house standard — one roller, parameterised, so fairness is auditable in exactly one place).

### 13.4 Zones, revisited for TinyMUX

Section IV covered zones as *administration*; here they are as *architecture*. In the TinyMUSH-lineage model, a room's zone chain acts as a ladder of local Master Rooms: when a command matches nothing locally, the objects in the zone parent room are checked for `$`-commands, then the next zone ancestor, and only then the global Master Room. Consequences for the working coder:

- A district can carry genuinely *local globals* — its transit, its weather voice, its faction commands — without taxing every keystroke game-wide (§IV.8.7's cost argument, inverted into a virtue).
- Zone commands run **as their owning objects**, not as the room or player — which is how an area's commands can work for visitors without the *rooms* being `INHERIT`.
- The Master Room disciplines apply with full force inside zone parents: few objects, minimal non-command attributes (parents of zone objects are not command-checked — park data there), tight patterns.
- Zone chains are a security boundary: isolate them, control who can place objects in zone parents, and audit them like globals, because locally, they *are* globals.

> **Platform note:** Penn zones and TinyMUX zones remain cousins, not twins. Porting zone-dependent code between them is a redesign task, not a copy task — flag it in the port's findings and budget accordingly. **UNVERIFIED** for any finer correspondence claimed without a test install.

---

## 14. Tricks of the trade

### 14.1 Adding to, removing from, and comparing lists

Duplicates are where naive list code goes to die. Work with the set functions first:

- `setunion(a,b)` — merge, deduplicated, sorted. Adding a member *is* a union with a one-element list; idempotent by construction (the communicator-roster pattern).
- `setdiff(a,b)` — everything in `a` that is not in `b`, *all* occurrences gone. Removing a member *is* a difference.
- `setinter(a,b)` — the overlap; compare it (with `comp()`) against a candidate list to test "is every element of X present in Y."
- `remove()` deletes a first occurrence and may leave doubled spaces behind — clean up with `squish()` rather than forcing a substitution pass with `s()` when you do not actually want substitutions re-evaluated. Know which of the two you are invoking and why.
- **Positional deletion** (paired lists: names here, colours there, delete index *n* from both) was once an `extract()`-splice ordeal; `ldelete(<list>,<pos>)`, with `insert()` and `replace()` as its siblings, does it in one call (**UNVERIFIED** exact spelling on every dialect — it is standard in the TinyMUX line; verify once in `@list functions`). The deeper 2026 fix is structural: *stop keeping paired lists.* One list of `key:value` records, `grab()`/`grepstr`-style access, or a real data table on a dictionary object (house standard) makes the whole problem class evaporate.

### 14.2 Function building blocks: `u()`, `switch()`, defaults, `@function`

**`u()` is the unit of design.** Its arguments land on a *local* stack — the caller's `%0`–`%9` are untouched on return — which makes `u()`-functions composable in a way triggered attributes never are. Amberyl's rule of thumb survives contact with 2026 intact: *used more than once + more than two or three nested functions (or ~a line long) → make it a `u()`.* Add the modern corollary: *any permission check, any formatting rule, any policy decision gets its own named function even if it is one line today* — the board that checks `OK_TO_DELETE_FN` in one place can change its deletion policy in one place, forever.

**`switch()` is a value, `@switch` is a verb.** `switch()` returns the first matching branch's value and evaluates lazily. Compose it: nested `switch()`es that classify input into a small set of *code words* (`OKAY`/`BAD`/`OTHER`), then one `@switch` on the code word to run actions — this collapses nested-`@switch` thickets into one evaluation plus one dispatch, and the classification logic becomes a testable `u()` of its own. Multi-word code strings (`<in-range?> <is-3-or-4?> <raw value>`) with `@switch/first` and wildcard patterns handle multi-condition dispatch in a single level — and *must* use `/first`, because the patterns deliberately overlap.

**Defaults without ceremony.** `default()` / `edefault()` / `udefault()` return an attribute's (raw / evaluated / `u()`-evaluated) value or a fallback if absent — replacing the old `switch(get(…),,fallback,get(…))` double-fetch with one honest call. Use them; double-fetching is both a cost and a race.

**`@function` promotes a `u()` to a citizen.** A wizard can register an attribute as a global pseudo-function (`@function <name>=<object>/<attribute>` in the 2.2-lineage spelling; a `/privileged` variant evaluates as the storing object, granting callers results they could not compute themselves). Callers then write `[hasattrib(me,desc)]` instead of `[u(#10/HASATTRIB_FN,me,desc)]`, and need no read access to the code. Discipline: global functions are *API* — version them, document them, never change their argument meaning in place, and remember a `setq` inside one leaks into the caller's registers unless the body is wrapped in `ulocal()` (§15.1). On Billy's games the standard library lives on the Data Dictionary / shared-function objects (house standard), so `@function` registrations point at maintained code, not at someone's clever pocket object.

### 14.3 Formatting strings

Pretty output is a feature; players judge systems by their tables.

- `ljust(<str>,<width>[,<fill>])` / `rjust(…)` justify without truncation — long strings overflow their column rather than clipping, so validate lengths upstream. Compose columns by addition: `[ljust(%0,19)][ljust(%1,24)]%2` puts fields at columns 1, 20, 45.
- `space(n)` and `repeat(<str>,n)` build rules, banners, and dividers; the hand-rolled `space(sub(width,strlen(x)))` arithmetic of old 2.0 is now a museum piece — but the *reason* it died is the lesson: computing a string twice (once to print, once to measure) doubles its cost, so capture it once (`setq`, §15.1) or use a justifier that measures internally.
- Modern house style for Billy's games: one **formatter set** shared by every system (headers, rows, footers) so `+who`, sheets, and shop lists look like one game (house standard: one generic engine per job). Keep tables ≤ ~78 columns, meaningful without colour, and readable when a screen reader linearises them — test by listening to your own table once.
- The say/pose formatter pattern — `switch()` on the input's first character (`:` → pose, `;` → tight pose, else say) using a first-character delete rather than a substring — remains the canonical five-line demonstration that formatting *is* parsing.

### 14.4 Lists instead of `@dolist`s: `iter()` and `filter()`

`iter(<list>,<template>)` evaluates the template per element (`##` = element, `#@` = index, on dialects that provide it — **UNVERIFIED** for `#@` everywhere; `##` is universal), returning a space-joined list of results. Its killer application is collapsing a `@dolist` of `@pemit`s into **one** `@pemit` whose argument is an `iter()` with `%r` at the *front* of the template (front, so no leading-space indent appears on the first line): one queue cycle, one output, same prose.

`filter(<fn-attr>,<list>)` returns the elements for which the named `u()`-style attribute evaluates true — the `iter(…, switch(u(FN,##),1,##,))` idiom, promoted to a primitive because everyone needed it. Together with `fold()` they are the map/filter/reduce trio; code that reaches for `@dolist` to *compute a string* in 2026 is code that has not met them.

The comma-list conversion (§13.3's trap) also yields to this family: either the escaped-`s()` second-pass construction, or — cleaner — never convert at all: most "I need commas" problems are really "I need a fold" problems in disguise.

### 14.5 Recursion: theory, practice, `fold()`

A recursive function calls itself toward a **base case**; without a reachable base case it calls itself toward the function-invocation limit, which is the server's way of ending the argument. Factorial is the eternal example — `n! = n × (n−1)!`, base `1! = 1` — and its `u()` form is three ideas in one line: test, recurse smaller, combine.

Know the ceiling: naive recursion on this family of servers fails at surprisingly small depths (the period literature hit the wall around n≈10 at default limits; your server's `function_invocation_limit` is a config value — **check it, do not assume it**, and note that raising it is a game-wide decision Billy's installs have had to make for real packages). `fold(<fn>,<list>[,<base>])` exists precisely to give you recursion's *shape* without its stack: the function receives (accumulator, element) per step, nesting never exceeds a few frames, and factorial becomes `fold` over `lnum()` with a multiply step. The three-column printer makes the same point twice — once as honest recursion (print three, recurse on the rest), once as a `fold()` carrying a word-count accumulator that emits `%r` every third word — and the `fold()` version is the one to ship. Shuffle-by-random-insert and max-of-list are the other two canonical folds; master them and most "recursive" designs quietly become folds.

Verdict, unchanged in thirty years: recursion is the *clearest* expression of patterned problems and the *first* to hit limits. Prototype recursive, production-fold, unless the depth is provably tiny.

---

## 15. Efficiency

### 15.1 Parameter passing: `u()`, `ulocal()`, `setq()`/`r()`

The parser remembers nothing (§13.3), so **evaluate once, reference many times**. Three mechanisms, in ascending weight:

1. **`setq()`/`r()` (and `%q` substitutions).** Stash a computed value in a register at the *start* of an evaluation (evaluation is left-to-right; put every `setq` first), then read it as `%q<letter>` — on TinyMUX 2.12, registers are **single letters `%qa`–`%qz`; multi-character names silently kill the command (proven trap)**. Registers persist across the whole command chain (through triggers and queued action lists in the same chain), which makes them the standard side-channel for context a `filter()`/`fold()` helper cannot receive as an argument (the enactor's dbref is the classic stash). `setq()` is a *function*: it belongs inside a command's argument, never as a bare statement before a semicolon — the wrong placement parses as its own "command" and does nothing, silently.
2. **`u()` arguments.** Pass the expensive expression *into* a helper that uses `%0` three times; it is evaluated once, at the call. Reserve for expressions that are complex, expensive (set operations, `iter()`, big `switch()`es), or used ≥3 times — a `u()` call has its own overhead and is not free abstraction.
3. **`ulocal()`** is `u()` with register hygiene: the callee inherits register values but its changes are rolled back on exit. Mandatory inside `@function`-registered globals (unless deliberately exporting a register), wise for any library function; avoid as a default — the copying costs, and accidental reliance on leaked registers is a bug you will eventually meet either way, so choose the semantics *on purpose*.

`@trigger` is the fourth, heaviest mechanism: it can pass evaluated results *forward in time* to another attribute — worth its queue cycle when the value feeds a genuinely later action, wasteful as a substitute for a function call. And the meta-rule, from the counting-words examples: hide algorithms behind a named `u()` (`COUNT_FN`) so the *implementation* can be swapped — words-minus-words, `iter`-count, `filter`, `fold` — without touching a single caller. Efficiency work is mostly *replacement* work; design for it.

### 15.2 How the queue works

All commands enter queues — conceptually a player queue (typed input, executed promptly), an object/command queue (fed into execution a few at a time), and a wait queue (timed and semaphore-held work) — processed in a loop that promotes expired waits, accepts input, and executes in order. For the programmer, the model that predicts behaviour is simpler:

- A **queue cycle** = one queued command. Everything an object "does next" goes to the *tail*.
- **Nesting commands re-queue their children.** A `@switch` executes, then appends the chosen branch's commands to the tail — so in `@emit 0; @switch … {@emit yes}; @emit 1`, the output order is `0, 1, yes`: the `@emit 1` was already queued ahead of the branch the switch later spawns. The same applies to `@dolist` (`Begin / End / a / b / c` — the canonical demonstration), `@force`, `@trigger`, `@wait`.
- Therefore: **any logic that must run *after* a nested command's children must be sequenced explicitly** — semaphore or timed `@wait` (§III.6.4) — never assumed from textual order. Textual order is queue order only within one flat action list.

On Billy's installs two operational corollaries are proven: bulk command streams must be **paced (~0.45 s per command)** or the server silently loses/duplicates them, and paced copy work runs in **batches of ~32 chained with `@wait 1`** to stay under runaway protection. Queue literacy is not an optimisation topic; it is a correctness topic.

### 15.3 Pipelining

Pipelining means *not serialising what does not depend on order*. The classic pattern: a `$`-command that validates, then acts, pays one cycle for the `@switch` and another for the action even in the common (valid) case. The pipelined form computes the message *and* performs the write in one flat command line, using `switch()` to aim the write at a harmless null target (`#-1`) when validation fails: the success path costs no extra cycle, the error path writes nowhere. The trade is honest — extra wildcard matching inside one evaluation, against a whole queue cycle saved — and it stops paying once a design needs more than ~two cycles of genuine sequencing, at which point semaphores and explicit waits are clearer *and* faster to debug. Pipeline the hot, simple paths (validation + one write + one message describes half of all global commands ever written); do not pipeline a state machine.

On Billy's games, note the architectural version of the same idea: writes are pipelined *through the single Writer object* (house standard) — callers validate and fire a `@trigger`, the Writer serialises the actual mutation — so the "one flat line" is preserved for the player while the database still gets one careful scribe.

### 15.4 Queue cycles vs. CPU cycles

Every design spends two currencies:

- **Queue cycles** — how many queued commands an action consumes. Each cycle is latency for *your* result and a scheduling slot taken from everyone.
- **CPU cycles** — how long the server's evaluator runs *inside* one command. This is latency for *everyone else's* currently-executing moment: a five-second monster evaluation does not delay your command's *position*, it freezes the world mid-step.

The switchless style spends CPU to save queue; trigger-sprawl spends queue to save CPU; wisdom is pricing both. The worked comparison from the original still teaches it perfectly: a one-line `@pemit` that calls `match()` three times on the same list is one cycle and three bills; the `@trigger` version is two cycles and one bill; the `setq()` version — stash `match()` once, read `%q` thrice — is **one cycle and one bill**, and is the correct answer. Optimise by *removing repeated work*, not by moving it between currencies.

Conduct rules for a shared server:

- If a single evaluation can be *felt* by other players, it is too big — split it across `@wait 0`/semaphore boundaries or precompute it into a table.
- Attribute-sized sanity: an action-list attribute sprawling past a dozen lines is a design smell; past that, refactor into named `u()` helpers and data attributes (and, today, into the exported file in git where a human can diff it).
- Data layout beats access cleverness: most "optimisation" is really re-storage — an index attribute, a normalised key, a table on the dictionary object — after which the dumb, fast lookup replaces the brilliant, slow one.
- Benchmark on the slowest realistic conditions you can arrange, with the game's real object counts, not on an empty test db where everything is fast and nothing is true. Then write the numbers in the findings file: *installed ≠ exercised ≠ proven* applies to performance claims exactly as to features (house standard).

Psychocoding, in the end, is a social art practised in a parser: the code is "psycho" only until its style is legible, its costs are honest, and its next maintainer — usually you — can read it without fear. Write that code.

---

*End of Amberyl's MUSH Manual (2026 Update). Corrections, with server and version named, are welcomed by the repository owner — see the Foreword.*
