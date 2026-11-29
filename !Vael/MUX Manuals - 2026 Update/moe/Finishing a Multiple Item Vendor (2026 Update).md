# Moe's MUSH Code Manual — Lesson 5: Finishing a Multiple Item Vendor (2026 Update)

> **Original:** *Moe's MUSH Code Manual, Lesson 5 — "Finishing a Multiple
> Item Vendor" / "Pay No Attention to the Man Behind the Curtain!"*, by Moe.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, at
> `!MUX Files/Manuals/!Moe_s MUSH Code Manual/Finishing a Multiple Item Vendor.txt`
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

Lesson 4 designed the system and built its foundations. Recap — the vendor
object (placeholder `<vendor>` throughout; substitute your own) holds:

- **Data:** one attribute per item, `ITEM-<KEY>`, a pipe-delimited record
  `cost|fullname|description`; keys derived from names by `FN_KEY` (spaces
  → tildes); a `DATA_DEFAULT_VALUE` for new stock.
- **Stock so far:** Bell, Book, and Candle — catalogue entries created with
  `item-add`, prototype objects sitting in the vendor's inventory, each
  `CHOWN_OK`.
- **Shared ufunctions:** `FN_PRIV` (the one privilege test), `FN_KEY`,
  `FN_ADD` (the isolated write), `FN_HEADER`.
- **Commands:** `item-add` complete; `item-edit` sketched to its final
  branch.

This lesson finishes all of it: the **`list`** display, the completed
**`item-edit`**, a **`study`** command, and **`buy`** — the command that
joins the softcode catalogue to the hardcode payment mechanism. If any of
the recap is unfamiliar, Lesson 4 first; this lesson spends its words on
the new material.

---

## The `list` command: enumerating what you cannot name in advance

Every command so far knew its attribute's name. `list` cannot: its whole
job is to discover which `ITEM-*` attributes exist. The tool is
`lattr(<object>/<pattern>)`, which returns the names of attributes matching
a pattern:

```text
lattr(me/ITEM-*)
```

returns something like `ITEM-BELL ITEM-BOOK ITEM-CANDLE` — a space-delimited
list, in the server's sorted order. Two properties drive the design:

- **The order is stable.** Given the same catalogue, `lattr()` returns the
  same order every time, so an item's *position* in that list is a reliable
  handle. That is what makes buying by number (below) possible: the number
  a customer sees in `list` is the position `buy` will look up.
- **The pattern is a trust boundary.** `ITEM-*` matches the catalogue
  because the catalogue's naming convention is disciplined (Lesson 4). If
  stray attributes can wander into the namespace, they wander into the
  display. Naming conventions are load-bearing.

### `#@`: where am I in this list?

Inside `iter()`, alongside `##` (the current element), `#@` is the current
element's **position**, counting from 1:

```text
think [iter(a b c d, #@> ##, , %R)]
```

```text
1> a
2> b
3> c
4> d
```

`list` uses `#@` to number its rows, so the display and the `buy` command
speak the same numbers.

### Reading fields out of a record

Two extraction tools, both taking an explicit delimiter:

- `extract(<list>, <start>, <count>, <delimiter>)` — a slice of elements.
  `extract(10|Bell|A bell, 2, 1, |)` is `Bell`.
- `first(<list>, <delimiter>)` / `last(<list>, <delimiter>)` — the first /
  last element; convenient names for the two extractions you do constantly.

### The command

```text
&CMD_LIST <vendor> = $list:@pemit %#=[u(FN_HEADER, List of Items)]%R[B][ljust(Item, 25)]Cost%R[B][ljust(----, 25)]----%R[iter(lattr(me/ITEM-*), [ljust(#@> [extract(setr(0, v(##)), 2, 1, |)], 25)][first(%q0, |)], , %R)]%R[repeat(-, 78)]
```

Walk the row logic inside-out, once, slowly:

1. `v(##)` — the current attribute's *value*: the item's record. (We are
   iterating attribute **names**, so `##` is a name like `ITEM-BELL`, and
   `v()` reads it. Remember Lesson 2: `v()` for values, `u()` for code.)
