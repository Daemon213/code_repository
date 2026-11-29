# An Introduction to MUSH Security — 2026 Update

> **Credit block**
> - Original: *An Introduction to MUSH Security*
> - Original author: Joshua, aka Algol@NarniaGolden (signature on the original)
> - Source: Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/An Introduction to MUSH Security.txt`
> - 2026 update by Vael for Billy Mott (Daemon213)
> - Date: 2026-11-28
> - This is a new manual in fresh wording on the same topic and scope. It is not a reprint of the original. Short command syntax and help-style examples are shown for teaching; the prose is new.
> - Platform: TinyMUX 2.12 first. Where PennMUSH or TinyMUSH differ, the difference is flagged. Anything not verified against a running TinyMUX 2.12 server is flagged **UNVERIFIED**.

---

## Who this is for — including you, the ordinary player

The original opened with a point most security writing forgets: this is not only for Gods and wizards.

If you run a game, this manual is about the objects that can end it. If you are a player who builds or codes, it is about *your* objects and *your* commands, because a hole in a player's object is a disaster at player scale — your work destroyed, your character's possessions scattered, your private attributes read aloud — even when the game itself survives. Everyone who owns an object administers a small system. Administer it like it matters.

The companion manual in this set, *Ian's Big Guide to Securing Your MUX or MUSH (2026 Update)*, is the broad audit: flags, quotas, slamming, scanners, the human factors. This manual is narrower and deeper. It follows one thread from end to end:

> **Power lives in objects. Anything that can reach a powered object, speak in its voice, or write into its attributes is a potential way to borrow that power. Security is controlling those three paths.**

Four places where that thread surfaces, in the order this manual treats them:

1. The God character and wizard-powered objects — how much power exists, and where.
2. Locks — the famous trap in which a lock that looks owner-only is not.
3. Commands — how `@force` and evaluation turn harmless-looking globals into remote controls.
4. Attributes — how storing a player's raw words on the wrong object can turn data into code, plus a note on `@averb` attributes.

Start from the original's working assumption, because it has not aged a day: **treat everything as a potential hole.** A usable system cannot be made perfectly safe. It can be made safe enough that the remaining holes are few, known, watched, and small. That is the goal. Not purity — inventory and control.

---

## 1. The God character: a small target, deliberately kept small

God — object #1 on TinyMUX — is the single worst hole available, because God can do anything, including things no other wizard can undo easily. The defence is not cleverness. It is smallness.

- **God owns as close to nothing as the game allows.** Every object God owns is an object that runs at the highest possible privilege when it inherits. Systems that "need God to run" are usually telling you one of two things: the game is misconfigured (a permission that should be wizard-usable has been left God-only — fix the configuration), or the system genuinely reaches into other wizards' affairs (ask, hard, whether it needs to exist at all).
- **God carries no unnecessary attributes and no unnecessary flags.** In particular, God should not sit `INHERIT`: an inheriting God turns accidents into omnipotent accidents. (**UNVERIFIED** in the small: the exact flag behaviour of #1 varies by starter database and server lineage — examine your #1 on a staging copy and record what you find.)
- **God is use-locked to God** — an *is*-lock, in the exact sense of §3 below: `@lock/use` set so that only #1 itself passes, never anything that merely carries or resembles it. The lock-expression spelling for a strict is-lock is server-specific; §3 gives the principle and flags the syntax.
- **God is not a daily driver.** In 2026 terms: God is the root account. You do not browse from root, you do not roleplay from root, and you do not share root. Each wizard works from a named wizard character, individually accountable in the logs. God logins are rare, purposeful, and — on any game with more than one senior staffer — known to at least one other senior staffer after the fact.
- **God's password is a credential, not a game fact.** Unique, long, generated, stored in a password manager or secure vault — never in a build document, a findings file, a git repository, a chat, or an email. *Daemon Studios house standard (not universal law):* God and bot passwords live only in Billy's Secure Vault or the project's protected hidden files (MUX-STANDARDS §3). Change the stock God password at database creation, before anything else is built; a surprising number of starter databases have shipped with a documented default.
- **Give #1 a name that fits the game, keep the role identical.** *Daemon Studios house standard:* #1 carries a game-appropriate name rather than the bare default, chosen at foundation time and recorded in the game's brief — the dbref, role, and ownership structure do not change (MUX-STANDARDS §3).

If you do only one audit this year, do this one: examine #1, list what it owns, and justify every line or move the object to a wizard bot.

---

## 2. Wizard-powered objects: know how many you have

### 2.1 How an object gets wizard power

An ordinary object becomes a powered object — one whose code runs with wizard reach — by routes that all reduce to "its owner is powerful, and the object is allowed to act for its owner":

1. It is **directly flagged** with wizard power by God. (Direct flagging is the worst route: the power survives the owner's demotion. Ian's guide, §I.8, covers why; do not do it.)
2. It is owned by a wizard and set **`INHERIT`**, so it inherits that wizard's powers while it runs.
3. It is owned by a wizard **who is themselves set `INHERIT`** — in which case *everything that wizard owns* is effectively powered, whether or not each object was ever individually considered.

Route 3 is the catastrophe hiding in a single flag, and the original put its warning in capitals. This update will settle for bold, and mean it just as much:

**Wizards should never be set `INHERIT`.**

The reasoning is human, not technical. Wizards make mistakes. They prototype in public rooms, they paste code from a forum at midnight, they set a test attribute and forget it. If the wizard is not `INHERIT`, each of those objects is harmless until someone deliberately powers it, one object at a time, in a moment of attention. If the wizard *is* `INHERIT`, every mistake is born powered. A wizard who objects that removing the flag is tedious is asking you to trade a database rebuild — the actual stakes — for their convenience. Decline the trade.

By the same logic, an object should be `INHERIT` only if it truly performs operations that require its owner's powers. A remarkable amount of good softcode needs no wizard reach at all. Every object you de-power is an object that drops off the list in §2.2.

*Server-difference flag:* `INHERIT` semantics and the interaction between player flags and object flags are broadly similar across the TinyMUX / TinyMUSH / PennMUSH family, which is why this section transfers — but PennMUSH's `@power` system and its different treatment of object powers mean the *mechanisms* differ there. The inventory habit (§2.2) and the least-power rule transfer exactly; the flag spelling must be checked against your own help files. Anything here you cannot confirm in `help INHERIT` / `help @set` on your server is **UNVERIFIED** for your server.

*Daemon Studios house standard:* global objects are `INHERIT SAFE`, never `WIZARD`-flagged, sit in the Master Room, and are owned by dedicated wizard *bot* players under a fixed ownership scheme (Shape 1) — Code-BC owns code, CharGen-BC owns chargen, and so on — so power follows a role, not a person's passing enthusiasm (MUX-STANDARDS §3–§4).

### 2.2 Count them

You cannot protect a set you have not enumerated. The original's method still works as a teaching pattern: create a sacrificial test object, set it `INHERIT` under a wizard, and search for everything that test object *controls* — because control is the practical definition of "could be made to act, or be acted on, at power." In modern form:

```text
@@ Teaching pattern — run as a wizard, on a staging copy first.
@create Power Audit Dummy <example>
@set Power Audit Dummy=INHERIT
@search eval=controls(##,Power Audit Dummy)
```

(**UNVERIFIED** as written for TinyMUX 2.12: the `controls()` function and `@search eval=` form are long-standing in this codebase family, but confirm both in your server's help and test on staging. `@search` over a whole database is expensive — run it off-peak, or on an exported copy, and see Ian's guide §IX for a paced scanner pattern that is kinder to a live game.)

Every object on the resulting list is an object whose compromise is a game-level event. For each one, you should be able to answer, from written records rather than memory: What is it? Who owns it? Why is it powered? When was its code last reviewed, and by whom?

Then run the per-owner version: for each wizard, list the powered objects *they* own together with each object's use-lock (the pattern is a `@dolist` over the search results, `@pemit`ting name, dbref, and `lock(##/use)` to yourself). That listing feeds directly into §3 — because a powered object with a weak use-lock is the single most common real hole in this entire manual.

Do the count again after every package install, every new wizard, and every demotion. Demotion deserves its own line: **when a wizard loses the bit, audit their objects the same day** — inheritance protects you only if the objects were relying on inheritance in the first place (§2.1, route 1 is why direct flagging is banned).

### 2.3 Shrink the set on purpose

Expect the first honest count to be embarrassing. The original estimated that a typical game following just this section could cut its powered-object count in half; the exact fraction will vary, but the shape of the finding will not. Most powered objects are powered because powering them was the fastest way to make an error message stop, once, years ago. Fix the underlying permission, de-power the object, note it in the audit log, and enjoy the smaller blast radius.

---

## 3. Locks: the lock that is not the lock you think it is

This is the section the original is remembered for, and it earns it. It applies to any object whose use you mean to restrict — a wizard's toolkit, a staff toy, a private global. (Public globals are deliberately usable by everyone; they are secured by the rules in §4 and §5 instead.)

### 3.1 "Is" versus "carries"

You want: *only I can use this object.* The natural way to write it is a use-lock naming yourself:

```text
@lock/use WizToys=me
```

It does not mean what you think it means. In this codebase family, a bare name or dbref in a lock expression is historically an **"is-or-carries"** test: the would-be user passes if they **are** the named object, *or* if they are **carrying** it — it sits in their contents. Read that again with an attacker's eyes. If your powered toolkit can be picked up, dropped into, or otherwise placed inside a room or object that someone else controls, then that room or object can pass your lock — and a room running your toolkit's command runs it *as the room*, in a context you never intended, quite possibly at your power.

The secure form is the strict **is-lock**: a lock that tests identity only, written with the equality form:

```text
@lock/use WizToys==me
```

*Syntax flag — read this before typing:* the doubled `=` as the is-lock marker is the form documented in the original for its codebase family, and lock-expression grammar is one of the places the family members have diverged. **UNVERIFIED for TinyMUX 2.12 until you confirm it** in `help @lock`, `help locks`, and a live test: lock a test object both ways, then try to use it (a) as the owner, (b) as another character carrying a named key object, and (c) as a room containing it. Record which form behaved as a strict is-lock on *your* server, and standardise on that. The principle — *test identity, never possession, for anything powered* — is not in doubt. The spelling must be earned per server.

### 3.2 Audit the locks you already have

Take the powered-object inventory from §2.2 and print each object's use-lock beside its name. You are looking for:

- **No use-lock at all** on a powered, non-public object. Anyone who finds it can drive it.
- **Bare-name locks** (the is-or-carries trap above) on anything powered.
- **Locks naming a person who has left** — the lock still works; the accountability does not. Re-point it to a role (a staff bot, under the house pattern) or to the current holder.
- **Locks that name an object anyone can obtain** — a "key" that is lying in a public room is not a key.

Fix what you own. For what other wizards own, the original's etiquette still holds and is also good security practice: tell the owner what you found and how to fix it, or fix it and tell them you did. Quietly accumulating knowledge of other people's holes, unactioned, helps no one but a future attacker.

### 3.3 Locks beyond use-locks

The same discipline applies to the other lock types your server supports — enter, link, teleport, get/drop, parent, control, and channel locks among them. Two modern emphases:

- **Channels are locks too.** A staff channel with a default lock is a staff meeting held in the lobby. *Daemon Studios house standard:* every channel's lock is set deliberately for its audience and **tested both ways** with real test characters — an eligible one joins, an ineligible one is refused — before the tranche is called done (MUX-STANDARDS §10, §14).
- **A lock is a claim; a test is evidence.** Reading `examine` output tells you what the lock *says*. Only attempting the action as the wrong character tells you what it *does*. Build the wrong-character test into every audit in this manual.

---

## 4. Commands: `@force`, evaluation, and the innocent-looking global

Having restricted *who* can use an object, the next question is what its public commands do with what they are given. This section is about globals — commands everyone is *supposed* to run — that hand the enactor a piece of the object itself.

### 4.1 The worst command, and its respectable cousin

The worst version is easy to spot:

```text
&CMD_DO Global Object=$+do *:@force me={%0}
```

That is not a command; that is a suggestion box connected to a loaded object. Nobody ships that on purpose.

The respectable cousin ships all the time:

```text
&CMD_DO2 Global Object=$+do2 *:@force me={@pemit %#=You +do2'd: %0}
```

It looks like an echo. It is not safe, because of a fact about `@force` that must be understood precisely:

**`@force` evaluates its command argument before enqueueing it for the forced object.**

Substitutions happen *first*, in the forcing context. So anything that flows into that argument — the player's `%0`, or the contents of an attribute — is substituted into a string that is then treated as commands. And a command string is split on semicolons. Put the two together with the original's miniature example, restated: if an attribute a player can influence contains text like `hello; @destroy me`, and that attribute is substituted into a forced command without protection, the forced object does not receive one polite `@pemit`. It receives the `@pemit` *and then* the `@destroy`, at the forced object's power, aimed wherever the string points it.

Defences, in order of preference:

1. **Do not use `@force` in globals.** Almost everything people reach for `@force` to do is better done by `@trigger`ing a named attribute on the object itself, by `@wait 0={ … }` for deferral, or by simply running the commands directly in the command body — the body already runs as the object. Ian's guide (§II.4) makes the same recommendation from the queue side.
2. **If a legacy global truly needs it, brace the untrusted part.** Wrapping the substituted value in braces — `{ … }` — delays its evaluation so it arrives as data for the inner command rather than as new commands for the parser. The original demonstrated this fix; it works by changing *when* the text is evaluated, not by cleaning the text. Treat it as a containment device for code you are actively replacing, not as a licence to keep the pattern.
3. **Never build a forced string out of raw input at all** — no concatenation of player text into a command line, braced or not, in new code. *Daemon Studios house standard:* free text is *staged* — written to a data attribute and read by the code that needs it — never passed through a queued command string; and all writes route through a single Writer object (MUX-STANDARDS §4).

### 4.2 Test like an attacker, politely

Every global you ship or adopt gets the rude-input tests before it ships: arguments containing semicolons; arguments containing brackets and function calls; arguments containing `%` substitutions; a second invocation fired in the same breath as the first (the race test — see Ian's guide §II.3). Run them as a non-wizard character, against a staging copy, and read the object's attributes afterwards to confirm nothing extra executed and nothing unexpected was stored. "It didn't error" is not a pass. "It did exactly the one thing, and nothing else, and the stored state is exactly right" is a pass.

### 4.3 A TinyMUX 2.12 caution that belongs here

From hard-won build experience on this exact server (MUX-STANDARDS §7): in `$`-command patterns on TinyMUX 2.12, use **plain capturing groups only** — a non-capturing group `(?:…)` silently breaks matching, leaving a command that appears guarded and is not. Registers are single-character (`%qa`–`%qz`). And `@switch` case values are **not evaluated**, so a guard written as a bracketed expression in a case position compares literally and never fires. A command whose security depends on a branch that never fires has no security; it has a costume. Every restructured branch needs **both-branch proof**: one test that must take the branch, one that must not.

---

## 5. Attributes: when data becomes code

The subtlest hole in the original, and the one most relevant to ordinary players' objects — bulletin boards, mail editors, note systems, anything that stores what someone typed and later shows it, mails it, or runs it.

### 5.1 The shape of the trap

Picture a simple message editor. While you are "editing," the system keeps your draft in an attribute on the shared object, named after you — something like `MESSAGE-#1234` — and each new line you type is appended to it. Convenient. Now notice what else lives on that object: its commands, stored as attributes whose names begin with `$`. If the code that stores your text builds attribute names, or stores text, in a way you can influence — if, for instance, you can get the object to store a line beginning with `$` under an attribute name you choose — then your "message" is not a message. It is a command definition, waiting on a powered-or-public object for its trigger text.

The original's demonstration used exactly a bulletin board of the author's own (non-wizard, non-global — and still worth patching before anyone found it, which he did). Scale is not the point. The point is the category error: **text a user supplied was stored somewhere the server treats stored text as behaviour.**

### 5.2 Rules that prevent the whole category

1. **Store user text on a data object, not on the command object.** The global holds code; a separate, `NO_COMMAND` data object holds drafts, posts, and notes. Even if hostile text lands there, there is no parser listening to it. *Daemon Studios house standard:* one system = one global object, with shared data on the Data Dictionary — the separation this rule needs is already the house shape (MUX-STANDARDS §4).
2. **Mark stored-text attributes `NO_COMMAND`.** Any attribute created from user input gets `@set <obj>/<attrib>=NO_COMMAND` as part of its creation, so even on the wrong object it cannot be interpreted as a `$`-command. (Confirm the attribute-flag spelling in your server's `help @set` — attribute flags are another family-divergence point; **UNVERIFIED** until checked.)
3. **Never let user input begin an attribute name, and never build attribute names out of raw user input.** Names come from your code: a fixed prefix plus a server-generated key (a dbref, a sequence number *you* maintain), never the player's text, a player's chosen title, or a player's name typed freehand.
4. **Treat display as a risk too.** Text stored safely can still bite when it is later substituted into an evaluating context — a mailer that `@force`s, a viewer that `u()`s the attribute, a digest that `eval()`s formatting. Audit the *readers* of stored text, not only the writers. (Ian's guide §II.1 covers the evaluating-list version of this; the two sections are one lesson wearing two coats.)
5. **Players: apply this to your own objects.** Your room's guestbook, your character's note-taker, your shop's order board — same rules, smaller stakes, identical mechanics. If you did not write the code, ask who did, and whether stored text is `NO_COMMAND` on a data object. "I downloaded it" is not an answer to that question.

---

## 6. `@averb` attributes: the door you did not know you built

A short section, kept short in the original and kept short here, because the advice is simple.

Action verbs — the `@averb` family, by which an object can be made to respond when it is taken, dropped, entered, used, and so on — can potentially be triggered by **anyone who can perform the triggering action**, including people the object's commands were carefully locked against. A use-lock on your `$`-commands does nothing for an `@ause` you forgot you set.

So: inventory them. For every object you own that matters, list its averb attributes alongside its commands during the §2.2 audit. For each one, ask who can trigger it and what runs when they do. If an averb must be restricted, the check has to live **inside the averb's code** — an explicit test of the enactor at the top — because the lock system is not standing at that door. (**UNVERIFIED** in detail: the exact set of averb attributes and their trigger conditions differ across the codebase family; enumerate yours from `help @a-attributes` / equivalent on your server.)

---

## 7. The 2026 perimeter around the same old core

The original was written when the game was the system. Your game now sits inside other systems, and a failure in any of them lands on the powered objects above:

- **Credentials.** God and wizard passwords: unique, manager-stored, never reused from any other service, never shared in chat or mail. Two-factor authentication on the hosting account, the git account, the registrar, and the community Discord — a phished host account bypasses every lock in §3 without touching the game.
- **Code in git, reviewed.** Export softcode per-object to files; keep them in version control; require a second reader for powered code before it loads. History is your incident-response tool: when (not if) something odd is found, `git log` on the globals is how you learn whether it was always there. Never commit credentials or player data — code only.
- **Backups you have restored from.** Scheduled checkpoints, copied off-server, with a restore rehearsed on a staging port. The powered-object inventory (§2.2) should be regenerable from the restored copy — test that too.
- **Player data care.** Registration emails, connection logs, and application text are personal data. Minimum collection, stated retention, staff-only access, no casual browsing. Write the policy down; follow it when it is inconvenient, which is the only time it counts.
- **Bridges and bots.** A Discord bridge or web client holding a wizard-capable credential is a powered object that lives outside the database. Inventory it in §2.2's list, lock it by §3's principles, and review its code by §4's standards.

None of this replaces the core. It protects the core's perimeter so the core's rules get to matter.

---

## 8. A one-page audit you can actually run

Do these in order. Write down the results. Date the page.

- [ ] Examine #1: attributes, flags, use-lock (strict is-lock), owned objects — each justified or moved.
- [ ] Confirm no wizard character is set `INHERIT`. Confirm every `INHERIT` object can say why.
- [ ] Produce the powered-object inventory (§2.2). Count it. Compare with last time.
- [ ] Print every powered object's use-lock. Fix bare-name (is-or-carries) locks to strict is-locks, verified by a live wrong-character test.
- [ ] Confirm demoted/ departed staff own nothing powered and hold no working locks (§2.2, §3.2).
- [ ] Grep the globals for `@force` built from arguments, `eval(`, `s(`, and evaluating list functions over raw input. Justify or rewrite each hit (§4, Ian §II).
- [ ] Confirm user text is stored on data objects, `NO_COMMAND`, under code-generated attribute names (§5).
- [ ] List averb attributes on staff and global objects; confirm each carries its own enactor check or is intentionally public (§6).
- [ ] Run the rude-input tests (§4.2) as a non-wizard on staging. Record pass/fail per command.
- [ ] Check the perimeter: 2FA on hosting/git/community accounts, backup restore rehearsed, God password location known to be vault-only (§7).
- [ ] File the page. Set the date for the next one.

*Daemon Studios house standard:* this audit is not separate from building. The verification gate in MUX-STANDARDS §14 — proof characters through chargen, exits walked both ways, channel locks tested both ways, help for every command, registry current — is the same instinct applied to new work: claims are not evidence; tests are.

---

## Credits

- Original manual: Joshua, aka Algol@NarniaGolden — the God-hygiene rules, the `INHERIT` warning, the is-or-carries lock trap, the `@force` evaluation analysis, the attribute-injection example (from his own bulletin board on Narnia, patched before exploitation, as he told it), and the `@averb` caution are his.
- 2026 update: Vael, for Billy Mott (Daemon213), 2026-11-28 — fresh wording throughout, TinyMUX 2.12 orientation with server differences flagged, both-branch/rude-input testing, and the modern perimeter material added.
- House standards flagged in the text as "Daemon Studios house standard" are Billy's, from `~/MUX-STANDARDS.md`, offered as a worked example, not universal law.
- Companion in this set: *Ian's Big Guide to Securing Your MUX or MUSH (2026 Update)* — the broad audit of flags, quotas, slamming, scanners, and people.
