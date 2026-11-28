# Moe's MUSH Code Manual — Lesson 1: Rules of Code and Beginning Commands (2026 Update)

> **Original:** *Moe's MUSH Code Manual, Lesson 1 — "Rules of Code — Beginning Commands" / "So, You Want to Learn to Code?"*, by Moe.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, at
> `!MUX Files/Manuals/!Moe_s MUSH Code Manual/Rules of Code - Beginning Commands.txt`
> **2026 update by Vael for Billy Mott (Daemon213)** — 2026-11-28.
> This is a new manual written in fresh wording on the same topic and scope as the
> original. It is not a copy of the original text. Credit for the original lesson,
> its structure, and its worked example stays with Moe.
>
> **Target platform:** TinyMUX 2.12 first. Where PennMUSH or TinyMUSH differ in a
> way that matters, the difference is flagged in place. Anything the updater could
> not verify against TinyMUX 2.12 is marked **UNVERIFIED** rather than guessed.

---

## Who this lesson is for

You can log in, pose, page, and build a room — and the code other people write
looks like a cat walked across a keyboard full of brackets. This lesson is the
bridge. By the end of it you will have written, typed in by hand, a working
softcoded command of your own: a small `+mywho` that lists who is connected.
Lessons 2 and 3 grow that same command; Lessons 4 and 5 build a shop vendor;
Lesson 6 builds an IC time system. Everything in the later lessons leans on the
rules in this one, so do not skim them.

A note on how to learn this: **type the examples in.** Do not paste them from
this file into your client. Mushcode is punctuation-dense, and the fastest way
to stop fearing it is to feel where the parentheses go under your own fingers.
When you write original code later there will be nothing to paste from.

### Setting up to follow along (2026)

- Use a real MU* client, not a raw telnet window: **Mudlet**, **BeipMU**,
  **TinTin++**, **MUSHclient**, or a maintained web/mobile client. Turn on a
  monospace font (any modern coding font will do), input echo, and a separate
  input pane if your client offers one, so your code does not scroll away
  mid-thought.
- Keep a scratch object. Everything in this lesson lives on one object you own,
  so a mistake costs you one attribute, not the game.