2. `setr(0, …)` — stash the record in register 0, because we need two
   different fields from it and refuse to fetch it twice.
3. `extract(%q0-as-set, 2, 1, |)` — field 2, the full name, justified into
   the 25-wide column behind its `#@>` number.
4. `first(%q0, |)` — field 1, the cost, in the final column (no
   justification needed; nothing follows it — Lesson 2's rule).

With Lesson 4's stock in place, `list` produces:

```text
==============================================================================
| List of Items |
==============================================================================
 Item                     Cost
 ----                     ----
 1> Bell                  10
 2> Book                  10
 3> Candle                10
------------------------------------------------------------------------------
```

(The leading space on rows is `%B` doing deliberate work: a column of
numbers reads better not glued to the screen edge.)

**"It displays nothing!"** — the failure the original lesson anticipated,
and still the first thing that happens to everyone: the display is fine;
the *catalogue* is empty. `list` shows what `item-add` created. If you
skipped ahead, go back and add the Bell, Book, and Candle, and confirm
with `examine <vendor>/ITEM-*` before debugging display code that was
never broken.

> **A TinyMUX 2.12 caution (Daemon Studios proven build note):** never
> count attributes with `words(lattr(…))`. It is a documented trap on this
> server. When Lesson 5's `buy`-by-number needs "how many items are
> there," it must get that number a safe way — for example by counting a
> list the code already holds for display, or another method you have
> verified against your server's help. If you cannot verify one, treat the
> counting step as **UNVERIFIED** and test it on a scratch object with a
> known catalogue before shipping it.

---

## Completing `item-edit`: list surgery with `replace()`

Lesson 4 left one branch unwritten. Its inputs, already validated by the
time the branch runs: `%0` the item name, `%1` the field name, `%2` the new
value; register 0 holds the attribute name (`ITEM-<KEY>`); register 1
holds the field's **position** (from `member()` — which is why the field
list `cost fullname description` is written in record order).

The edit itself is four steps, and it is the general pattern for changing
one field of any delimited record anywhere in mushcode:

1. **Fetch** the record into a register: `setq(2, v(%q0))`.
2. **Replace** the field: `replace(<list>, <position>, <new value>,
   <delimiter>)` returns the whole record with that one element swapped:
   `replace(%q2, %q1, %2, |)`.
3. **Store** the result back into the same attribute — via the isolated
   write path, per Lesson 4's rule (in the tutorial, the `set()` call
   inside this branch is that path's one home; on a Daemon Studios game
   this step is a `@trigger` to the Writer — house standard, flagged).
4. **Confirm, with the old value named.** A confirmation that says only
   "done" teaches the user nothing and audits nothing. Say which field,
   of which item, is now what — and on a production system, what it *was*.

Assembled, the final branch is:

```text
[setq(2, v(%q0))][set(me, %q0:[replace(%q2, %q1, %2, |)])]The [capstr(%1)] for %0 is now: %2
```

