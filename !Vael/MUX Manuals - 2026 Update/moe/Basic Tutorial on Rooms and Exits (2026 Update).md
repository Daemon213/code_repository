# Moe's MUSH Code Manual — Basic Tutorial on Rooms and Exits (2026 Update)

> **Original:** *Moe's MUSH Code Manual — "Building, Ya Dig? / Basic Tutorial on
> Rooms and Exits"*, by Moe.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, at
> `!MUX Files/Manuals/!Moe_s MUSH Code Manual/Basic Tutorial on Rooms and Exits.txt`
> **2026 update by Vael for Billy Mott (Daemon213)** — 2026-11-28.
> A new manual in fresh wording on the same topic and scope as the original; not
> a copy of the original text. Credit for the original lesson and its barn
> example stays with Moe.
>
> **Target platform:** TinyMUX 2.12 first. PennMUSH / TinyMUSH differences are
> flagged in place. Anything not verified against TinyMUX 2.12 is marked
> **UNVERIFIED** rather than guessed.

---

## What building actually is

Every place you have ever roleplayed in on a MU* — every tavern, starship
bridge, and rain-slick alley — is a **room**: a database object that contains
players, things, and exits. Building is the craft of making those rooms,
connecting them so the geography makes sense, and writing them so a player
standing in one can *feel* where they are.

This lesson builds a complete, tiny project from nothing: a **Barn** with a
**Hayloft** above it. Two rooms, four exits, every standard message set, one
hidden exit — and, along the way, every fundamental building command you need:
`@dig`, `@open`, `@link`, `@describe`, the exit message family, `@set`, and
`@edit`.

### Before you type anything (2026 edition)

- **Permission.** Many games restrict building to approved builders, a
  building zone, or a quota system. Read your game's building policy
  (`news`, boards, or its wiki/Discord) *before* you dig. Digging first and
  asking later is how projects get nuked.
- **Sketch the map.** Two minutes with a notebook — or a grid in any notes
  app — saves an hour of untangling. Know which rooms exist, what connects to
  what, and in which direction, before the first `@dig`.
- **Budget.** On a stock configuration a room costs 10 pennies to `@dig` and
  an exit 1 penny to open and 1 to link, and most games also enforce an object
  **quota**. Your game's numbers may differ — check `help @dig` and your
  quota display — but the habit is universal: design a project your budget
  can finish. A half-linked build is worse than a smaller completed one.
- **Record your dbrefs as you go.** The server tells you each new object's
  number as it is created. Write them down. Finding them again later costs
  time, and on some games an expensive `@search`.

> **Daemon Studios house standard (flagged as such):** on Billy's games,
> *every* room — IC, OOC, staff, chargen — carries a written description
> before its tranche of work is called done; an undescribed room fails
> verification. IC rooms also get **dynamic descriptions** that change with
> time of day and season, driven by the game's coded time system (see
> Lesson 6 of this manual). The static descriptions taught here are the
> foundation those dynamic variants hang from — and the fallback text a
> dynamic room shows when no variant applies. OOC rooms are the one
> exception and may stay static.

---

## The four object types, and the dbref

Everything in the database is one of four types:

| Type | What it is | Created by |
|---|---|---|
| **Player** | A character — the object a human connects to | `create` at the connect screen / staff |
| **Room** | A place; a container other objects sit in | `@dig` |
| **Exit** | A one-way connection from one room to another | `@open` |
| **Thing** | Everything else: props, vehicles, code objects, NPC puppets | `@create` |

Every object has a **dbref** — database reference, written `#` followed by a
number — and that number is the one unambiguous way to refer to it. Names get
reused, renamed, and duplicated; dbrefs do not. In listings you will see a
dbref decorated with a type letter and flags, e.g. `Barn (#100R)`: the `R`
says *room*. Build the habit now: **when precision matters, address objects
by dbref.**

In all examples below, dbrefs such as `#99`, `#100`, `#101` are **example
dbrefs**, chosen to continue the original lesson's numbering. Your game will
assign different numbers; substitute your own recorded numbers everywhere.

## Exits are one-way — the idea everything hangs on

An exit is **not a door**. A door is one object that works in both
directions. An exit carries you from exactly one source room to exactly one
destination room, and stops existing as a route the moment you arrive. To
walk back, you need a *second* exit, in the other room, pointing home.

Hold that picture and building stops being confusing:

- Two connected rooms = **two exits**, one in each room.
- A one-way drop, a chute, a fall = **one exit**, deliberately, with no
  partner. (We build exactly that at the end of this lesson.)
