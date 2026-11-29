# Moe's MUSH Code Manual — Lesson 6: Writing an IC Time System (2026 Update)

> **Original:** *Moe's MUSH Code Manual, Lesson 6 — "Writing an IC Time
> System" / "What Time Is It?"*, by Moe.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, at
> `!MUX Files/Manuals/!Moe_s MUSH Code Manual/Writing an IC Time System.txt`
> **2026 update by Vael for Billy Mott (Daemon213)** — 2026-11-28.
> A new manual in fresh wording on the same topic and scope as the original;
> not a copy of the original text. Credit for the original lesson, its
> structure, and its worked example stays with Moe.
>
> **Target platform:** TinyMUX 2.12 first. PennMUSH / TinyMUSH differences are
> flagged in place. Anything not verified against TinyMUX 2.12 is marked
> **UNVERIFIED** rather than guessed.

---

## Why a game needs its own clock

Everything before this lesson worked in one room, or for one user at a
time. A time system is your first truly **global** system: every player,
every room, every scheduled event reads the same answer to "what time is
it in the world?" — and on most roleplaying games that answer is *not*
real time. The world runs faster than the players live: **2 IC hours per
real hour (2:1)**, or **3:1**, or a ratio chosen so a game evening contains
a full IC day of scenes.

This lesson builds that clock the way the original did — because the
design is genuinely good — and then, in a section new to the 2026 edition,
connects it to the thing a modern grid actually needs from a clock:
**room descriptions that change with the IC time of day and the IC
season.**

Prerequisites are Lessons 1–3 in earnest: lists, ufunctions, parameters,
registers, and the `div()`/`mod()` discipline from the idle-time column.
The clock is that same arithmetic, pointed at the calendar.

## The one idea: an epoch, a rate, and elapsed time

Forget dates for a moment. The whole system is three facts:

1. **A real-world starting instant** — the *epoch*. At that moment, the
   game's clock was at a known IC date and time.
2. **An IC starting date** — what the calendar read at the epoch.
3. **A rate** — how many IC seconds pass per real second (2 at 2:1).

From those, the IC "now" is pure arithmetic, forever:

```text
IC now  =  IC start  +  (real seconds since epoch) × rate
```

No timers, no ticking attributes, nothing to drift, stall, or need
resetting after a reboot: every query *recomputes* the present from the
epoch. The original lesson explained this with vectors — a known position
plus a displacement at a known rate — and the vector functions below are
how the addition is done. The intuition to keep is simpler: **a clock you
calculate cannot be wrong in the way a clock you maintain can.** It can
only be configured wrong, once, in one place — which is why the
configuration lives in data attributes, documented, and nowhere else.

### What the server gives you

- `secs()` — real seconds since the Unix epoch (1970-01-01 00:00 UTC, for
  practical purposes; the original's "December 31, 1969, 7 p.m." is the
  same instant seen from a US time zone).
- `convtime(<date string>)` — converts a date/time string to that same
  seconds count, so you can *choose* your epoch in human terms and store
  it as a number. Verify its accepted format in `help convtime` on your
  server; the worked example below uses the classic form
  `Mon Jan 01 12:00:00 2001` → `978368400`, carried from the original
  lesson and treated as **UNVERIFIED** until you reproduce it with
  `think [convtime(Mon Jan 01 12:00:00 2001)]` on your own game.
- `vadd(<list>, <list>)` — element-wise addition of two equal-length
  lists ("vector add"). This is how a broken-down elapsed time
  (`years months days hours minutes seconds`) is added to a broken-down
  start date in a single operation. The vector family (`vsub()`,
  `vmax()`, and friends — **UNVERIFIED** full roster on 2.12; check
  `help vector`) exists on the major codebases, but this lesson needs
  only `vadd()`.

## Step 1 — The clock object and its configuration

Per the organisation rules you have been building toward — and, at game
scale, a Daemon Studios house standard (flagged as such): **one system =
one global object** in the Master Room, carrying a header that says what
it is, its commands, and its configuration. Our clock object (placeholder
`<clock>` in the examples) starts with two data attributes:

```text
&DATA_START_SECS <clock> = 978368400
&DATA_START_DATE <clock> = 1200 01 01 00 00 00
```

- `DATA_START_SECS` — the epoch, in Unix seconds: real noon on
  1 January 2001 in the example. Choose *your* game's actual launch
  moment (or any fixed past instant) and store `convtime()` of it.