and the completed command (Lesson 4's skeleton with the branch filled in):

```text
&CMD_ITEMEDIT <vendor> = $item-edit *=*/*:@pemit %#=[switch(u(FN_PRIV):[hasattr(me, setr(0, item-[u(FN_KEY, %0)]))]:[setr(1, member(cost fullname description, lcstr(%1)))], 0:*:*, You can't do that., *:0:*, I don't have that item., *:*:0, Specify one of: Cost Fullname Description, [setq(2, v(%q0))][set(me, %q0:[replace(%q2, %q1, %2, |)])]The [capstr(%1)] for %0 is now: %2)]
```

Dress the stock properly now:

```text
item-edit Bell = cost/15
item-edit Bell = description/A small brass bell, bright-toned and eager to be rung.
item-edit Book = fullname/A battered book of hours
```

Run `list` again and watch the catalogue become a shop's.

Why `member()` and not the forgiving `match()` here (Lesson 4's open
question, now closed): because this command *writes*. A read command that
guesses wrong shows a wrong item; a write command that guesses wrong
*changes* a wrong field, possibly on a wrong item, and the confirmation
may be the only evidence. Strictness scales with consequence.

---

## `study`: inspecting one item

Customers need the description field — the one field `list` does not show.
`look`, `examine`, and `view` are taken (hardcode, or a game's `+view`
system we must not shadow), so the command is named `study`:

```text
&CMD_STUDY <vendor> = $study *:@pemit %#=[ifelse(hasattr(me, setr(0, item-[u(FN_KEY, %0)])), You study the [extract(setr(1, v(%q0)), 2, 1, |)]:%R%R[last(%q1, |)]%RCost: [first(%q1, |)], Sorry — nothing by that name is sold here. Type 'list' to see the stock.)]
```

One test (`hasattr()`), two outcomes (`ifelse()` — binary, so no `switch()`
needed, per Lesson 3). Success shows full name, description, and cost —
fetched once into register 1 and extracted three ways. Failure does the
second-most-important thing a command can do: it tells the user the
*corrective action*, not just the error. Every refusal in this system names
its remedy; hold your own code to that.

Exercise the original left you, now assigned in earnest: extend `study`
to accept the item's **number** as well as its name, reusing the
number-resolution ufunction built for `buy` below. One resolver, two
callers — if you find yourself writing the lookup twice, stop and extract
it.

---

## `buy`: joining the catalogue to the payment hardcode

Recall the mechanism from Lesson 4: the hardcode sells **one item at the
vendor's current `@cost`**. So `buy` does not take money. `buy`:

1. Resolves the customer's choice — **by name or by number** — to a
   catalogue attribute.
2. Refuses if the item does not exist, or if another sale is in progress.
3. Records the pending sale on the vendor: **who** is buying, and **what**.
4. Sets the vendor's cost to that item's price.
5. Tells the customer to pay — at which point `@pay`/`@apay` (below) finish
   the transaction and clear the pending record.

### One customer at a time — a stated limit, and its price

The pending sale lives in a single attribute, `DATA_CURRENT`, holding
`<buyer dbref>|<item attribute name>`. One slot means one customer: a
second `buy` while a sale is pending is refused, politely, with the reason.
That is a real limitation and this manual states it rather than hiding it,
because Lesson 4's first rule was *know what your system does* — including
what it refuses to do.

The modern alternative — a pending record *per customer*, keyed by dbref,
with an expiry — is genuinely better for a busy shop and genuinely more
code: cleanup, abandonment, and race behaviour all become your problem.
For a teaching vendor, one-at-a-time is the right scope. For a production
shop on a 2026 game, per-customer state with a timeout is the expected
standard, and the catalogue/`buy` structure here extends to it without
redesign. *(Daemon Studios house standard: the production destination is
the shared grant engine of Lesson 4 — a purchase triggers a ledgered grant
of a child of the item parent, idempotent against retries and restarts.
The pending-sale record in this lesson is the tutorial ancestor of that
ledger entry.)*

### The command

```text
&CMD_BUY <vendor> = $buy *:@pemit %#=[ifelse(isnum(%0), u(FN_BUYNUM, %0), switch(hasattr(me, setr(0, item-[u(FN_KEY, %0)])):[hasattr(me, DATA_CURRENT)], 0:*, That isn't something sold here. Type 'list' to see what is available., *:1, Sorry — I'm in the middle of another order. A moment, please., u(FN_SELL, %q0)))]
```

- `isnum(%0)` routes numeric input to the number path.
- The name path reuses the now-familiar composite test: *exists?* and
  *busy?*, refusals first, and the success branch delegates to `FN_SELL` —
  because the number path ends in the same place, and shared endings are
  written once.

```text
&FN_SELL <vendor> = [set(me, DATA_CURRENT:%#|%0)][set(me, DATA_COST:[first(v(%0), |)])]Thank you! Please 'give [name(me)]=[v(DATA_COST)]' to complete your purchase.
```

`FN_SELL` receives an **attribute name** (`ITEM-BELL`), whoever calls it:
it records buyer and item, stages the price where the payment step can
read it, and instructs the customer. Two honest notes:

- The original design set the vendor's `@cost` directly. How a softcoded
  command sets the hardcode cost attribute on TinyMUX 2.12 — and whether
  `@cost` as an attribute is written with `@cost` itself, via a staged
  attribute the payment reads, or another mechanism — is **UNVERIFIED**
  in this update; the staged `DATA_COST` above is the conservative design,
  and the `@pay`/`@apay` wiring below must be matched to your server's
  `help @cost` before this vendor takes a single penny on a live game.
- Storing the buyer by **dbref**, never by name: names change and collide;
  dbrefs are identity (Lesson 1's rule, paying off again).

### Buying by number

```text
&FN_BUYNUM <vendor> = [ifelse(gt(%0, <verified item count>), Sorry — there aren't that many items for sale., ifelse(hasattr(me, DATA_CURRENT), Sorry — I'm in the middle of another order. A moment, please., u(FN_SELL, extract(setr(9, lattr(me/ITEM-*)), %0, 1))))]
```

The heart of it: `extract(lattr(me/ITEM-*), %0, 1)` — the `%0`th attribute
name in the same stable order `list` numbered. Because `list` and `buy`
read the *same* `lattr()` ordering, the numbers agree — provided nothing
adds or removes stock between the customer's `list` and their `buy`. On a
real shop that race is worth one line in your help file ("numbers follow
the current list"); in a busy production system it is worth keying sales
by item key instead of position. The `<verified item count>` placeholder
is deliberate: see the `words(lattr(…))` caution in the `list` section
above. Fill it with a counting method you have tested on your server, not
one you copied from a manual — this one included.

### Payment: `@pay` and `@apay`

When the customer pays the staged amount, the hardcode fires two
attributes on the vendor:

**`@pay`** — the message the *payer* sees. Ours also does the customer
care: name what they bought, and tell them the three steps that make the
clone theirs — `get` it (a clone appears **in the room**, not in their
inventory), `@chown` it, and clear its `HALT` flag:

```text
@pay <vendor> = [name(me)] sets [setr(0, extract(v(last(v(DATA_CURRENT), |)), 2, 1, |))] on the counter for you. Please 'get %q0', then '@chown %q0', and '@set %q0=!HALT'. Thank you for shopping!
```

Read the nested fetch once: `DATA_CURRENT` is `buyer|attribute-name`;
`last(…, |)` takes the attribute name; `v(…)` reads that attribute's
record; `extract(…, 2, 1, |)` takes field 2, the full name. Three lessons
of list handling in one breath — which is exactly why it is broken down
here rather than left as an incantation.

**`@apay`** — the action run on successful payment. It clones the
prototype corresponding to the pending item, announces the sale to the
room, and — critically — **clears the pending record** so the next
customer can be served:

```text
@apay <vendor> = @clone [edit(after(last(setr(0, v(DATA_CURRENT)), |), ITEM-), ~, %B)]; @emit [name(me)] puts [name(first(%q0, |))]'s order on the counter.; @wipe me/DATA_CURRENT
```

The prototype's *name* is recovered from the attribute name by reversing
the key conversion: strip the `ITEM-` prefix (`after()`), turn tildes back
into spaces (`edit()`). All vendor-held prototypes and the vendor itself
must be owned by the same character for `@clone` to have the rights it
needs — a permissions fact to verify in your testing, and one more reason
the ownership step is shouted in `@pay` rather than left to chance.

**Failure hygiene:** if a customer buys, never pays, and walks away,
`DATA_CURRENT` blocks the shop until someone clears it. Add a staff
`buy/reset`-style command (privilege-tested with `FN_PRIV`) that wipes
the pending record, and say so in the vendor's help. Every stateful system
needs a documented way back to its empty state — Lesson 4's "refuse
gracefully" grown up into "recover gracefully."

**Exact `@pay`/`@apay`/`@clone` semantics on TinyMUX 2.12 — trigger
order, which substitutions are available inside them, clone ownership and
cost — are UNVERIFIED in this update.** The design above follows the
original lesson's mechanism. Before this vendor is used anywhere but a
practice object: read `help @pay`, `help @apay`, `help @clone`, and
`help @cost` on your server, then run the proof below with a second
character and a handful of pennies.

---

## The finished system, on one page

| Attribute | Job |
|---|---|
| `ITEM-<KEY>` × n | The catalogue: `cost\|fullname\|description` |
| `DATA_DEFAULT_VALUE` | Default price for new stock |
| `DATA_CURRENT` | The one pending sale: `buyer dbref\|item attribute` |
| `DATA_COST` | Price staged for the pending sale |
| `FN_KEY` / `FN_PRIV` / `FN_ADD` / `FN_SELL` / `FN_BUYNUM` / `FN_HEADER` | Shared subroutines — each rule in one place |
| `CMD_LIST` / `CMD_ITEMADD` / `CMD_ITEMEDIT` / `CMD_STUDY` / `CMD_BUY` | The five commands |
| `@pay` / `@apay` | The hardcode payment seam |

## Proof — the gate this system must pass before it is "done"

*(Daemon Studios house standard, flagged as such: installed ≠ exercised ≠
proven. A system is done when a fresh, non-wizard character has used it
end-to-end — see `~/MUX-STANDARDS.md` §14.)* For this vendor:

1. As the owner: add three items; edit each field once; `list` and `study`
   each item, by name **and** by number.
2. As a *different, non-privileged* character: confirm `item-add` and
   `item-edit` refuse you — and refuse you *first*, before any
   item-existence information leaks.
3. Buy by name; pay; confirm the clone appears, `@chown` works, and
   `DATA_CURRENT` is cleared (the next buy is not refused as "busy").
4. Buy by number; abandon the sale unpaid; clear it with the reset path;
   buy again successfully.
5. Break it on purpose: buy a nonexistent item, study a nonexistent item,
   edit a nonexistent field — every path answers with a sentence and a
   remedy, never silence.

## Debugging notes for this lesson

- **Numbers in `list` don't match `buy`** → something changed the
  catalogue between the two, or the two commands are not reading the same
  `lattr()` pattern. Check the pattern character by character.
- **Shop stuck "busy" forever** → an abandoned `DATA_CURRENT`. Clear it;
  then ask why your reset path was not discoverable.
- **Wrong field edited** → the field list and the record format disagree
  about order. They are one contract in two places; fix both, in one
  commit.
- **`@apay` fires but no clone** → ownership/`@clone` permissions, or the
  prototype name reconstruction (`after()`/`edit()`) produced a name that
  matches nothing in the vendor's inventory. `examine` the vendor and
  compare by eye.

## Exercises

1. Extend `study` to accept numbers, sharing `buy`'s resolver (extract the
   resolver into its own `FN_` if it is not already).
2. Add the staff reset command and document the vendor — a `HELP_VENDOR`
   attribute on the object listing every command, its syntax, and who may
   use it. *(House standard echo: a command does not ship without help.)*
3. `@decompile` the whole vendor, save, commit: `Lesson 5: vendor complete`.

## Where this goes next

Lesson 6 leaves the shop and builds the game's **clock**: an IC time
system that runs faster than real time, computed from a fixed epoch with
the same `div()`/`mod()` discipline you used for idle time — and, new in
this 2026 edition, wired to the grid, so room descriptions can change with
the IC hour and the IC season.

---

*Daemon Studios house standards referenced in this lesson (house standards,
not universal rules): proof/verification gate before a system is called
done; purchases in production route through the shared, ledgered grant
engine; every command ships with help. Full text: `~/MUX-STANDARDS.md`
§§5, 10, 11, 14.*
*Flagged UNVERIFIED in this lesson: counting attributes via
`words(lattr(…))` on TinyMUX 2.12 (flagged as a known trap — verify a safe
alternative); how softcode sets the hardcode `@cost`; exact
`@pay`/`@apay`/`@clone` semantics and available substitutions on TinyMUX
2.12. Verify all of these against your server's help and a scratch-object
proof before live use.*