- An exit has a **home/source** (the room it sits in, where you type its
  name) and a **destination/location** (where it delivers you).

### Exit names and aliases

An exit's name is a `;`-delimited list. The first entry is the display name;
every entry is a word a player can type to use the exit:

```text
Out <O>;out;o;exit;leave
```

Type `out`, `o`, `exit`, or `leave` — all four take this exit. By convention
the display name carries the short alias in angle brackets (`Out <O>`,
`North <N>`) so the obvious-exits list teaches players the shortcuts as they
read it. Keep directional exits consistent across a whole build: if north is
`n` here, it is `n` in every room you make.

---

## Creating rooms: `@dig`

One command creates rooms, in three common forms:

```text
@dig Barn
@dig/tel Barn
@dig Barn = Barn <B>;barn;b, Out <O>;out;o;exit;leave
```

1. **Bare form** — creates the room, floating unconnected. The server replies
   with its dbref, in the form: `Barn created with room number #100` *(wording
   varies slightly by server — **UNVERIFIED** exact reply text on 2.12; the
   dbref it reports is what matters).*
2. **`/tel` form** — creates the room and teleports you into it, so you can
   work from inside. This is the form build scripts and `@decompile` output
   use.
3. **Full form** — creates the room *and* both exits in one line: an exit
   from your current room into the new one, and a return exit back. The part
   before the first comma names the way in; the part after it names the way
   back out.

The full form is the one to master. It removes the most common beginner
error — a room you can enter but cannot leave — by construction.

## Creating exits on their own: `@open` and `@link`

When the destination room already exists, open exits directly:

```text
@open <exit name;aliases> = <destination dbref>
@open <exit name;aliases> = <destination dbref>, <return exit name;aliases>
```

The second form mirrors full-form `@dig`: it also opens the return exit in
the destination, pointing back at you. Two rules that never change:

- **Address the destination by dbref.** You cannot "see" another room from
  where you stand, so its name will not resolve; its number always will.
- **You need the right to link.** The destination must be `LINK_OK`, or owned
  by you, or your game must grant the right some other way. A failed link is
  a permissions fact, not a syntax error — read the error before retyping.

If an exit points at the wrong room, **do not nuke it.** Re-aim it:

```text
@link <exit> = <new destination dbref>
```

And if an exit physically sits in the wrong room, pick it up (`get <exit>`),
walk to the right room, and `drop <exit>` — or `@teleport` it by dbref. An
exit's location and its destination are independent facts; fixing one never
requires destroying the other.

---

## Worked project: the Barn

Assume you are standing in a room — call it `#99` (example) — with permission
to build, budget in hand, and your sketch done: a ground-floor Barn, a Hayloft
above it reached by a ladder, and a way to fall back down.

### Step 1 — Dig the Barn and its doorway

```text
@dig Barn = Barn <B>;barn;b, Out of the Barn <O>;out;o;exit;leave
```

Suppose the server assigns the Barn `#100`, the way-in exit `#101`, and the
way-out exit `#102` (all example dbrefs — record your real ones). Freshly
created objects usually take consecutive numbers, but *usually* is not a
promise; this is why you write them down.

### Step 2 — Dress the way in: the four standard exit messages

Every exit you build should carry four messages. They are the difference
between teleporting silently and *travelling*:

| Attribute | Set with | Who sees it | When |
|---|---|---|---|
| Description | `@desc <exit>=…` | Anyone who `look`s at the exit | On look |
| Success | `@succ <exit>=…` | The traveller | On successful passage |
| Others-success | `@osucc <exit>=…` | Everyone else in the **source** room | On successful passage |
| Others-drop | `@odrop <exit>=…` | Everyone else in the **destination** room | On arrival |

Two facts about the `@o…` messages save endless confusion:

- The server **prepends the traveller's name automatically**. You write only
  what follows the name: `@osucc barn=enters the barn.` renders for onlookers
  as `Bubba enters the barn.`
- `@osucc` is seen where the traveller **leaves**; `@odrop` where they
  **arrive**. ("Drop" because, mechanically, the server drops the traveller
  into the new room — the same verb as dropping an object.)

Watch one trip through all four lenses. Bubba types `barn` in `#99`, where
you stand; Jethro waits inside the Barn:

- **Bubba sees** the `@succ`: `You push through the door and enter the barn.`
- **You see** the `@osucc`: `Bubba enters the barn.`
- **Jethro sees** the `@odrop`: `Bubba comes through the door into the barn.`

