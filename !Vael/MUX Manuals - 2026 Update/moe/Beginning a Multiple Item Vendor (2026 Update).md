# Moe's MUSH Code Manual — Lesson 4: Beginning a Multiple Item Vendor (2026 Update)

> **Original:** *Moe's MUSH Code Manual, Lesson 4 — "Beginning a Multiple
> Item Vendor" / "How Much Is That Doggy in the Window?"*, by Moe.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, at
> `!MUX Files/Manuals/!Moe_s MUSH Code Manual/Beginning a Multiple Item Vendor.txt`
> **2026 update by Vael for Billy Mott (Daemon213)** — 2026-11-28.
> A new manual in fresh wording on the same topic and scope as the original;
> not a copy of the original text. Credit for the original lesson, its
> structure, and its worked example stays with Moe.
>
> **Target platform:** TinyMUX 2.12 first. PennMUSH / TinyMUSH differences are
> flagged in place. Anything not verified against TinyMUX 2.12 is marked
> **UNVERIFIED** rather than guessed.

---

## From commands to a system

Lessons 1–3 built one command, however elaborate. This lesson — and Lesson
5, which finishes the project — builds something categorically different: a
**system**. Several commands (`list`, `item-add`, `item-edit`, `study`,
`buy`), used by different people with different rights, all reading and
writing **one shared body of data**. That is what most real mushcode is,
and the design questions change accordingly. The code in a system is the
easy half. The hard half, in order:

1. **What must it do?** (Capabilities, listed before any code exists.)
2. **How is the data stored?** (The decision every command will live with.)
3. **Who may do what?** (Privilege, tested in exactly one place.)

Our project: a **vendor** — a shopkeeper object that displays a stock of
several different items, lets a customer inspect and buy any of them, and
lets its owner add and edit stock. It serves one customer at a time (a
stated limit, chosen for teaching clarity — Lesson 5 discusses what
removing it would take).

### First, know what the server already gives you

A single-item vendor is nearly free on a MU*, because the hardcode provides
a payment mechanism: an object can carry a **cost** (`@cost`), a message
shown on payment (`@pay`), and an action attribute run when payment
succeeds (`@apay`). In outline, the stock trick is:

```text
@create Horse Seller
@create Horse
@set Horse = CHOWN_OK
give Horse Seller = Horse
@cost Horse Seller = 50
@pay  Horse Seller = You hand over your money.
@apay Horse Seller = @clone Horse; @emit …
```

Pay the seller its cost, and `@apay` clones the stocked Horse into the
room for the buyer to take and `@chown`. The exact behaviour and help text
of `@cost`/`@pay`/`@apay` on TinyMUX 2.12 should be confirmed with
`help @cost` on your own server before building on them — treat the
fine details as **UNVERIFIED** until you have. What matters for this lesson
is the shape: **hardcode handles one item at a fixed price.** Everything a
*multiple*-item vendor needs — a catalogue, per-item prices, choosing —
must be softcoded around that fixed-price core. Our design does it by
setting the vendor's cost dynamically, at the moment a customer commits to
an item (Lesson 5).

> **Daemon Studios house standard (flagged as such), and the modern way to
> build this on a real game:** items exist **once, as parents**. A shop does
> not clone ad-hoc objects out of its own inventory; it grants the buyer a
> **child of the item's parent object**, the parent carrying the item's
> working code and the child carrying only instance data (owner, condition,
> customisation). The same grant engine serves CharGen, shops, and clinics,
> and grants are ledgered so re-entry or a restart can never duplicate an
> item. This lesson keeps Moe's clone-from-stock mechanism because it
> teaches the data design in its clearest form — but if you build a vendor
> for a Daemon Studios game, the parent-and-grant model is the required
> destination, and the catalogue design below carries over unchanged.

---

## Step 1 — Capabilities, on paper

Before an attribute is set, the vendor's job list:

- **Greet / present** — show what is for sale, with prices. (`list`)
- **Inspect** — show one item's full description and price. (`study`, Lesson 5)
- **Sell** — take an order, set the price, hand over the item on payment.
  (`buy` plus the `@pay`/`@apay` pair, Lesson 5)
- **Stock** — the owner adds a new kind of item. (`item-add`)
- **Maintain** — the owner changes a price, a name, a description.
  (`item-edit`, finished in Lesson 5)
- **Refuse gracefully** — every command fails with a sentence a human can
  act on, never with silence or a raw error.

Writing this list first is not ceremony. Every later decision — especially
the data format — is tested against it: *can each capability get what it
needs from the data, in the shape the data is stored?*