- `DATA_START_DATE` — the IC date at that instant, as a six-field list:
  `year month day hour minute second`. The example opens at midnight on
  1 January, IC year 1200. Midnight is deliberate: start at the top of a
  day and the day-boundary arithmetic stays honest.

Add the rate as data too — the original folded it into constants inside
the code, and making it an attribute is the 2026 edition's first
improvement, because a rate you can see is a rate staff can discuss:

```text
&DATA_RATE <clock> = 2
```

And the calendar's shape, also as data (this lesson's worked numbers use
a 365-day year of twelve 30-day months for the core calculation, then
refine it — see Step 4):

```text
&DATA_DAYS_IN_YEAR  <clock> = 365
&DATA_DAYS_IN_MONTH <clock> = 30
```

> **Daemon Studios house standard (flagged as such):** configuration as
> data attributes on the system object, a header attribute on every
> global object, and the object registered in the game's registry. A
> future coder — or a future *you* — should be able to `examine` the
> clock and learn its epoch, rate, and calendar without reading a single
> line of its code first.

## Step 2 — Deriving the unit sizes

All conversion constants fall out of two numbers: the rate, and the
length of an IC day in IC seconds (86,400 — a normal day; your setting
may differ, and if it does, *that* is a data attribute too).

At rate *R*, one IC day passes in `86400 / R` **real** seconds:

| Rate | Real seconds per IC day | Real seconds per IC year (365 d) | Real seconds per IC month (30 d) | Real seconds per IC hour | Real seconds per IC minute |
|---|---|---|---|---|---|
| 1:1 | 86,400 | 31,536,000 | 2,592,000 | 3,600 | 60 |
| 2:1 | 43,200 | 15,768,000 | 1,296,000 | 1,800 | 30 |
| 3:1 | 28,800 | 10,512,000 | 864,000 | 1,200 | 20 |

Do not type these constants into code from a table in a manual — this one
included. Compute them in the code from `DATA_RATE` (or store them as
derived data attributes and document the derivation), so that changing
the rate cannot leave a stale constant behind in one formula. The single
most common clock bug in the wild is a system that is 2:1 in five places
and 3:1 in a sixth.

## Step 3 — The heart: `FN_MAKE_TIME`

One ufunction answers everything: *given the configuration, what is the
IC date-time right now, as a six-field list?* Every command and every
consumer (including the dynamic descriptions of Step 6) calls this and
only this.

The method is Lesson 3's idle conversion, scaled up — divide out the
largest unit, carry the remainder down, reusing one register because each
step consumes the previous value before replacing it:

```text
&FN_ELAPSED <clock> = [sub(secs(), v(DATA_START_SECS))]
&FN_MAKE_TIME <clock> = [vadd(v(DATA_START_DATE), [div(setr(0, u(FN_ELAPSED)), [u(FN_SECS_YEAR)])] [div(setr(0, mod(%q0, [u(FN_SECS_YEAR)])), [u(FN_SECS_MONTH)])] [div(setr(0, mod(%q0, [u(FN_SECS_MONTH)])), [u(FN_SECS_DAY)])] [div(setr(0, mod(%q0, [u(FN_SECS_DAY)])), [u(FN_SECS_HOUR)])] [div(setr(0, mod(%q0, [u(FN_SECS_HOUR)])), [u(FN_SECS_MIN)])] [mod(%q0, [u(FN_SECS_MIN)])])]
```

where the unit sizes are themselves tiny ufunctions of the rate — for the
2:1 worked example, `FN_SECS_YEAR` returns 15768000, `FN_SECS_MONTH`
1296000, `FN_SECS_DAY` 43200, `FN_SECS_HOUR` 1800, `FN_SECS_MIN` 30.
(In production code, computing `u(FN_ELAPSED)` once into a register
*before* the chain, rather than inside the first `setr()`, reads better;
the shape above keeps the original lesson's structure visible. Either
way: compute elapsed **once** — two calls to `secs()` a breath apart can
straddle a boundary and produce a date that never existed.)

What comes out is a list like `1201 03 14 09 41 22`: year, month, day,
hour, minute, second. Everything downstream is formatting.

**Hand-trace it once.** Pick a real elapsed figure, work the chain on
paper, and compare against `think [u(<clock>/FN_MAKE_TIME)]`. A clock
nobody has traced is a clock that will be discovered wrong by a player,
in a scene, at the worst moment.