Now set them for our doorway:

```text
@desc  Barn = A sturdy wooden door, sliding sideways on an iron rail, giving onto a big red barn.
@succ  Barn = You slide the door aside and step into the barn.
@osucc Barn = slides the barn door aside and enters.
@odrop Barn = comes in through the sliding door.
```

Craft notes that separate good exits from spam:

- **Say where they came from / went to.** A room with four doors whose
  `@odrop` reads only "enters the room" tells its occupants nothing.
- **Keep `@osucc`/`@odrop` short.** Several people arriving at once multiplies
  them on everyone's screen. Save the prose for `@succ`, which only one
  person reads per trip, and for descriptions.
- **Set the `TRANSPARENT` flag** (`@set <exit>=TRANSPARENT`) where it makes
  physical sense — a ladder, an open arch, a doorway you could see through —
  and a player who looks at the exit will also see the room beyond. Note that
  a transparent exit with no `@desc` of its own still shows the stock
  "nothing special" line before the room beyond; write the `@desc` anyway.

### Step 3 — Go in and dress the way out

Type `barn`. You will see a bare room: a name, a dbref, one obvious exit, and
no description. Fix the exit first — it is the one you will forget if you
leave it — then the room.

```text
@desc  Out = The inside face of the sliding door, scarred where hooves and boots have kicked it.
@succ  Out = You haul the door aside on its rail and step out.
@osucc Out = slides the barn door aside and leaves.
@odrop Out = comes out of the barn.
```

### Step 4 — Describe the room

Same command as for anything else:

```text
@desc here = <your description>
```

Formatting inside a description uses substitutions, principally `%R` for a
line break and `%T` for a tab (case does not matter). A durable convention:
begin room descriptions with `%R%T` (a blank line, then an indent) and end
with `%R`, so the text sits in a clean frame, separated from the poses and
channel traffic flowing around it.

Writing the description itself:

- **Two or three solid paragraphs** describe most rooms well. Walls of text
  get skimmed; one-liners get forgotten.
- Describe what a person in the room can **see, hear, and smell**, in that
  order of usefulness — and stop before you describe what they should *feel*
  or *do*. That part is the players' job.
- Put detail that only matters on close inspection into a separate layer —
  a `+view`, a lookable thing, a second description attribute — rather than
  inflating the main text. (On a Daemon Studios game, this is also where the
  dynamic variants attach: a base description written exactly as taught here,
  plus dawn/day/dusk/night and seasonal variants selected by the time system
  — Daemon Studios house standard, Lesson 6 shows the clock that drives it.)
- **Accessibility is part of building in 2026.** Do not carry meaning in
  colour alone; do not assume a fixed-width, 80-column, full-vision reader.
  Modern clients range from Mudlet on a desktop to a phone screen to a
  screen reader speaking your room aloud. Plain, well-paragraphed text with
  `%R` breaks survives all of them. A room whose exits can only be identified
  by ANSI colour fails some of your players outright.

Write your Barn now. Smell of hay and old timber, light through the boards,
the loft overhead — in your words, at your length.

### Step 5 — The Hayloft

Same moves, second verse. From inside the Barn:

```text
@dig Hayloft = Up to Hayloft <Up>;up;u;hayloft, Down to Barn <Down>;down;d;barn
@set Up = TRANSPARENT
@desc  Up = A sturdy wooden ladder rises into the dim loft. Looking up, you can make out…
@succ  Up = You climb the ladder, rails steady under your weight.
@osucc Up = climbs the ladder into the hayloft.
@odrop Up = comes up the ladder from the barn floor.
up
@set Down = TRANSPARENT
@desc  Down = Below the loft's edge, the ladder drops to the barn floor, and beyond it…
@succ  Down = You climb down, hand over hand, to the barn floor.
@osucc Down = goes down the ladder to the barn floor.
@odrop Down = comes down the ladder from the hayloft.
@desc here = <your hayloft description>
```