## Step 2 — The data design (the decision that makes or breaks it)

Each item needs three facts: a **cost**, a **full name**, and a
**description**. Options:

- *One attribute per fact per item* (`ITEM-BELL-COST`, `ITEM-BELL-NAME`, …):
  triples the attribute count and makes "list all items" a scavenger hunt.
- *One attribute per item, fields inside it*: one lookup gets everything
  about an item, and the item attributes form a findable family.

This manual — following the original, because the reasoning still holds —
takes the second road. One attribute per item, named `ITEM-<KEY>`, holding a
**pipe-delimited** record:

```text
&ITEM-BALL <vendor> = 10|A big red ball|It is very bouncy, and fun to play with.
```

Field order is fixed and documented: **1 = cost, 2 = full name,
3 = description.** Why pipes? Rule 1 of Lesson 1: choose a delimiter the
data cannot contain. Names and descriptions are full of spaces; they are
essentially never full of `|`. Why one attribute per item rather than one
giant attribute holding all items? Because adding, editing, and deleting
then touch exactly one attribute, `lattr(<vendor>/ITEM-*)` enumerates the
whole catalogue (Lesson 5), and a corrupted edit damages one item, not the
shop.

> **Daemon Studios house standard (flagged as such):** *data in tables, not
> code branches.* On Billy's games, catalogue data like this lives in
> dictionary-style data attributes — on a Data Dictionary object for shared
> data — and generic code reads the table, so adding a product is a data
> row, never a new command or a copied routine. The per-item attributes in
> this lesson are that same principle at tutorial scale: the moment you
> find yourself writing an `if the item is a bell…` branch, your data has
> leaked into your code, and it is time to move it back into the table.

### Keys, and the space problem

Attribute names cannot contain spaces, but item names ("red ball") do.
The catalogue key is therefore a *derived* form of the name: spaces
converted to tildes, `red ball` → `ITEM-RED~BALL`. The conversion is one
small ufunction, used by every command that touches the catalogue, so the
rule lives in exactly one place:

```text
&FN_KEY <vendor> = [edit(%0, %B, ~)]
```

`edit(<string>, <old>, <new>)` is the function form of `@edit` from the
building tutorial — string surgery without touching an attribute. (The
original lesson called this trick "space2tilde"; the name in this update
follows the manual's `FN_` convention. What you call yours matters less
than that there is *one* of it.) Note the corollary for command code:
build the full attribute name **once**, into a register —
`item-[u(FN_KEY, %0)]` captured with `setr()` — and reuse the register.
Recomputing a derived key in five places is five chances to compute it
differently.

## Step 3 — Privilege, in exactly one place

Customers may browse and buy. Only the vendor's owner — and staff — may
change what it sells or what things cost. That test will be needed by
`item-add`, `item-edit`, and any future stock command, so it is written
**once**, as a ufunction every one of them calls:

```text
&FN_PRIV <vendor> = [or(orflags(%#, Wr), controls(%#, me))]
```

- `controls(%#, me)` — does the command's user control this vendor
  (ownership or wizard power)?