**A note on seconds:** at 2:1, each real second is two IC seconds, so the
seconds field moves in steps and is, in the original's cheerful phrase,
not worth being picky about. Most games display to the minute and stop.
Decide your display precision deliberately and be consistent everywhere.

## Step 4 — Real calendars: months of unequal length

A 30-day-month calendar is a fine teaching model and a poor real one:
February exists. If your setting uses the Gregorian months, the honest
approach is to change *where the approximation lives*:

- Let `FN_MAKE_TIME`'s coarse pass determine the **year** and the
  **day-of-year** (total IC days elapsed within the current year), then
  resolve month and day-of-month from a **cumulative-days table** — data,
  not code branches:

```text
&DATA_MONTH_STARTS <clock> = 0 31 59 90 120 151 181 212 243 273 304 334
&DATA_MONTH_NAMES  <clock> = January February March April May June July August September October November December
```

The month is the last entry in `DATA_MONTH_STARTS` that is ≤ the
day-of-year; the day-of-month is the difference, plus one. (The original
lesson implemented this lookup as a `switch()` of thresholds — the
`GETMONTH` function — returning the month and its starting offset
together. That construction still works; the 2026 preference is the same
logic driven by the table, so a setting with eight festivals or thirteen
moons changes *data*, not code. **Daemon Studios house standard, flagged:
data in tables, not code branches.**)

Leap years, if your setting has them, are one more table/rule at exactly
this layer — the year calculation consults the leap rule before the
day-of-year is trusted. Implement it if your fiction needs it; document
it in the header either way, including the words "no leap years" if that
is the decision. A calendar's edge cases decided silently are future
arguments pre-loaded.

Month *names* come from the same table approach rather than a twelve-case
`switch()`:

```text
&FN_MONTH_NAME <clock> = [extract(v(DATA_MONTH_NAMES), %0, 1)]
```

One function, any calendar: rename the months in the data and the whole
game follows — which is how a setting with its own calendar (eight
divisions, named sabbats, regnal years) gets its dates without a rewrite.

### Day of the week

Weeks are a pure cycle: day-of-week is the total IC days elapsed,
modulo 7, offset by the weekday of your start date. Keep the offset as
data (`DATA_START_WEEKDAY`), compute `mod(<total IC days>, 7)`, and map
through a names table exactly like the months. Do **not** copy a weekday
table from any manual — the original's example table was calibrated to
specific real-world years (its note about calendars repeating in an
11-year rhythm is the tell). The *method* is portable; the *offset* is
yours to derive from your own start date, and to verify against a date
whose weekday you know.

## Step 5 — The player commands: `+time` and `+date`

Two thin commands — thin because `FN_MAKE_TIME` did the work:

```text
&CMD_TIME <clock> = $+time:@pemit %#=The current time is: [u(FN_FORMAT_TIME)]
&CMD_DATE <clock> = $+date:@pemit %#=The current date is: [u(FN_FORMAT_DATE)]
```

`FN_FORMAT_DATE` takes fields 1–3 of `FN_MAKE_TIME`'s output
(`extract(…, 1, 3)`), converts the month through `FN_MONTH_NAME`, and
assembles `Month Day, Year`. `FN_FORMAT_TIME` takes fields 4–6 and, for
a 12-hour display, does Lesson 3's trick once more: test the hour with
`gt(…, 12)`, subtract 12 and record PM if so, AM if not, keeping the
hour in a register while the suffix is decided. Zero-pad minutes and
seconds (`rjust(…, 2, 0)` does it) — `9:5` is a bug report waiting for a
reporter; `9:05` is a clock. Games in military or 24-hour settings skip
the conversion and say so in their help.

Both commands ship **with help text** — syntax, what ratio the game runs,
and whether the time shown is IC. *(Daemon Studios house standard,
flagged: a command does not ship without help.)* And both are global
commands: the clock object lives in the Master Room with the
`COMMANDS`-offering setup your codebase requires, registered like every
other global (house standard, §Step 1).

**Testing the commands is part of the build, not an afterthought:**
compute by hand what `+date` should say one real hour after your epoch at
your rate, and check the game agrees. Then test a boundary — set a test
epoch minutes before IC midnight (on a scratch object, never by moving
the production epoch) and watch the day, month, and year roll over
correctly. Clocks fail at boundaries, not at midday.

---

## Step 6 — NEW IN 2026: feeding dynamic room descriptions

Here is what a modern grid asks of its clock, and the reason this lesson
was worth updating rather than merely reprinting.

