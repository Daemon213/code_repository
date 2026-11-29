# Javin's Mini MUSH Tutorial — 2026 Update

> **Credit block**
> - Original: *Javin's Mini MUSH Tutorial* (the "Mini MUSH tutorial"), written for DynamixMUSH
> - Original author: Javin
> - Source: Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/Javin_s Mini MUSH Tutorial.txt`
> - 2026 update by Vael for Billy Mott (Daemon213)
> - Date: 2026-11-28
> - This is a new manual in fresh wording on the same topic and scope. It is not a reprint of the original. Short command syntax and help-style examples are shown for teaching; the prose is new.
> - Platform: TinyMUX 2.12 first. Where PennMUSH or TinyMUSH differ, the difference is flagged. Anything not verified against a running TinyMUX 2.12 server is flagged **UNVERIFIED**.

---

## Before you type anything

Javin wrote this tutorial because new players kept asking him the same question — *how do I learn to build and code on a MUSH?* — and because he had answered it by hand for a friend, then for a dozen more people, before finally putting it in the help files where it belonged. This update exists for the same reason. It is not the whole subject. It is the first afternoon: enough building and coding, done with your own hands, that the help files stop looking like a wall and start looking like a toolbox.

Two honest notes before the fun starts:

- **The original pointed readers at websites** — a hosted copy of Amberyl's manual, and the MUSH101 lecture site. Those URLs are part of the artifact now; they are not verified as live in 2026 (**UNVERIFIED**) and are not repeated here as directions. Your modern equivalents are in this same set of manuals: the 2026 updates of Amberyl's *MUSH Manual* for the full course, and Moe's *MUSH Code Manual* for worked examples — plus, always, your own game's `help`.
- **The original was written for one game** (DynamixMUSH, a PennMUSH) and marked its game-specific items with a `(*)`. This update is written for **TinyMUX 2.12** and marks differences the same spirit-way: where PennMUSH spells or behaves differently, you will see a **PennMUSH note**. Where a spelling could not be verified against a running TinyMUX 2.12, you will see **UNVERIFIED** — check `help` on your game before you trust it with anything you care about.

### How to read the examples

- Text in angle brackets, like `<object>`, is a placeholder. Replace it with your own words and leave the brackets out. `@desc here=<whatever>` means: type `@desc here=` and then your description.
- Lines beginning with `>` in a transcript are what you type. Lines after them are what the game answers.
- All dbrefs in this tutorial (like `#1345`) are **invented examples**. Yours will differ. That is expected and fine.
- Work in a room you own, on objects you own, while you learn. A private room or your character's home is the traditional laboratory: what you break there breaks nothing for anyone else.

### Setting up your client first (the 2026 step the original didn't need)

You *can* do everything below over raw telnet. You will have a better afternoon in a real client — Mudlet, BeipMU, MUSHclient, TinTin++, or your game's web client — for three practical reasons:

1. **A separate input box.** The game keeps talking while you compose. Without one, a busy room eats half-typed commands; with one, you can write a long attribute calmly while the world goes by.
2. **Logging and scrollback.** When an experiment goes sideways, scrolling back to what you actually typed is the difference between learning and guessing.
3. **A trigger or two, later.** Not today. But the day you want the client to highlight your name or catch a page, you will be glad the capability is there.

Set your client to **UTF-8** if it offers the choice, so accents and symbols in descriptions arrive intact, and find its colour settings now — this tutorial talks about ANSI colour near the end, and you want to know where the dimmer switch is before the room turns magenta.

---

## 1. Objects and attributes: the whole world is four kinds of thing

Everything in the game is an **object**, and there are four kinds:

| Kind | What it is |
|---|---|
| **Player** | A character — you, for instance. |
| **Room** | A place. Rooms contain players, things, and exits. |
| **Exit** | A connection from one room to another. You walk through exits. |
| **Thing** | Everything else: furniture, vehicles, radios, swords, cats of the non-player variety. |

Every object has **attributes**: named pieces of data stuck to it. Some attributes are standard — the server knows what they mean. The most famous is the description:

```text
@desc here=Nice cozy room.
```

That sets the `DESC` attribute of the room you are standing in (`here` is a built-in way to say "this room") to the text after the `=`. Anyone who enters, or types `look`, will read it. To describe a thing you are carrying:

```text
@desc ice cream cone=Tasty chocolate scoop, already melting.
```

The general shape for standard attributes is:

```text
@<attribute name> <object>=<text>
```

To explore what exists:

```text
@list/attribs        List the standard attributes your server knows. (Spelling UNVERIFIED on TinyMUX 2.12 — if it fails, try help @list.)
help @desc           Help for one attribute-setting command. Help is organised by command: help @<name>.
help attributes      The concept page, on most servers.
```

**PennMUSH note:** PennMUSH and TinyMUX agree on the core of this — `@desc`, `here`, `me`, the four object types. They differ in corners (attribute flags, some list commands, the power system). When in doubt, your game's help outranks any manual, including this one.

## 2. Creating a thing, and giving it something to do

Standard attributes are the server's vocabulary. The rest of the language is yours: you may set **non-standard attributes** — your own names, your own contents — on your own objects. That is where coding lives.

We will build the original's example, because it is a good one: a television.

### 2.1 Create it

```text
> @create TV
TV created as object #<some number>     (wording varies by server)
```

`@create` makes a Thing and puts it in your inventory. Note the dbref the game reports — the `#number` is the object's permanent identity, the one name for it that never collides with anything else.

### 2.2 Let it hear commands: `NO_COMMAND`

New objects are created with the **`NO_COMMAND`** flag set. That flag tells the server: *do not scan this object's attributes for commands.* It is an efficiency and safety default — the server skips what cannot answer. Our TV is going to answer, so we remove the flag. The `!` means NOT:

```text
@set TV=!NO_COMMAND
```

Flags in general are switches on an object that change how the server treats it. They matter enormously (the security manuals in this set are, in large part, about flags), but today you need only this one and one idea: **an object with `NO_COMMAND` set cannot run `$`-commands, whatever its attributes say.**

### 2.3 Give it a command: the `$`-command

A **user-defined command** (a `$`-command) is an attribute whose value begins with a pattern to listen for, a colon, and the commands to run when the pattern is heard. Set one on the TV:

```text
&TURNON TV=$turn tv on:@emit %N turns on the TV. Happy Days is on.
```

Read it left to right, because every piece earns its place:

- `&TURNON TV=` — "Set the attribute named `TURNON` on the object `TV` to what follows." The `&` form is how you set non-standard attributes; the name is yours to choose (uppercase is convention, not law).
- `$turn tv on:` — "Listen for someone in this room to type `turn tv on`. When that happens, run what follows the colon." The `$` marks the attribute as a command; the text before the colon is the pattern.
- `@emit` — a command that sends text to the whole room, unattributed (unlike `say`, it does not prefix "TV says"). `help @emit` will tell you more, including its cousins `@oemit` and `@pemit`.
- `%N` — a **substitution**: at run time it is replaced by the name of whoever triggered the command (the *enactor*). `help substitutions` lists the family: `%N` enactor's name, `%#` enactor's dbref, `%L` the enactor's location, and many more. Substitutions are how commands talk about the world instead of reciting fixed text.

Now, standing in the room with the TV, type:

```text
> turn tv on
```

Everyone in the room sees:

```text
Javin turns on the TV. Happy Days is on.
```

— with your name, of course, unless you are also Javin. You have built a thing that does something. Everything else in MUSH coding is this, with better manners and bigger consequences.

Two habits to start today, while the stakes are a television:

- **Test as someone else would use it.** What happens if a guest types the command? If *you* are not in the room? A command that only works when its author is watching is a story, not a system.
- **Comment your code.** An attribute beginning `@@` is the traditional in-attribute comment on this codebase family (**UNVERIFIED** spelling detail — confirm with `help @comment` or your game's conventions). Future you, at midnight, is a stranger. Leave that stranger a note.

## 3. Rooms and exits: digging your first doorway

Rooms are made with `@dig`, which creates the room and, if you ask it to, the exits in and out in one motion:

```text
@dig <room name>=<exit into the room>,<exit back out>
```

Suppose you are standing in your Living Room and want a Dining Room beside it:

```text
> @dig Dining Room=Dining Room;din;dr;d,Living Room;liv;lr;l
Dining Room created as room #<number>.
…exit creation messages…
```

Unpack the punctuation, because `@dig`'s argument is dense:

- `Dining Room` before the `=` is the new room's name.
- After the `=` come the exits, in pairs of direction: first the exit **from here into** the new room, then the exit **back from** the new room to here.
- Within each exit, the name and its **aliases** are separated by semicolons: `Dining Room;din;dr;d` is one exit answerable to four names. Aliases are kindness. Players type the shortest thing that works; give them `d`, `din`, and the full name, and nobody fights the parser at midnight.

For the rest of the `@dig` family — digging an unlinked room to furnish later, teleporting to it with `@tel`, linking exits afterwards with `@open` and `@link` — read `help @dig` and `help @open`. The pattern to remember: `@dig` for room-plus-exits in one step, `@open` for a new exit from where you stand, `@link` to point an exit at its destination.

**Quota, briefly:** rooms and objects cost **quota**, your allowance of owned objects. The Dining Room and its two exits just spent some. Games set quotas by policy; if `@dig` refuses you, that is the game keeping its database sane, not a personal judgement. Check with `help quota` (**UNVERIFIED** exact command spelling — some games expose `@quota`, others a global like `+quota`).

## 4. Exit messages: the difference between a door and a hole in the wall

A new exit works the moment it exists — and feels broken, because it is silent. Three standard attributes give an exit its manners, and the original insisted on them for good reason:

| Attribute | Who sees it | Example shape |
|---|---|---|
| `@succ` (success) | The person going through | "You push into the dining room." |
| `@osucc` | Others in the room being **left** | "heads into the dining room." |
| `@odrop` | Others in the room being **entered** | "steps in from the living room." |

Note the grammar: `@osucc` and `@odrop` are printed *after the enactor's name*, so write them as sentence fragments — "goes…", "steps in…" — not as full sentences.

Set them on the exit you just dug (you must target the exit; standing in the room it leaves from is the usual way to name it):

```text
@succ din=You go into the dining room.
@osucc din=goes into the dining room.
@odrop din=steps in from the living room.
```

Then walk through and set the same three on the return exit, standing in the Dining Room. And set the exit's own `@desc` while you are there, so that `look din` tells a hesitant traveller where the doorway leads.

Without these, other players see the flat system line "Javin has arrived," with no idea where from — the original compared it to a party dissolving, everyone teleporting silently around a house. With them, movement becomes narration. This is the smallest unit of good building, and *Xanadu's Building Checklist (2026 Update)*, in this set, is this instinct expanded into a whole philosophy: topology that makes sense, return trips that work, no room left undescribed.

Some games provide a staff- or player-made global that sets sensible default exit messages for you (the original had one on Dynamix, marked `(*)` as game-specific). Ask, or check your game's globals list — but know how to set the three attributes by hand regardless, because the global cannot know that *this* doorway is a bead curtain and *that* one is a vault door.

## 5. Examining: reading the world like its author

`examine` (almost universally abbreviated `ex`) is how you read an object the way the server sees it:

```text
ex TV            The television.
ex here          The room you are in.
ex me            Yourself — every new coder should do this once, slowly.
ex liv           The Living Room exit (from the room it leaves).
```

An examine shows the object's owner and creator, its flags, its locks, and its attributes with their values. For objects **you own**, you see everything. For objects you do not own, you see only what their flags and locks permit — which is as it should be, and is a security boundary, not an inconvenience (see the security manuals in this set for what happens when it is breached). Train the reflex: when something in the game behaves unexpectedly, `ex` it if you can. Half of all MUSH mysteries are an attribute you can simply read.

## 6. Colour: ANSI, functions, and restraint

The original's colour section was PennMUSH-on-Dynamix, with that game's house palette (green for hints, magenta for virtual objects, blue for separators) and a fistful of that game's private global functions. The palette and the private functions do not travel. The mechanism does, and so does the lesson underneath it.

Colour is produced by the **`ansi()` function**. A function call lives inside square brackets and is evaluated wherever it appears — in a `say`, in a description, in a command:

```text
> "This is [ansi(g,green)] and this is not.
You say, "This is green and this is not."
```

Read the call as: `[` begins an evaluation; `ansi` is the function; the first argument, `g`, is the colour code (green); the second argument is the text to colour; `)` closes the argument list; `]` closes the evaluation. `help ansi` and `help function list` open the whole catalogue — functions are the verbs of softcode, and there are hundreds. Two useful neighbours for today: `%r` in text forces a line break (you will meet it in every formatted description), and `help substitutions` remains the single most-referenced page in the hobby.

**Platform flag:** TinyMUX 2.12 supports ANSI and 256-colour output, and the `ansi()` spelling above is common across the family — but colour-code letters and extended-colour syntax differ in detail between TinyMUX and PennMUSH, and client rendering differs more. **UNVERIFIED** for your exact game until `help ansi` confirms it. Test colour in your own room, on your own client, before you paint a public space.

**Restraint, the part that does travel:** colour is punctuation, not wallpaper. The games that use it best pick a small, consistent scheme — one colour for system information, one for emphasis, default text for prose — and hold it for years, so players learn to read it at a glance. The games that use it worst hand every builder a rainbow and no conventions, and their descriptions read like a carnival at 2 a.m. Also remember the readers you cannot see: some players turn colour off entirely, and some read by screen reader, for whom colour codes are noise or nothing. **Anything that only makes sense in colour does not make sense.** Write the sentence so it survives in plain text; let colour underline it, never carry it.

## 7. Where to go next

The original ended with a list of help topics and a piece of advice. The list below is updated to TinyMUX-flavoured starting points; your game's exact topic names may vary slightly, and discovering that is itself part of the lesson.

```text
news                  What is new and what the staff want you to know.
news globals          (Game-specific.) The global commands this game added.
help commands         The command index.
help functions        The function index — your second home.
help substitutions    %N, %#, %r, and the rest of the family.
help $-commands       User-defined commands, in depth (topic spelling UNVERIFIED — try help user-defined if it fails).
help flags            What flags are; then help <flag name> for each.
help @dig             Rooms, properly.
help @open            Exits, properly.
help listen           Objects that hear: listen patterns and @ahear/@amhear/@aahear.
help @-attributes     The action attributes (@adesc, @ause, and kin).
help monitor          Listening at a distance, and its rules.
```

And the advice, which thirty years have only confirmed: **the way to learn this is to read the help files and experiment.** Javin taught himself that way; the original says so plainly, and everyone since has either done the same or been taught by someone who did. Experiment on your own objects, in your own rooms. Break things where breaking them is free. Keep the TV.

When the mini tutorial stops being enough, the road continues in this set: Amberyl's *MUSH Manual (2026 Update)* for the systematic course, Moe's *MUSH Code Manual (2026 Update)* for complete worked systems — a vendor, a who-list, an IC time system — built piece by piece, and the two security manuals, which you should read *before* your code acquires players who depend on it rather than after.

Good luck. Have fun. Dig something small and finish it — a two-room place with proper exits and one working television teaches more than a forty-room palace abandoned at room nine. (On that subject, Xanadu has opinions, elsewhere in this set.)

---

*Original tutorial: Javin, for DynamixMUSH — the TV example, the dining room dig, the exit-message table, and the closing advice are his, followed here deliberately. 2026 update: Vael, for Billy Mott (Daemon213), 2026-11-28. Game-specific Dynamix material in the original (its `+exit` global, its colour palette, its `ransi`/`bar` functions) is described as historical example rather than carried over as instruction, since those globals existed only on that game.*