Notice the `@desc` on each ladder exit *ends mid-thought* ("you can make
out…"). With `TRANSPARENT` set, the description of the room beyond follows
immediately on the player's screen, completing the sentence. It is a small
piece of stagecraft, and it only works because the exit description and the
destination description were written as a pair. Write yours as a pair too.

### Step 6 — A hidden, one-way exit: falling

Players in a hayloft will, sooner or later, want to fall out of it. You do
not want `Fall <F>` cluttering the obvious-exits list — so build a **dark**
exit: present, usable, unlisted.

From the Hayloft (the Barn is `#100`, example dbref):

```text
@open Fall = #100
@set Fall = DARK
@desc  Fall = It would be a shame to 'fall' out, wouldn't it?
@succ  Fall = Whoa — your foot slips, and you tumble out of the loft to the barn floor!
@osucc Fall = tumbles out of the hayloft!
@odrop Fall = falls out of the hayloft!
```

No return exit: that asymmetry is the whole point, and it is why the
"exits are one-way" rule matters — a fall is one exit, not a broken door.
Finish the trick by planting the hint where players will find it: work the
word *'fall'* — quoted, exactly as in the exit's `@desc` — into the Hayloft's
room description. Players are remarkably good at typing a word the room has
just put in front of them in quotation marks.

---

## Fixing mistakes without starting over: `@edit`

Beginners nuke and rebuild. Builders edit. Almost any error — a typo in a
description, a wrong word in a message — is in *one attribute*, and `@edit`
rewrites text inside an attribute in place:

```text
@edit <object>/<attribute> = <old text>, <new text>
```

Two rules govern it:

1. **It replaces every occurrence** of the old text in that attribute. Make
   the old text specific enough to match only the instance you mean — a
   whole phrase, not a common word.
2. **Commas split the arguments.** If the text you are searching for or
   inserting contains a comma, wrap that side in braces `{ … }` so the
   parser does not take your comma for the separator.

Example. You set:

```text
@desc Ball = A big red ball, with a broad white strip around it.
```

One word is wrong. Fix the word, not the object:

```text
@edit Ball/DESC = strip, stripe
```

To insert a phrase *after* text that ends in a comma, brace both sides:

```text
@edit Ball/DESC = {ball,}, {ball, about eight inches across,}
```

The description now reads correctly, the object's dbref, flags, location,
and every other attribute untouched. Practise `@edit` until it is your first
instinct; rebuilding is for when the *design* was wrong, not the spelling.

The same discipline applies to the other classic mistakes: wrong destination
— `@link` it; wrong room — pick the exit up and drop it where it belongs;
wrong alias — `@name` the exit with the corrected alias list. Destruction
(`@destroy` / `@nuke` — command name varies by server, **UNVERIFIED** which
alias your 2.12 build prefers; check `help @destroy`) is the last resort,
not the eraser.

## Spatial sense — the builder's conscience

- **Keep a consistent map.** If players walk north, then west, they must not
  arrive where they started — unless the place is *meant* to be a maze, and
  then the confusion is a designed feature with a staff reason behind it.
- **Respect verticality.** Upstairs rooms sit over downstairs rooms. A loft
  reached by climbing is above; a cellar reached by descending is below.
  Players build a mental model of your geography and trust it in play.
- **Describe the size you mean.** The server does not know a closet from a
  ballroom — every room is the same infinite box to the code. The *words*
  carry the scale. Do not describe a ballroom's worth of furniture into a
  broom cupboard.
- **Every exit walked both ways.** Before you call a build done, travel
  every connection in both directions and read every message from the
  traveller's side and both onlooker sides. *(Daemon Studios house standard:
  this walk, with a description audit of every room, is part of the formal
  verification gate for a build — flagged as a house standard.)*

## Exercises

1. Add a third room to the project — a tack room, a stable yard — connected
   both ways, fully messaged, and described. Update your sketch first.
2. Find one exit message in your project that does not say where the
   traveller came from or went to. Fix it with `@edit`, not by retyping the
   attribute.
3. `@decompile` the whole build, save it, and commit it to git. If your game
   vanished tonight, could you rebuild the Barn from your file alone? If
   not, your file is not finished.

## Where this goes next

You can build places now. The rest of Moe's manual teaches you to build
*behaviour*: Lessons 1–3 grow a `+who`-style command from a one-liner into a
formatted, multi-column display; Lessons 4–5 build a vendor that sells from
stock; Lesson 6 makes the sun move — an IC time system your dynamic room
descriptions can read.

---

*Daemon Studios house standards referenced in this lesson (house standards,
not universal rules): every room described before work is called done;
dynamic time-of-day/seasonal descriptions for IC rooms; both-ways exit
walks in the verification gate. Full text: `~/MUX-STANDARDS.md`.*
*Flagged UNVERIFIED in this lesson: the exact wording of the `@dig` creation
reply, and the preferred destroy-command alias, on TinyMUX 2.12 — check
`help @dig` / `help @destroy` on your own server.*
