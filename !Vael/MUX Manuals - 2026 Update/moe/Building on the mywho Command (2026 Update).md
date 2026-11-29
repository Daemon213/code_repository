# Moe's MUSH Code Manual — Lesson 2: Building on the mywho Command (2026 Update)

> **Original:** *Moe's MUSH Code Manual, Lesson 2 — "Building on the mywho
> Command" / "What? You Want More?"*, by Moe.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, at
> `!MUX Files/Manuals/!Moe_s MUSH Code Manual/Building on the mywho Command.txt`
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

Lesson 1 ended with a working command — dbrefs and example object are the
same as there; yours will differ:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[iter(lwho(), switch(lcstr(xget(##, sex)), f*, ucstr(name(##)), m*, %T[name(##)], name(##)), , %R)]
```

It works. It is also, already, hard to read — one line doing four jobs, with a
`switch()` buried inside an `iter()` inside a `@pemit`. Real commands only
grow. This lesson is about the techniques that keep growing code manageable
and presentable:

1. **User-defined functions (ufunctions)** — carving reusable chunks out of a
   command into named attributes of their own.
2. **Parameters** — how a ufunction receives the values it works on.
3. **Cosmetic coding** — fixed-width columns that line up on *everyone's*
   screen, honest handling of missing data, truncation, and colour used like
   an adult.
4. **Headers and footers** — framing a display, once, in code every command
   can share.

If the code above means nothing to you, stop and do Lesson 1 first. This
lesson assumes it.

---

## Ufunctions: subroutines in attributes

A **ufunction** (user-defined function) is an attribute whose contents are
*mushcode to be evaluated on demand*, rather than a `$`-command or plain data.
Instead of repeating a tangle of functions everywhere it is needed — or
letting one command grow until nobody dares edit it — you store the tangle
once, under a descriptive name, and *call* it.

Naming is not bureaucracy here; it is the entire maintenance strategy. This
manual's convention:

- `CMD_<NAME>` — a `$`-command.
- `FN_<NAME>` — a ufunction (a subroutine).
- `DATA_<NAME>` or a system prefix — stored data.

Pick your own convention if you prefer, then be *relentless* about it. The
coder who inherits your object at 2 a.m. — very possibly future you — reads
attribute names first and code second.

> **Daemon Studios house standard (flagged as such):** on Billy's games this
> idea is scaled all the way up — one system lives on one dedicated global
> object in the Master Room, its commands, help, and data tables together,
> every global object carries a header attribute saying what it is and what
> commands it holds, and a registry lists every such object. A ufunction is
> the same instinct at attribute scale: *a named place for a named job.*

### Extracting our first ufunction

In Lesson 1's command, the per-player work is the `switch()` on the player's
`SEX` attribute. That chunk has one moving part: the dbref being processed,
which inside `iter()` is `##`. Lift it into its own attribute, with two
changes:

- `##` becomes `%0` — inside a ufunction, inputs arrive as parameters
  (next section), and the first parameter is `%0`.
- The whole body is wrapped in `[ … ]`, so it evaluates wherever it is
  called from, even mid-sentence after literal text (Rule 4, Lesson 1).
  Bracketing a ufunction body in full is cheap insurance; make it a habit.

```text
&FN_SEX <object>=[switch(lcstr(xget(%0, sex)), f*, ucstr(name(%0)), m*, %T[name(%0)], name(%0))]
```

Now call it. The function `u(<attribute>, <parameters…>)` evaluates an
attribute as code:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[iter(lwho(), u(FN_SEX, ##), , %R)]
```

Inside the `iter()`, each dbref (`##`) is handed to `u(FN_SEX, ##)`, which
runs `FN_SEX` with that dbref as its `%0`. Same output as Lesson 1 — but now
the display logic has a name, a home, and exactly one place to fix. Change
how names are decorated by editing `FN_SEX` alone; the command never moves.

You can nest this as deep as you like — a `FN_MYWHO` that does the whole
`iter()` and is itself called by a one-line command, for instance. Two honest
costs to weigh before you do:

- **Indirection hides flow.** Every layer you add is a layer a debugger must
  unfold. Extract when a chunk is *reused* or *independently testable*, not
  merely because it is long.
- **Command-matching cost.** The server scans a command object's attributes
  looking for `$`-patterns. Function attributes are not commands; on
  TinyMUX 2.12 you can mark an individual attribute so the server skips it
  during command matching — see `help @set` for attribute flags, and treat
  the exact mechanism as **UNVERIFIED** until you have read your own server's
  help. On a small tutorial object the cost is negligible either way; on a
  global object holding hundreds of attributes, it is worth knowing about.

### Parameters, precisely

- A ufunction accepts up to **ten** parameters, referenced as `%0` through
  `%9`, in the order they were passed: `u(FN_EXAMPLE, alpha, beta)` puts
  `alpha` in `%0` and `beta` in `%1`.
- Parameters are how code stays honest. A ufunction that secretly reaches
  out and reads global state is a ufunction you cannot test in isolation.
  Pass what it needs.
- `$`-command patterns feed the same slots: each `*` wildcard in a pattern
  captures into the next `%` register, in order — Lesson 4 builds whole
  commands on this.

### `u()` is not `v()` — the distinction that bites everyone once

| | `v(<attribute>)` | `u(<attribute>, …)` |
|---|---|---|
| Returns | The attribute's stored text, **as-is** | The attribute's contents **evaluated as code** |
| Can take parameters | No | Yes |
| Can read another object's attribute | No — same object only | Yes: `u(<dbref>/<attribute>, …)` |
| Use it for | Data | Subroutines |

Mnemonic, kept from the original lesson because it is perfect: **`v()` gives
you the *value*; `u()` *uses* the attribute.**

Reaching across objects with `u(#1234/FN_THING, …)` (example dbref) is how
shared libraries work on a real game — one well-tested formatter on a parent
or global object, called by fifty commands. It is also a trust boundary:
evaluating another object's attribute runs it with permissions that depend
on flags and ownership. Only call code you have read, from objects whose
owner you trust. *(Modern security practice, and a Daemon Studios house
standard for global objects: globals are set `INHERIT` and `SAFE`, never
`WIZARD`-flagged, precisely so what their code may do is bounded and
auditable.)*

---

## Cosmetic coding: displays that survive other people's screens

Data manipulation is the glamorous half of coding. The other half — the
half your users actually experience — is presentation. Four disciplines
cover most of it.

### Discipline 1: Design to a width, and design for the reader you cannot see

The original lesson's rule was *code for a 78-column screen*, and the number
still earns its keep: 78–80 columns is the width that survives a desktop
client, a split-screen laptop, and a phone in portrait without wrapping your
careful columns into soup. What has changed since is *who else is reading*:

- **Variable-width fonts** destroy column alignment built on spaces counted
  by eye. Test your display in a monospace font — that is the contract MU*
  text has always assumed — but do not build anything whose *meaning*
  depends on pixel-perfect alignment.
- **Screen readers** read your display aloud, linearly. A table that only
  makes sense as a two-dimensional picture is a table some players cannot
  use. Keep rows self-describing, avoid conveying information by position
  alone where a label can carry it, and never — ever — convey information
  by colour alone.
- **Mobile clients** wrap aggressively. Fixed-width columns up to your
  design width, with graceful wrapping beyond it, beat a 140-column
  masterpiece that shatters on a phone.

### Discipline 2: Justify with functions, never with tabs

It is tempting to separate columns with `%T`. Resist. A tab advances to the
next tab stop *on the reader's client*, at a width *their* settings choose —
3 spaces for one player, 8 for another, and a spoken pause for a third. You
do not control it, so it cannot align anything.

The justification functions can. All three pad a string to an exact total
width with a fill character (a space, if you do not specify one):

```text
think [ljust(Word, 10, +)]%R[rjust(Word, 10, +)]%R[center(Word, 10, +)]
```

```text
Word++++++
++++++Word
+++Word+++
```

- `ljust(<text>, <width>, [<fill>])` — text left, padding right. Use it for
  every column **except the last**: a column needs justifying only because
  something follows it.
- `rjust(…)` — padding left; for numbers, which read best right-aligned.
- `center(…)` — padding both sides; for titles.

Rebuild `FN_SEX` as a two-column row — name, then the `SEX` value — with the
name held to a 25-wide field:

```text
&FN_SEX <object>=[ljust(name(%0), 25)][xget(%0, sex)]
```

Run `+mywho`. Names now start at the same column on every line, and the
second column starts at the same column on every line, on every client,
because the padding is *in the text*, not in the reader's settings.

### Discipline 3: Never display a blank where "not set" is the truth

Run that version on a real game and some rows will have an empty second
column: the player never set `@sex`. A blank is ambiguous — broken code?
missing data? deliberate privacy? — and ambiguity in output reads as
bugginess. Say which it is.

`default(<object>/<attribute>, <fallback>)` returns an attribute's value if
the attribute exists, is readable, and is non-empty — and your fallback
otherwise:

```text
&FN_SEX <object>=[ljust(name(%0), 25)][default(%0/SEX, Not set.)]
```

Every row now carries information in both columns. This is a robustness
habit, not a cosmetic one: code for the data you *wish* users entered, and
you will spend your life explaining blanks; code for the data they
*actually* enter, with explicit fallbacks, and your displays explain
themselves. One caution: `default()`'s fallback also fires when the
attribute exists but you may not *read* it. For display code that is usually
the behaviour you want; for code making decisions, test existence and
permission separately (`hasattr()`, `controls()`) rather than letting a
fallback mask the difference.

### Discipline 4: Truncate before you justify

Justification pads short text. It does nothing to long text — a 40-character
name in a 25-wide field simply overflows and shoves the rest of the row
sideways. Pair every justified field with `left(<text>, <n>)`, which returns
the leftmost *n* characters, and leave one column of breathing room:

```text
ljust(left(<text>, 24), 25)
```

"Take 24, display in 25" guarantees at least one space between this column
and the next, no matter what a player names themselves.

Now apply all four disciplines to a genuinely better row. Many games let a
character carry a `FULLNAME` attribute — the character's full in-character
name, as distinct from the login name. Display the full name if there is
one, the login name if not, truncated and justified, beside the `SEX`
column with its own honest fallback:

```text
&FN_SEX <object>=[ljust(left(default(%0/FULLNAME, name(%0)), 24), 25)][default(%0/SEX, Not set.)]
```

Read it inside-out, the Lesson 1 way: for the player in `%0`, fetch
`FULLNAME`, falling back to their name; keep the leftmost 24 characters;
pad to a 25-wide field; then append their `SEX`, or `Not set.`. That one
line is most of production display coding in miniature.

---

## Colour: power tool, not wallpaper

The `ansi(<codes>, <text>)` function wraps text in colour/formatting codes —
`ansi(hc, text)` for highlight cyan, and so on; read `help ansi()` on your
server for the code letters, because TinyMUX and PennMUSH historically
disagree about the `%`-substitution spellings for colour while agreeing on
`ansi()` itself.

The 2026 rules for colour are stricter than the original lesson's, because
we know more about who is reading:

1. **Colour enhances; it never carries meaning alone.** "Staff names are
   red" fails colour-blind players, monochrome clients, and screen readers
   simultaneously. Pair every colour distinction with a textual one — a
   marker, a label, a column.
2. **Respect the player's switch.** Well-behaved display code checks whether
   the *viewer* wants ANSI before sending it, rather than forcing the
   coder's taste on every screen. How your game tracks that preference is
   game-specific — **UNVERIFIED** as a universal mechanism; follow your
   game's own convention.
3. **No flashing. No rainbow walls of text.** Beyond taste: flashing text is
   an accessibility hazard, and several modern clients suppress it outright,
   which means your emphasis silently vanishes for exactly the players
   most affected by it.
4. **Beware invisible width.** ANSI codes are characters in the string even
   though they take no screen columns. Justifying or truncating a string
   *after* colouring it counts the codes and misaligns or clips the text.
   Colour the already-formatted field, and test the result — the exact
   interplay of `ansi()` with `left()`/`ljust()` in the original lesson's
   example is a known trap on modern servers; treat any
   colour-inside-truncation construction as **UNVERIFIED** until you have
   run it on your own game and measured the output.

Used sparingly — a header, a warning, a status that also has a word for
itself — colour genuinely helps. Used as decoration-by-default, it taxes
every reader to pay for the coder's fun.

---

## Headers and footers: frame it once, share it forever

A display framed by a header and footer reads as *a thing*, distinct from
the poses and chatter flowing around it. Build the frame as ufunctions,
parameterised by title, and every command you ever write can share them:

```text
&FN_HEADER <object>=[repeat(=, 78)]%R[center(ucstr(%0), 78)]%R[repeat(=, 78)]%R
&FN_FOOTER <object>=%R[repeat(=, 78)]
```

- `repeat(<text>, <n>)` repeats a string — here, a rule of `=` exactly as
  wide as our design width. (The original built its pattern from a repeated
  two-character motif, `39 × 2 = 78`; the arithmetic is the point, not the
  motif. Make the rule's width a number you chose on purpose.)
- `%0` is the title, passed in by the caller, centred and upper-cased.
- The header ends with `%R` so the body always starts on a fresh line; the
  footer begins with `%R` so it never glues itself to the last row.

These must be called with `u()` (or otherwise evaluated): read them with
`v()` and you will display the literal text `[repeat(=, 78)]…`, which is
Rule-`v()`-vs-`u()` making its point one last time.

Wire them into the command:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[u(FN_HEADER, MYWHO)][iter(lwho(), u(FN_SEX, ##), , %R)][u(FN_FOOTER)]
```

Run it:

```text
==============================================================================
                                     MYWHO
==============================================================================
<rows, one per connected player>
==============================================================================
```

Starting to look like the commands on a real game — because it now *is*
built the way they are: a thin command, named subroutines, shared furniture.

> **Daemon Studios house standard (flagged as such):** shared formatters
> like these live in exactly one place on Billy's games — a shared-function
> parent or the game's data/formatter object — and are called, never copied.
> "Write once, call everywhere" is the house phrasing. If three of your
> commands each carry their own slightly different header code, you do not
> have three headers; you have a future inconsistency with a head start.

## Debugging notes for this lesson

- **Row shows literal function text** → you read a code attribute with `v()`
  where you needed `u()`, or lost a `[` bracket.
- **Columns wander only for long names** → you justified without truncating.
  Add `left()`.
- **A ufunction works with `think u(…)` but not in the command** → check
  what parameter the command is actually passing; `examine` the command
  attribute and count the wildcards/registers.
- **Everything after a point vanishes** → an unmatched bracket or parenthesis
  is swallowing the rest of the evaluation. Shrink the code until it comes
  back (Lesson 1's checklist).

## Exercises

1. Add a third column — the player's location name, `name(loc(%0))` — with
   its own width, truncation, and a fallback for players whose location you
   may not read. Justify every column except the last.
2. Rename `FN_SEX` to something honest — it displays a *row*, not a sex
   check — and update every caller. (On TinyMUX, `@mvattr` moves/renames an
   attribute — **UNVERIFIED** spelling on your build; check `help @mvattr`.)
   Notice how the naming convention made the callers easy to find.
3. `@decompile`, save, and commit. Message: `Lesson 2: ufunctions + display`.

## Where this goes next

Lesson 3 finishes `+mywho` as a serious tool: registers (`setq()`/`setr()`)
for values used more than once, set operations for cleaning a list,
`ifelse()` versus `switch()`, and the arithmetic of idle time — days, hours,
minutes, and seconds computed from raw seconds with `div()` and `mod()`.

---

*Daemon Studios house standards referenced in this lesson (house standards,
not universal rules): one system = one object with header + registry;
shared formatters written once and called everywhere; global objects
INHERIT/SAFE, never WIZARD-flagged. Full text: `~/MUX-STANDARDS.md`.*
*Flagged UNVERIFIED in this lesson: per-attribute command-matching flags on
TinyMUX 2.12; a universal viewer ANSI-preference mechanism; ANSI codes'
interaction with `left()`/`ljust()` width counting; `@mvattr` spelling.
Verify each against your own server's help before relying on it.*