- Keep your work under version control once you move past exercises: export the
  object (`@decompile` it), save the text, and commit it to **git**. Code that
  only exists inside a live database is code you can lose in one bad edit.
  *(Daemon Studios house standard: code is exported as readable per-object files
  and kept in Billy's repositories — see the closing section.)*

---

## The rules

Moe called these rules, not tips, and the 2026 update keeps that framing.
Breaking them rarely produces an error message. It produces *wrong output,
silently*, which is worse.

### Rule 1 — Everything is a list

Mushcode is, at its heart, a list-processing language. Names in a room, dbrefs
of connected players, words in a sentence, fields in a data record — all lists.
Every list has a **delimiter**, the character that separates one element from
the next:

- `Alpha Beta Gamma` — a space-delimited list of three words.
- `Bell|Book|Candle` — a pipe-delimited (`|`) list of three items.
- `cost:fullname:description` — a colon-delimited record.

Nearly every design decision you will ever make in mushcode reduces to: *what
is my list, and what is its delimiter?* Choose delimiters your data cannot
contain. Spaces are natural for names of connected players; `|` is safer for
stored records, because item names and descriptions routinely contain spaces
but almost never contain a pipe. You will see exactly that choice pay off in
the vendor lessons.

### Rule 2 — Commands act, functions transform

There are two kinds of machinery, and confusing them is the beginner's most
common stall:

- **Commands** *do* things. They emit text, set attributes, move objects,
  pay money. `@pemit`, `@set`, `@switch`, `@dolist`, `look`, and `say` are
  commands. A command is where output and side effects come from.
- **Functions** *return* values. They do not print anything by themselves.
  `name()`, `lwho()`, `add()`, `iter()`, and `xget()` take input and hand back
  transformed data — and then sit there, silently, unless a command (or an
  attribute the server evaluates) uses the result.

A function outside a command context is a recipe lying on a counter: correct,
complete, and dinner for nobody. Every worked example in this manual therefore
wraps its functions in a command — usually `@pemit %#=…`, "send the result to
the person who ran this."

One modern refinement, and it matters on a real game:

> **Daemon Studios house standard — single Writer for writes.** On Billy's
> games, global objects validate and read, and one dedicated Writer object
> performs the actual writes to other objects, reached with `@trigger`. Direct
> cross-object `@set` from scattered command code is not done. That is a
> *house* standard for large, multi-coder games, not a rule of the language —
> in these lessons you will set attributes on your own tutorial object
> directly, which is the right scale for learning. Just know that production
> code on a Daemon Studios game routes its writes.

### Rule 3 — Functions evaluate inside-out; commands run left-to-right

In `ucstr(name(#99))`, the server first works out `name(#99)`, then upper-cases
the result. Nesting is read from the innermost parentheses outward. Commands,
by contrast, execute in the order they are written, left to right, and you can
queue several in one attribute separated by `;`.

When code "does nothing," read it inside-out and count parentheses as you go.
Nine times out of ten a missing `)` has quietly swallowed the rest of the line.

### Rule 4 — Square brackets mean "evaluate this"

`[ … ]` tells the parser: *the text before this point was literal; what is
inside these brackets is code — evaluate it and splice in the result.*

```text
say Hello, [name(%#)]!
```

prints your character's name; without the brackets it would print the literal
characters `name(%#)`. Brackets are needed only where evaluated code follows
literal text (or another substitution, such as `%R`). They are **not**
decorative, and unmatched brackets are the single most common cause of code
that produces nothing at all. Every `[` you open, close. Develop the habit of
typing the closing bracket immediately and filling in the middle.

### Rule 5 — Braces group; they do not evaluate

`{ … }` has two jobs and no others:

1. Group several commands so a construct such as `@switch` or `@dolist` treats
   them as one block.
2. Protect literal text that contains commas, so the parser does not mistake
   those commas for argument separators — essential in `@edit`, and in switch
   cases whose output is a sentence.

Braces do not force evaluation. If you need evaluation, that is Rule 4's job.

### A TinyMUX 2.12 trap worth learning on day one

> **Proven on TinyMUX 2.12 (Daemon Studios build notes, not Moe's original):**
> in the `@switch` *command*, the case values are **not evaluated** — only the
> value being switched on is. A bracketed expression written in a case position
> is compared literally and will never match. The `switch()` *function* and
> the `@switch` *command* also differ in matching behaviour: `switch()` stops
> at the first match; `@switch` tests every case unless you use
> `@switch/first`. When a branch "never fires," suspect this first.

---

## Hardcode, softcode, and where commands live

Some commands ship inside the server itself — `look`, `WHO`, `@dig`,
`@describe`. That is **hardcode**; you cannot edit it, only configure it.

`+who`, `+finger`, `+where`, and nearly every game-specific command you have
ever used are **softcode**: ordinary attributes, on ordinary objects, written
in the language you are learning. That is the empowering fact of this whole
manual — the polished commands on your favourite game were typed by someone
sitting where you are sitting now.

A softcoded command lives in an attribute whose value begins with a `$`
pattern:

```text
&CMD_HELLO <object>=$hello:@pemit %#=Hello, world!
```

Take it apart, left to right:

| Piece | Meaning |
|---|---|
| `&CMD_HELLO` | Set an attribute named `CMD_HELLO`. The `CMD_` prefix is a naming convention, not a requirement — adopt one and keep it; future-you (and any coder who inherits your work) finds things by name. Data attributes get a different prefix (`DATA_`, or a system prefix) for the same reason. |
| `<object>` | The object holding the attribute, best referenced by **dbref** (`#1234` in examples here — always an *example* dbref, never a real one from your game unless you substitute your own). Dbrefs are unambiguous; names are not. |
| `=$hello:` | Everything between `$` and `:` is the pattern a player types to trigger the command. Here: the literal word `hello`. |
| `@pemit %#=Hello, world!` | The code that runs. `@pemit` sends text to one object; `%#` is a substitution meaning "the object that ran this command" — the player who typed `hello`. |

So a player who types `hello` is privately sent `Hello, world!`. That is the
whole anatomy: **attribute, pattern, colon, code.** Every command in all seven
lessons is that shape with more interesting code after the colon.

### Letting the server see your commands

An object only offers its `$`-commands if the server is told to check it:

- **TinyMUX 2.12 / TinyMUSH:** `@set <object>=COMMANDS`
- **PennMUSH:** the opposite convention — clear the flag that suppresses them:
  `@set <object>=!NO_COMMAND`

Forget this step and your perfectly correct command will sit there inert while
you debug code that was never broken. Check the flag first. (On a production
game, command objects live in the Master Room so their commands work
everywhere; your tutorial object works where it is carried or present — check
your game's own building/code policy before assuming global reach.)

### Substitutions you will use constantly

| Substitution | Expands to |
|---|---|
| `%#` | Dbref of the enactor — who or what ran the command |
| `%N` | Name of the enactor |
| `%L` | Dbref of the enactor's location |
| `%0`–`%9` | Arguments: text captured by wildcards in the `$` pattern, or parameters passed to a user-defined function |
| `%R` | A line break (carriage return) |
| `%T` | A tab — use sparingly for layout; see Lesson 2 on why tabs do not align columns |
| `%B` | A single space, useful where a literal space would be trimmed |
| `##` | Inside `iter()`: the current list element (Lesson 1, below) |
| `#@` | Inside `iter()`: the current element's position, starting at 1 (used heavily in Lesson 5) |

Run `help substitutions` on your own game for the full table — help on *your*
server beats any manual, this one included, when the two disagree.

---

## Worked example: building `+mywho`, step by step

Our first real command lists who is connected. We will build it in four
passes, testing after each one. **Test after each pass.** Code you grow in
small verified steps fails in small, findable ways.

### Pass 1 — the raw list

`lwho()` is a function that returns a space-delimited list of the dbrefs of
every connected player. Send it straight back:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[lwho()]
```

Type `+mywho`. You should receive a line of dbrefs, yours among them.
If you receive nothing: check the `COMMANDS` flag, check that the attribute
really contains what you think (`examine <object>/CMD_MYWHO`), and count your
brackets.

Dbrefs alone are not friendly output, but the skeleton works: pattern,
command, function, result. Everything after this is refinement.

### Pass 2 — do something to every element: `iter()`

`iter(<list>, <actions>, [<delimiter>], [<output-delimiter>])` walks a list
and performs the same actions on each element. Inside the actions, `##` is
the element currently being processed. To turn dbrefs into names, apply
`name()` to each one:

```text
iter(lwho(), name(##))
```

Read it inside-out (Rule 3): `lwho()` produces the list; `iter()` feeds each
dbref, in turn, into `name(##)`. Update the command:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[iter(lwho(), name(##))]
```

Type `+mywho`. Names, in a row. Better.

### Pass 3 — one name per line

`iter()` joins its results with spaces unless you say otherwise. Its fourth
argument is the output delimiter, and `%R` — a line break — is treated as a
single character for this purpose:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[iter(lwho(), name(##), , %R)]
```

(The third argument is left empty: the input list is space-delimited, which is
the default.) You now have a clean left-aligned column of names.

The other classic technique — beginning each element's output with `%R`,
as in `iter(lwho(), %R[name(##)])` — also works, and the brackets there are a
perfect Rule 4 illustration: `%R` is literal output *preceding* the function,
so `name(##)` must be bracketed to be evaluated at all. Without brackets you
would receive the literal text `name(#99)` once per player. The
output-delimiter version above is the one this manual standardises on.

### Pass 4 — reading another object's attributes, and `switch()`

A list of names tells you who; a good `+who` tells you something *about* who.
Each character carries a `SEX` attribute, set with `@sex`. `xget(<dbref>,
<attribute>)` fetches an attribute's value from any object you may read:

```text
think [iter(lwho(), xget(##, sex), , %R)]
```

Try that with `think` first — `think` is the coder's scratchpad, evaluating
its argument and showing you the result. You will get a column of whatever
players have actually typed into `@sex`: `Female`, `f`, `FEMALE`, jokes,
blanks. Real user data is messy. Handling it gracefully is most of the job.

Suppose we want to shout the names of female characters — display them in
upper case — and leave everyone else as-is. `switch()` tests one value against
a series of cases and returns the action for the **first** case that matches,
falling through to a final default action if none do:

```text
switch(<test>, <case1>, <action1>, <case2>, <action2>, <default action>)
```

Two problems to solve before we can use it here:

1. **Case sensitivity.** `switch()` matching cares about case, and players
   capitalise unpredictably. Normalise the test value with `lcstr()` (lower-
   case string) and write your cases in lower case.
2. **Variation.** `f`, `fem`, and `female` should all count. Wildcards solve
   this: in a case pattern, `*` matches any run of characters and `?` matches
   exactly one. The pattern `f*` matches anything beginning with `f`.

Combine them: test `lcstr(xget(##, sex))` against `f*`; on a match, return
`ucstr(name(##))` (`ucstr()` is `lcstr()`'s upper-case sibling); by default,
return the name unchanged. Add a second case, `m*`, that indents male
characters' names with a tab, and the finished command is:

```text
&CMD_MYWHO <object>=$+mywho:@pemit %#=[iter(lwho(), switch(lcstr(xget(##, sex)), f*, ucstr(name(##)), m*, %T[name(##)], name(##)), , %R)]
```

Type `+mywho` and read the result critically. Female-set names in capitals,
male-set names indented, everyone else plain. You have used, in one line:
a command pattern, a command (`@pemit`), five functions, two substitutions,
a wildcard, and all five rules.

A 2026 caution the original did not need: that `f*` pattern will also match
anything else a player sets beginning with "f", including jokes and worse.
That is not a reason to abandon the technique — it is the permanent condition
of coding against free-text user input. Validate what you can, display what
you cannot validate *as data rather than as truth*, and never let a display
command make access or safety decisions from an unvalidated free-text field.

### What about privacy?

A modern `+who` is also a presence tool, and presence is personal data.
Production games in 2026 commonly let players hide from non-staff `+who`
listings, suppress idle/location detail, or appear only to friends — and
staff-only variants show the full picture. If you extend `+mywho` on a real
game, build the consent behaviour in from the start rather than bolting it
on after a complaint. *(Daemon Studios house standard: IC and OOC information
are kept separate in code — what a command reveals is gated by what the viewer
is entitled to learn, never by what happens to be stored.)*

---

## If it does not work — a first debugging checklist

1. **Flag check.** Is the object set `COMMANDS` (TinyMUX/TinyMUSH) or
   `!NO_COMMAND` (PennMUSH)?
2. **Look at what is actually stored.** `examine <object>/CMD_MYWHO`. Clients
   wrap lines; servers store attributes whole. Trust the examine, not your
   scrollback.
3. **Count brackets and parentheses**, inside-out, on paper if necessary.
4. **Shrink it.** Replace the whole body with `@pemit %#=test`. Works? Put
   back half the code. Binary-search your own bug.
5. **Use `think`.** Evaluate the function chain by itself before blaming the
   command wrapped around it.

Lesson 7 of the original series promised a full debugging lesson; in this
2026 set, debugging checklists like the one above are folded into each lesson
where the bugs actually happen.

## Exercises

1. Add a header line above the names and a count below them. (Counting a list
   is `words(<list>)` — Lesson 3 puts it to work properly.)
2. Change the display so hidden or dark players, if your game has that
   concept, are handled the way your game's policy says — and write down
   where you found the policy.
3. `@decompile` your object, save the output to a file, and commit it to git
   with the message `Lesson 1: +mywho`. Your future lessons build on this
   exact object.

## Where this goes next

Lesson 2 keeps this command and teaches you to *organise* code: user-defined
functions, parameters, fixed-width columns that survive any client, colour
used responsibly — including for screen-reader and colour-blind players —
and shared headers and footers.

---

*Daemon Studios house standards referenced in this lesson (flagged as house
standards, not language rules): single Writer for production writes; IC/OOC
information separation; softcode kept in version-controlled exports. Full text:
`~/MUX-STANDARDS.md` (Billy Mott, locked 2026-11-28).*
*Syntax flagged UNVERIFIED in this lesson: none — every construct used here is
core TinyMUX 2.12 / TinyMUSH / PennMUSH common ground. When your server's help
disagrees with this page, believe your server.*