- `orflags(%#, Wr)` — does the user carry any of the listed flags
  (**W**izard or **r**oyalty, in the original's spelling)? Flag letters
  differ between codebases — TinyMUSH historically used a different set —
  so verify the letters against `help orflags` and `help flags` on your
  TinyMUX 2.12 server; treat cross-server spellings as **UNVERIFIED**
  until checked.
- `or(…)` — boolean OR: 1 if either test passes.

When the game's staff structure changes — say, a `BUILDER` flag should also
count — you edit this one attribute and every stock command inherits the
new policy. That is the entire argument for the pattern, and it is the
tutorial-scale version of a production rule: *never scatter the same
permission test through a system.*

A 2026 addition the original did not make, because its era's games were
smaller: **log stock changes.** On a live game, a price change or a new
item is an economy event. At minimum, the confirmation message should say
what changed from what to what (Lesson 5's `item-edit` does); a production
vendor also writes a staff-visible audit line. Money systems without audit
trails are how small abuses become unresolvable arguments.

## Step 4 — The object, and its stock prototypes

Create the vendor and enable its commands (TinyMUX 2.12 / TinyMUSH form;
PennMUSH clears `NO_COMMAND` instead — Lesson 1):

```text
@create Vendor
@set Vendor = COMMANDS
```

For Moe's clone-from-stock mechanism, the vendor holds a prototype of each
item it sells — here, the classic trio for banishing confusion: a Bell, a
Book, and a Candle. Each is set `CHOWN_OK` so the buyer can take ownership
of the clone (which also keeps the purchase off the *vendor owner's*
quota):

```text
@create Bell
@set Bell = CHOWN_OK
@create Book
@set Book = CHOWN_OK
@create Candle
@set Candle = CHOWN_OK
give Vendor = Bell
give Vendor = Book
give Vendor = Candle
```

Set the vendor `OPAQUE` if your game supports it and you want customers
interacting through the catalogue commands rather than rummaging its
inventory directly — check `help @set` for the flag's exact effect on your
server (**UNVERIFIED** detail; the design works without it).

Also give the vendor a display header ufunction now — Lesson 2's shared
furniture, adapted: a rule, a centred title, a rule.

```text
&FN_HEADER <vendor> = [repeat(=, 78)]%R|[center(%0, 76)]|%R[repeat(=, 78)]
```

## Step 5 — Designing the stock commands' syntax

Command *syntax* is user interface design, and it deserves the same
deliberateness as the data format. The tempting one-liner —

```text
item-add <full name> = <cost>/<description>
```

— packs three facts into one pattern: unwieldy to type, brittle to parse,
and guaranteed to be re-learned by every user every time. This manual
follows the original's better instinct: **split creation from editing.**

```text
item-add <name>
item-edit <name> = <field>/<new value>
```

`item-add` creates the catalogue entry with sensible defaults; `item-edit`
changes one field at a time, by field *name*. Each command does one thing,
its pattern stays simple, and the edit command you'd need anyway becomes
the single path for all changes. A coder's command syntax is a fingerprint
— make yours the kind that is easy to read at a glance: verb first, one
idea per command, named fields over positional puzzles.

## Step 6 — `item-add`, built

The command must: test privilege (Step 3), refuse duplicates, create the
record with defaults. Three outcomes — a job for one `switch()` whose test
is a composite of the two boolean checks, in priority order:

```text
&CMD_ITEMADD <vendor> = $item-add *:@pemit %#=[switch(u(FN_PRIV):[hasattr(me, setr(0, item-[u(FN_KEY, %0)]))], 0:*, You don't have permission to do that., *:1, There is already an item by that name., [u(FN_ADD, %0, %q0)]Done.)]
```

Unpack the new pieces:

- **`$item-add *`** — the pattern's single `*` captures the typed name into
  `%0`. This is how `$`-commands take arguments: wildcards in the pattern,
  in order, into `%0`, `%1`, … — the same registers ufunction parameters
  use. (TinyMUX 2.12 proven trap, from Daemon Studios build notes: in
  `$`-command patterns use **plain capturing groups only** if you write
  regexp patterns — non-capturing groups silently break matching.)
- **`hasattr(me, <attribute>)`** — 1 if that attribute exists on the vendor.
  Note the key is built *inside* a `setr(0, …)`, so the success branch can
  reuse `%q0` instead of rebuilding it.
- **Case order matters.** Privilege is tested first: an unauthorised user
  is refused *before* learning whether an item exists. Error messages are
  information; order your refusals so they leak as little as possible to
  people with no right to the answer.

### Where the write happens — read this before Lesson 5

In the sketch above, the success branch calls a `FN_ADD` ufunction that
performs the `set()` side effect. That placement is deliberate, and on a
Daemon Studios game it is mandatory in spirit:

> **Daemon Studios house standard (flagged as such): single Writer for
> writes.** Display code and validation code should not set attributes
> directly from inside a `@pemit` argument. In production, the command
> validates, then `@trigger`s the game's Writer object, which performs the
> write; free text is staged, never interpolated into a queued command
> string. In this tutorial the write is isolated in one ufunction
> (`FN_ADD`) so there is exactly one place to move when the code graduates
> — and so the lesson's remaining code stays readable. Treat any tutorial
> code that sets data inline in a display string as a draft, not a model.

`FN_ADD` creates the record with defaults. The default *price* is itself
data — an attribute the owner can change without editing code:

```text
&DATA_DEFAULT_VALUE <vendor> = 10
&FN_ADD <vendor> = [set(me, %1:[v(DATA_DEFAULT_VALUE)]|%0|[capstr(art(%0))] %0)]
```

- `set(<object>, <attribute>:<value>)` — the side-effect function form of
  setting an attribute; it returns nothing displayable, which is another
  reason it belongs in its own ufunction rather than inside a sentence.
  Its availability and exact semantics on TinyMUX 2.12 should be confirmed
  in `help set()` — **UNVERIFIED** against this manual's testing.
- `art(<string>)` returns the correct article ("a"/"an") for a word, and
  `capstr()` capitalises — together they manufacture a respectable default
  description, `A red ball`, from the bare name. Defaults exist to be
  edited; their job is to make the catalogue *immediately usable*, not
  finished.

Try it:

```text
item-add Bell
item-add Book
item-add Candle
```

Each creates `ITEM-BELL`, `ITEM-BOOK`, `ITEM-CANDLE` — `10|Bell|A bell`,
and so on. (If a name has a space, watch the key conversion do its work:
`item-add red ball` creates `ITEM-RED~BALL` holding `10|red ball|A red ball`.)

## Step 7 — `item-edit`: the shape, and two ways to match a field name

Syntax: `item-edit <name> = <field>/<new value>` — three wildcards, three
registers: `%0` name, `%1` field, `%2` new value. Its `switch()` needs a
third test beyond privilege and existence: *is `%1` a real field?* The
fields, in record order, are the list `cost fullname description`, and
Lesson 5 finishes the command — but the matching question belongs here,
because it is a general tool:

- **`member(<list>, <item>)`** — returns the *position* of an exact match,
  or 0. `member(cost fullname description, cost)` is 1. It is
  **case-sensitive**, so normalise user input first:
  `member(cost fullname description, lcstr(%1))`. The position it returns
  doubles as the field index into the record — which is precisely why the
  field list and the record's field order must be kept in agreement, in
  writing, in one place.
- **`match(<list>, <pattern>)`** — like `member()`, but the pattern may
  contain wildcards and matching is case-insensitive:
  `match(cost fullname description, *name*)` returns 2. Wrapping the input
  in `*…*` accepts any *fragment* of a field name — forgiving of users,
  dangerous with fragments that match twice (`*e*` matches nearly
  everything, and `match()` returns the *first* hit, silently choosing for
  the user). Forgiving input is a virtue; ambiguous input silently
  resolved is a bug with good manners.

This manual's vendor uses `member()` on the normalised input: users type
the whole field name, and in exchange the command can never edit the wrong
field by accident. Save the `member()` result in a register when the
switch runs — Lesson 5's edit code needs that position again.

The command skeleton, with the final branch left as the exercise Lesson 5
completes:

```text
&CMD_ITEMEDIT <vendor> = $item-edit *=*/*:@pemit %#=[switch(u(FN_PRIV):[hasattr(me, setr(0, item-[u(FN_KEY, %0)]))]:[setr(1, member(cost fullname description, lcstr(%1)))], 0:*:*, You can't do that., *:0:*, I don't have that item., *:*:0, Specify one of: Cost Fullname Description, <edit code — Lesson 5>)]
```

## Debugging notes for this lesson

- **`item-add` reports a duplicate for a brand-new item** → the key
  conversion differs between the test and an earlier add. One `FN_KEY`,
  used everywhere — check for a hand-typed variant.
- **Privilege test passes for everyone / no one** → verify flag letters in
  `orflags()` against your server's help; flag alphabets are a classic
  cross-codebase porting failure.
- **A `switch()` case never fires** → remember: first match wins, and in
  `@switch` *command* code on TinyMUX 2.12 case values are not evaluated.
  Test each refusal path deliberately: no privilege, duplicate, success.
- **Record fields come back shifted** → someone edited the field list or
  the record format in one place only. The format is a contract; change it
  everywhere, in one commit, with the catalogue migrated.

## Exercises

1. Add a fourth field to the record — `stock` (how many the vendor may
   sell before running out) — updating: the format documentation, the
   defaults in `FN_ADD`, and the field list. Notice how many places the
   contract touches; that count is the true cost of a schema change.
2. Write the refusal audit version: make `item-add`'s success message state
   the key created and the default record it created.
3. `@decompile` the vendor, save, commit: `Lesson 4: vendor data + item-add`.

## Where this goes next

Lesson 5 finishes the system: the `list` display (enumerating the
catalogue with `lattr()`, numbering rows with `#@`), the completed
`item-edit` (list surgery with `replace()`), a `study` command for
inspecting one item, and the `buy` command that connects the catalogue to
the hardcode payment mechanism — including why the vendor serves one
customer at a time, and what it would take to serve many.

---

*Daemon Studios house standards referenced in this lesson (house standards,
not universal rules): items as parents granted through a shared, ledgered
grant engine; catalogue data in tables read by generic code; writes routed
through a single Writer. Full text: `~/MUX-STANDARDS.md` §§4–5, 11.*
*Flagged UNVERIFIED in this lesson: exact `@cost`/`@pay`/`@apay` behaviour
and `set()` function semantics on TinyMUX 2.12; `orflags()` flag letters
across codebases; `OPAQUE` flag detail. Check your server's help for each.*
