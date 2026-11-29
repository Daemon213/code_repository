# Moe's MUSH Code Manual — Lesson 3: Finishing the mywho Command (2026 Update)

> **Original:** *Moe's MUSH Code Manual, Lesson 3 — "Finishing the mywho
> Command" / "How Do I Really Make This Stuff Hum?"*, by Moe.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, at
> `!MUX Files/Manuals/!Moe_s MUSH Code Manual/Finishing the mywho Command.txt`
> **2026 update by Vael for Billy Mott (Daemon213)** — 2026-11-28.
> A new manual in fresh wording on the same topic and scope as the original;
> not a copy of the original text. Credit for the original lesson, its
> structure, and its worked example stays with Moe.
>
> **Target platform:** TinyMUX 2.12 first. PennMUSH / TinyMUSH differences are
> flagged in place. Anything not verified against TinyMUX 2.12 is marked
> **UNVERIFIED** rather than guessed.

---

## Where we are

Lessons 1 and 2 built a `+mywho` with a shared header and footer, and a
per-player row ufunction — renamed in this lesson, honestly, from `FN_SEX`
to `FN_DISPLAY`, because displaying a row is its job:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[u(FN_HEADER, MYWHO)][iter(lwho(), u(FN_DISPLAY, ##), , %R)][u(FN_FOOTER)]
&FN_DISPLAY <object>=[ljust(left(default(%0/FULLNAME, name(%0)), 24), 25)][default(%0/SEX, Not set.)]
```

(Dbrefs are omitted here and an `<object>` placeholder used throughout this
manual set; substitute your own tutorial object's dbref or name.)

This lesson finishes the command as a real tool. Three additions:

1. A **count** of connected players in the footer area — computed once, with
   correct grammar ("There is 1 player" / "There are 7 players").
2. **Registers** — `setr()`/`setq()` — so a value used several times is
   computed *once*.
3. A third column: **idle time**, which means arithmetic — turning raw
   seconds into days, hours, minutes, and seconds with `div()` and `mod()`.

## Counting a list, and cleaning it first

`words(<list>)` returns how many elements a list has, so the naive count of
connected players is `words(lwho())`. Real connections are messier than the
naive version: a player whose connection drops can reconnect before the old
session times out, and for a while one human is two entries.

The set functions exist for exactly this kind of list hygiene:

| Function | Returns |
|---|---|
| `setunion(<list1>, <list2>)` | Every element in either list, **duplicates removed**, sorted |
| `setinter(<list1>, <list2>)` | Only elements present in **both** lists, duplicates removed, sorted |
| `setdiff(<list1>, <list2>)` | Elements in the first list that are not in the second, sorted |

Two properties to memorise before you rely on them:

- **They sort their output.** If the original order of your list matters,
  a set function is the wrong tool, however tidy its result looks.
- **They are case-sensitive.** `Dan` and `dan` are different elements.
  Normalise case first if your data mixes it.

Feeding a list through `setunion()` *against itself* —
`setunion(lwho(), lwho())` — is the classic dedupe idiom: the union of a
list with itself is the list, minus duplicates, sorted. (`setinter()` against
itself produces the same result here, for the same reason; the idiom generalises,
the choice between them in this special case does not matter.) So:

```text
words(setunion(lwho(), lwho()))
```

is a defensible "how many distinct dbrefs are connected." A 2026 honesty
note: distinct *dbrefs* is not identical to distinct *people* — a player
with two characters logged in is two dbrefs and one human. Decide what your
command claims to count, and word the output to match the claim. Displays
that overstate their precision erode trust in every other number the game
prints.

Put the count at the end of the display, just before the footer, where a
summary belongs:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[u(FN_HEADER, MYWHO)][iter(lwho(), u(FN_DISPLAY, ##), , %R)]%R[words(setunion(lwho(), lwho()))] players connected.[u(FN_FOOTER)]
```

It works — and it calls `lwho()` three times and the set-union twice to say
one sentence. That waste is the doorway into this lesson's main technique.

---

## Registers: `setr()` and `setq()`

A **register** is a temporary variable that lives for the duration of one
evaluation — one command run — and then ceases to exist. Nothing is stored
on any object; nothing persists; nothing needs cleaning up.

- `setr(<register>, <value>)` — store *value*, **and return it**, so it
  appears in the output at that point.
- `setq(<register>, <value>)` — store *value*, and return **nothing**, so it
  stays out of the output.

Mnemonic from the original lesson, kept because it works: set**r** *reveals*,
set**q** *quiets*.

Stored values are read back with the `%q<register>` substitution:

```text
think This is a [setr(0, good)] test. %q0
```

produces `This is a good test. good` — set once with `setr()`, shown once by
the function itself, and shown again by `%q0`. Replace `setr` with `setq`
and the first showing vanishes; `%q0` still works.

### How many registers, and what they are called on TinyMUX 2.12

The original lesson, written in the PennMUSH/TinyMUSH era, described ten
registers on one codebase and thirty-six on another. The durable rule for
TinyMUX 2.12, proven in Daemon Studios build work, is narrower and worth
stating plainly:

> **Registers are single-character: `%q0`–`%q9` and `%qa`–`%qz`.** A
> multi-character register name (for example `%qcount`) does not produce an
> error — it silently breaks the command. One character, always. If you
> need more state than 36 short-lived slots, your design — not the register
> count — is the problem; pass parameters or store data in attributes.

Also treat registers as **local to one evaluation chain you control**. Do
not build designs that depend on a register set inside one ufunction
surviving, unchanged, through arbitrary other ufunctions you call — pass the
value as a parameter instead, the way Lesson 3's idle formatter below
receives its seconds as `%0`. Code that communicates through explicit
parameters can be tested piece by piece; code that communicates through
register side-effects cannot.

### Applying registers to the count

Capture the connected list once, at the moment the `iter()` consumes it,
and reuse it for the count:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[u(FN_HEADER, MYWHO)][iter(setr(0, lwho()), u(FN_DISPLAY, ##), , %R)]%R[words(setunion(%q0, %q0))] players connected.[u(FN_FOOTER)]
```

`setr()` is the right twin here, not `setq()`: `iter()` needs the list
*returned* as its first argument, and `setr()` stores and returns in one
motion. The snapshot semantics are a bonus — the count now describes the
same list the rows were drawn from, even if someone connects or disconnects
mid-display.

### Grammar: `ifelse()`, `gt()`, and a second register

"1 players connected" is the kind of small wrongness players remember.
The fix teaches two functions:

- `gt(<a>, <b>)` — returns 1 if *a* is **g**reater **t**han *b*, else 0.
  Its family — `gte()`, `lt()`, `lte()`, `eq()`, `ne()` — covers the rest
  of numeric comparison.
- `ifelse(<test>, <if true>, <if false>)` — the function form of a two-way
  branch. Reach for `ifelse()` when the test is genuinely binary;
  `switch()` earns its extra syntax only when there are three or more
  outcomes. (For the `@switch` *command*, remember Lesson 1's TinyMUX 2.12
  trap: case values are not evaluated. Both-branch proof — test the true
  path *and* the false path — is the only way to know a branch works.)

Capture the count in a second register *while testing it*, and let the
sentence assemble itself around the result:

```text
There [ifelse(gt(setr(1, words(setunion(%q0, %q0))), 1), are %q1 players, is %q1 player)] connected.
```

Read it slowly: compute the count into register 1, revealing it nowhere yet;
test whether it is greater than 1; if so, the words are "are %q1 players",
if not, "is %q1 player" — and either way the register supplies the number.
One computation, used three times, zero repetition. The full command:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[u(FN_HEADER, MYWHO)][iter(setr(0, lwho()), u(FN_DISPLAY, ##), , %R)]%RThere [ifelse(gt(setr(1, words(setunion(%q0, %q0))), 1), are %q1 players, is %q1 player)] connected.[u(FN_FOOTER)]
```

---

## The idle column: arithmetic with `div()` and `mod()`

Final addition: how long each player has been idle. The server knows —
`idle(<dbref>)` returns the seconds since that player last entered a
command. Seconds are a fine unit for a server and a useless one for a
human, so the display's job is conversion: seconds → days, hours, minutes,
seconds. That conversion is the purest arithmetic exercise in mushcode, and
it generalises to every duration, cooldown, and countdown you will ever
display. (Lesson 6 builds a whole clock on the same two functions.)

The two tools:

- `div(<a>, <b>)` — **integer division**: how many whole times *b* fits in
  *a*. `div(7, 3)` is `2`.
- `mod(<a>, <b>)` — the **remainder** after that division. `mod(7, 3)` is
  `1`. (`mul()`, `add()`, `sub()` do what their names promise; `fdiv()` is
  floating-point division for the rare job that needs fractions.)

The conversion pattern, applied from the largest unit down: *divide to get
the count of this unit; take the remainder forward to the next unit.*

- Seconds in a day: `60 × 60 × 24 = 86400`. In an hour: `3600`. In a
  minute: `60`.
- Days = `div(total, 86400)`; remainder = `mod(total, 86400)`.
- Hours = `div(remainder, 3600)`; remainder = `mod(remainder, 3600)`.
- Minutes = `div(remainder, 60)`; seconds = `mod(remainder, 60)`.

### Which units to show is a display decision

Nobody idle for 40 seconds needs to read `0d 0h 0m 40s`, and nobody idle
for three days is well served by `259200s`. Show from the largest
*non-zero* unit down. That is a three-way test — at least a day? at least
an hour? at least a minute? — and there are two ways to build it:

**The nested way** — `switch()` inside `switch()` inside `switch()`. It
works and it is miserable: a parenthesis-counting hazard that gets worse
every time someone edits it. On TinyMUX 2.12 there is a harder reason to
avoid the analogous shape in command code — nested `@switch` blocks are a
proven trap (see MUX-STANDARDS §7). Do not build towers you cannot safely
renovate.

**The flat way** — one `switch()` whose test is a *composite* of the three
boolean tests, joined with a delimiter, matched against wildcard patterns
in priority order. `switch()` stops at the first match, so order the cases
largest-first:

```text
switch(<day-test>:<hour-test>:<minute-test>, 1:*:*, <day format>, *:1:*, <hour format>, *:*:1, <minute format>, <seconds only>)
```

Each test is `gte(<seconds>, <threshold>)` — **g**reater **t**han or
**e**qual — evaluated once against a register holding the idle seconds.
The wildcards say "don't care" for the smaller units once a larger one has
matched. One switch, three cases, a default — flat, readable, editable.

### The formatters, as ufunctions

Give each format its own small ufunction that receives **seconds as `%0`**
— a parameter, not a register smuggled across a call boundary — and works
the `div()`/`mod()` chain, reusing its own register 0 as the running
remainder (safe here: each step consumes the old value before replacing it,
within one ufunction's own evaluation):

```text
&FN_DAYFMT <object>=[div(%0, 86400)]d [div(setr(0, mod(%0, 86400)), 3600)]h [div(setr(0, mod(%q0, 3600)), 60)]m [mod(%q0, 60)]s
&FN_HRFMT  <object>=[div(%0, 3600)]h [div(setr(0, mod(%0, 3600)), 60)]m [mod(%q0, 60)]s
```

Trace `FN_DAYFMT` with 90,061 seconds: days = `div(90061, 86400)` = 1;
remainder 3,661 → hours = `div(3661, 3600)` = 1; remainder 61 →
minutes = `div(61, 60)` = 1; seconds = `mod(61, 60)` = 1. Output: `1d 1h 1m 1s`.
Verify by hand once, like that, for every formatter you write. Arithmetic
code that has never been hand-traced is a rumour, not a result.

The dispatcher ufunction ties it together — capture the idle seconds once,
test, delegate:

```text
&FN_IDLE <object>=[switch(gte(setr(0, idle(%0)), 86400):[gte(%q0, 3600)]:[gte(%q0, 60)], 1:*:*, u(FN_DAYFMT, %q0), *:1:*, u(FN_HRFMT, %q0), *:*:1, [div(%q0, 60)]m [mod(%q0, 60)]s, %q0s)]
```

Note what is *not* here: no formatter for minutes (two operations, inline
is clearer than a call) and none for seconds (the default case is the raw
value with an `s` after it). Extract ufunctions where they earn it; inline
where they do not. That judgement, practised, is most of style.

A modern alternative worth knowing: PennMUSH provides `timestring()`,
which formats a duration in one call. Whether TinyMUX 2.12 offers an
equivalent under that name is **UNVERIFIED** — check `help timestring` on
your own server. If it exists and matches your format needs, use it; the
hand-rolled version above remains worth understanding, because the day
will come when the built-in's format is not the format your game wants,
and `div()`/`mod()` will be how you get yours.

### Wiring it into the row

First, justify the middle column so the third has a fixed place to start —
the `SEX` field gets a 10-wide field (wide enough for the values in play,
including the `Not set.` fallback), truncated-then-justified per Lesson 2:

```text
&FN_DISPLAY <object>=[ljust(left(default(%0/FULLNAME, name(%0)), 24), 25)][ljust(default(%0/SEX, Not set.), 10)][u(FN_IDLE, %0)]
```

Then give the table a header row that names the columns and a rule under
it, inside the command, between the shared header and the rows:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[u(FN_HEADER, MYWHO)][ljust(Name, 25)][ljust(Gender, 10)]Idle%R[ljust(----, 25)][ljust(------, 10)]----%R[iter(setr(0, lwho()), u(FN_DISPLAY, ##), , %R)]%RThere [ifelse(gt(setr(1, words(setunion(%q0, %q0))), 1), are %q1 players, is %q1 player)] connected.[u(FN_FOOTER)]
```

Column headers are a small kindness with an accessibility dividend: a
screen reader working down the rows can be told, once, what each field is —
and a sighted reader scanning a long list gets the same help. Label your
columns.

### A privacy note the original era did not need

Idle time is behavioural data. A public `+who` that broadcasts everyone's
idle seconds to everyone is, on a 2026 game, a design choice to make
*deliberately*: many games show idle only to staff, round it coarsely for
players ("active / idle / away"), or let players opt out of presence detail
entirely. *(Daemon Studios house standard: what a command reveals is gated
by what the viewer is entitled to learn — exact figures to self and staff,
impressions to everyone else. Flagged as a house standard.)* The code in
this lesson teaches the arithmetic; your game's policy decides who may see
its results.

## The finished command, assembled

- `CMD_MYWHO` — thin command: header, column titles, rows, count, footer.
- `FN_DISPLAY` — one row: name field, gender field, idle.
- `FN_IDLE` — dispatch on magnitude.
- `FN_DAYFMT`, `FN_HRFMT` — the arithmetic.
- `FN_HEADER`, `FN_FOOTER` — shared furniture from Lesson 2.

Six attributes, each with one job, each testable alone with `think`. That
shape — not any single function in it — is the real Lesson 3.

## Debugging notes for this lesson

- **Count disagrees with the rows** → the count was computed from a
  different (later) `lwho()` than the rows. Snapshot once, in a register.
- **`%q` values come out empty** → multi-character register name, or the
  value was set in a different evaluation than the one reading it.
- **A branch never fires** → in function code, check case order
  (`switch()` is first-match) and wildcard placement; in `@switch` command
  code, remember case values are not evaluated on TinyMUX 2.12.
- **Idle shows absurd values** → hand-trace one input through
  `FN_DAYFMT`. Check you divided the *remainder*, not the original total,
  at each step after the first.
- **Grammar fix fires the wrong way** → test both branches with a forced
  value before trusting `gt()` placement. Both-branch proof, every time.

## Exercises

1. Add a fourth state to the idle display: under 10 seconds shows as
   `active`. Where does the new case belong in `FN_IDLE`'s switch, and
   why must it be tested *before* the seconds default but *after* nothing
   else?
2. Make the count sentence report distinct *characters* honestly if your
   game allows multi-character logins — reword it, and note the policy
   question in a comment attribute on the object.
3. `@decompile`, save, commit: `Lesson 3: registers + idle column`.

## Where this goes next

Lessons 4 and 5 change register entirely: from one command to a **system** —
several commands sharing one body of data. The multiple-item vendor needs
everything you now have (patterns capturing user input, privilege tests,
list surgery, registers) and adds the design question that dominates real
coding: *how do I store the data so every command can work on it?*

---

*Daemon Studios house standards referenced in this lesson (house standards,
not universal rules): both-branch proof for restructured conditionals;
knowledge/presence displays gated by viewer entitlement; registers are
single-character on TinyMUX 2.12 — a proven build rule from
`~/MUX-STANDARDS.md` §7.*
*Flagged UNVERIFIED in this lesson: availability and exact behaviour of
`timestring()` on TinyMUX 2.12 — check your server's help.*