> **Daemon Studios house standard (Billy, 2026-11-28 — flagged as a house
> standard): grid descriptions change with the time of day and with the
> seasons.** Time-of-day variants — dawn / day / dusk / night as the
> standard target, day/night as the minimum — and seasonal variants are
> driven by the game's coded time system, with the room's base
> description as the fallback. Outdoor rooms carry the full variation;
> indoor rooms vary only where light or a window makes it true. OOC
> rooms are the exception and may stay static; **no** room is left
> undescribed. On Billy's games the description variants are implemented
> through Keran's Weather and Time room parents from his code repository
> (evaluated and adopted under the donor protocol) — the clock in this
> lesson is the teaching-scale engine that supplies the same two facts
> those parents consume: **what part of the day is it, and what season
> is it?**

So the clock grows two more public ufunctions — small, pure, and
callable from room-parent code:

```text
&FN_DAYPART <clock> = [switch(extract(u(FN_MAKE_TIME), 4, 1), 5, dawn, 6, dawn, 7, dawn, 8, day, 9, day, 10, day, 11, day, 12, day, 13, day, 14, day, 15, day, 16, day, 17, dusk, 18, dusk, 19, dusk, night)]
&FN_SEASON <clock> = [switch(extract(u(FN_MAKE_TIME), 2, 1), 3, spring, 4, spring, 5, spring, 6, summer, 7, summer, 8, summer, 9, autumn, 10, autumn, 11, autumn, winter)]
```

- `FN_DAYPART` maps the IC hour to `dawn` (05–07), `day` (08–16),
  `dusk` (17–19), and `night` (everything else, as the default).
  The boundaries are **your setting's** — a polar summer, a tidally
  locked world, or a city that wakes at noon all redraw them; the
  boundaries belong in data beside the other configuration if your game
  expects to tune them. (A `switch()` with this many literal cases is
  acceptable here because the cases *are* the configuration at tutorial
  scale; the table-driven version extracts the hour-ranges into a data
  attribute, and is the production form.)
- `FN_SEASON` maps month → season with winter as the default
  (Dec–Feb), spring Mar–May, summer Jun–Aug, autumn Sep–Nov.
  Southern-hemisphere and non-Earth calendars remap the data, not the
  concept.

A room then carries its variants as attributes — at teaching scale:

```text
&DESC_BASE  <room> = …
&DESC_DAY   <room> = …
&DESC_NIGHT <room> = …
&DESC_DAWN  <room> = …
&DESC_DUSK  <room> = …
```

— plus seasonal variants or season-combined variants as your parent
system supports — and the room's *evaluated* description selects:

```text
[default(me/DESC_[u(<clock>/FN_DAYPART)], v(DESC_BASE))]
```

Read it as the whole pattern in one line: ask the clock for the daypart,
look for that variant **on this room**, and fall back to the base
description if the variant was never written. The fallback is not a
failure state; it is the contract that lets a grid adopt dynamic
descriptions room by room without a single undescribed room ever
appearing mid-migration. (On a Daemon Studios game, this selection logic
lives **on the room parent**, written once — parents over per-object
code, house standard — and rooms carry only their prose. Every variant
field a room's parent supports is expected to be filled with written
prose for that room; a partial variant set is a known defect at the
verification gate, not a style choice.)

Two design warnings from hard experience:

1. **Descriptions never hard-code a time or a season.** The moment a
   base description says "in the evening light…" it is wrong three
   times a day forever. Time-specific prose lives in the time-specific
   variant; the base stays neutral.
2. **The clock is a dependency of the grid.** If `FN_MAKE_TIME` is
   wrong, every room in the game is wrong in chorus. That is the
   argument for the clock's boring virtues: one object, one
   configuration, hand-traced, boundary-tested, registered — and for
   checking the repository first (Keran's system, Gwen's compact
   time/weather functions) before building your own, per the donor
   protocol. This lesson teaches the principles so you can *evaluate*
   those systems, not so you must always hand-roll.

### Weather, moons, and other children of the clock

Once a trusted `FN_MAKE_TIME` exists, neighbouring systems hang off it
the same way: a season function feeds weather tables; a lunar cycle is
another modulo over total IC days; NPC schedules, shop hours, and event
announcements read `FN_DAYPART`. Build each as its own object reading
the clock (one system = one object), never by growing the clock into a
monolith. The clock's job is to know what time it is. Everything else
is commentary.

---

## Running the game on your clock: 2026 operations notes

- **Time zones are a community feature, not a footnote.** Your players
  are distributed; the game clock is the shared fiction that lets a
  player in another hemisphere ask "is it night there yet?" and get a
  game answer. Publish the ratio and the current IC date somewhere
  persistent (help file, game wiki/Discord) — and never silently change
  the rate or epoch of a live game. A clock change is a continuity
  event; it goes through staff announcement like any other.
- **Restarts do not touch this clock.** Because "now" is recomputed
  from the epoch, a reboot, a checkpoint restore, or a host migration
  leaves IC time exactly where real time says it should be. That
  property is worth stating in your findings file the day you install
  the system, because the first post-restart panic is always about the
  clock.
- **Back it up like everything else:** the clock object is in your
  regular `@decompile` exports and git history (house standard:
  version-controlled softcode exports). Its configuration attributes
  are three numbers and two tables; losing them loses the calendar.
- **Session scheduling in 2026** runs on the IC clock more than the
  original era expected: scenes are announced as "IC evening, real
  Saturday 8 p.m. Eastern," and `+scene`/event systems read the same
  `FN_MAKE_TIME`. Keep the conversion honest in both directions.

## Proof — before this clock is "the game's clock"

1. Hand-traced `FN_MAKE_TIME` against a known elapsed interval.
2. `+time`/`+date` verified at a rollover boundary on a scratch object.
3. Both branches of the AM/PM logic exercised (both-branch proof).
4. `FN_DAYPART` checked at all four boundaries; `FN_SEASON` at all
   four of its boundaries.
5. One test room's dynamic description observed at two different
   dayparts (advance a *test* clock's epoch — never the production
   one), with the base fallback confirmed by removing a variant.
6. Findings written, clock registered, code exported and committed.

## Debugging notes for this lesson

- **Whole game is off by a fixed amount** → the epoch or start date is
  wrong, once, in configuration. This is the design working as intended:
  one place to fix.
- **Off by a growing amount** → a rate inconsistency: one formula still
  holds an old constant. Search every attribute for the stale number.
- **Day rolls over at the wrong hour** → start date was not midnight,
  or a unit size used real seconds where IC seconds were meant (or
  vice versa). Re-derive the table in Step 2 from your rate.
- **Month/day subtly wrong late in the year** → the 30-day
  approximation is still live somewhere the real-calendar layer was
  meant to govern. The two layers must not share a calculation.
- **Descriptions stuck on one variant** → the room is reading a cached
  or hard-coded daypart, or the variant attribute name the selector
  builds does not match the name the builder set. `examine` the room;
  compare character by character.

## Exercises

1. Reconfigure the tutorial clock to 3:1 by changing **data only**. List
   every attribute you touched; if code changed, find the constant that
   should have been data and fix it.
2. Add a `DATA_MONTH_NAMES` calendar of your own invention (eight
   divisions, your names) and show `+date` speaking it — data change
   only.
3. Write `FN_DAYPART`'s table-driven form, and note what a room parent
   would need from the clock to select a *season × daypart* combined
   variant.
4. `@decompile`, save, commit: `Lesson 6: IC time + dynamic desc feed`.

## The series, complete

You began with `Hello, world!` in an attribute. You end with a
game-wide clock feeding a living grid. Between those points you have
the working core of mushcode as it is still practised in 2026: lists
and delimiters, commands and functions, ufunctions and parameters,
registers, justified and honest displays, a multi-command system
sharing one data design, and time itself as arithmetic over an epoch.

The original manual promised a Lesson 7 on debugging that does not
survive in the preserved set; this 2026 edition has instead folded a
debugging checklist into every lesson, where the bugs actually live.
What you build next is yours — check the repository first, write it
once, prove it with a character who is not a wizard, and keep the
credits on the work you learned from. That last habit is how manuals
like Moe's survive thirty years to be updated at all.

---

*Daemon Studios house standards referenced in this lesson (house
standards, not universal rules): dynamic descriptions (time of day +
seasons) with base fallback and all parent-supported variant fields
filled; one system = one global object with header + registry; data in
tables; repository-first/donor protocol (Keran's Weather and Time as
the adopted dynamic-description system); proof/verification gate.
Full text: `~/MUX-STANDARDS.md` §§5, 6, 9, 14.*
*Flagged UNVERIFIED in this lesson: the exact `convtime()` result and
accepted format, and the full vector-function roster, on TinyMUX
2.12 — reproduce both against your own server's help before relying
on them.*
