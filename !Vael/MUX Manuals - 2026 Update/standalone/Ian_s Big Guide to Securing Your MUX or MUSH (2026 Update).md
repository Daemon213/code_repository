# Ian's Big Guide to Securing Your MUX or MUSH — 2026 Update

> **Credit block**
> - Original: *Ian's Big Guide to Securitying Your MUX or MUSH (and other complaints)* — note the original spelling, "Securitying," preserved here for the record; the corrected spelling "Securing" is used in this update's title.
> - Original author: Ian Elliot, known on most MU*s as Ian (Ian@BrazilMUX). Revisions in the original were assisted by Moe@ChicagoMUSH.
> - Source: Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/Ian_s Big Guide to Securitying Your MUX or MUSH.txt`
> - 2026 update by Vael for Billy Mott (Daemon213)
> - Date: 2026-11-28
> - This is a new manual in fresh wording on the same topic and scope. It is not a reprint of the original. Short command syntax and help-style examples are shown for teaching; the prose is new.
> - Platform: TinyMUX 2.12 first. Where PennMUSH or TinyMUSH differ, the difference is flagged. Anything not verified against a running TinyMUX 2.12 server is flagged **UNVERIFIED**.

---

## What this guide is, and who it is for

This is a guide to not leaving your game open to abuse — by accident, by optimism, or by code you installed because it looked finished.

The original made a claim that still holds: a complex softcode system does not have to be exploitable. Most real-world MU* compromises are not exotic. They are a flag nobody removed, a lock nobody set, a command that trusted its input, a wizard object left readable, a package installed whole and never audited, or a demoted staffer whose objects kept their powers after the person lost theirs.

This update keeps Ian's structure and his impatience, and widens the scope in one direction the original could only gesture at: in 2026 the game does not live alone. It lives on a VPS or a home VM, behind a hosting account, next to a Discord server, a wiki, a git repository, and a backup drive. A softcode hole can still wreck a database in seconds. A reused hosting password can wreck everything around it. Both are in scope here, but softcode and configuration stay the centre, as they were in the original.

Read it in this order:

- **Section I** if you have ten minutes and a game that is already open. It is the checklist of things most likely to be wrong right now.
- **Section II** if you code. It works through the classic evaluation, queue, and semaphore failures with examples.
- **Sections III–V** if you run the place: flags and locks for non-coders, raising the cost of finding anything to attack, and what to do when someone is actively trying.
- **Sections VI–VII** for keeping it secured over time, and for risks that sit outside softcode.
- **Section VIII** is the summary. **Section IX** gives you a scanner pattern to adapt. **Section X** is credits.

A companion manual in this set, *An Introduction to MUSH Security (2026 Update)*, covers the same ground from a different angle — God hygiene, `INHERIT`, is-locks, `@force`, and user input stored as attributes. Ian's guide is the broad audit; that one is the deep dive on powered objects. They cross-reference each other instead of repeating each other. Read both if you hold a wizard bit.

---

## Section I — Overview for the impatient

Twenty things to check before you check anything else. None of them are theoretical. Every one has been found, live, on a real game.

### 1. `JUMP_OK` left on across the grid

Setting large parts of the roleplay grid `JUMP_OK` is friendly. It is also a teleport network for anyone you meant to keep somewhere else: unapproved characters, problem players confined to an OOC area, guests who should never reach an IC room. If a room does not need to be a teleport destination, it does not get the flag. Movement you actually want should come from a coded `+teleport`/`+move` command that checks approval, IC/OOC status, and the destination's lock — and logs failures staff can review.

### 2. `ABODE` rooms

A room set `ABODE` can become someone's home. A player whose home is somewhere they should not be has a reliable way back there, including the old trick of being dropped by an object while `STICKY` so the server sends them "home." Leave `ABODE` off. If a housing system genuinely needs it, set it through staff process, on that system's rooms only, with the home-setting path itself locked and logged.

### 3. `LINK_OK` without a link lock

`LINK_OK` invites anyone to open an exit into the room. On a staff nexus, a chargen room, or a code room, that is not an invitation you meant to send. Never use `LINK_OK` bare. If it is needed at all, pair it with a link lock naming exactly who may link, and restrict who can set the flag in the first place.

The three flags above are a family. All three say "access control is someone else's problem." It is yours.

### 4. Check-then-act commands with no semaphore

A command that reads a state ("has this player voted / been paid / used their free reroll?"), decides, and then writes the new state in a later queued action has a race in it. Queue the command twice quickly and both copies may pass the check before either writes. On TinyMUX 2.12, remember also that `@switch` case values are **not evaluated** — a branch that looks like a guard may never fire at all (see MUX-STANDARDS §7, and Section II below). State-changing commands that must happen once need a semaphore (`@wait`/`@notify`/`@drain` discipline), a single atomic write path, or both. Section II works the voting example in full.

### 5. A Master Room actually called "Master Room"

Security by obscurity is not a defence on its own, and this guide will say so again in Section IV. But there is no prize for labelling the room that holds every global object in the game with its exact function. Name it something unremarkable. Then secure it properly anyway, because its dbref is not a secret and never was.

### 6. Exits into the Master Room

Every exit is a door, and a door is a thing that can be opened, mis-locked, or found. Staff with teleport access do not need an exit into the Master Room. Do not build one "for convenience." If one exists from a starter database or a package install, remove it and note the removal in your audit log.

### 7. Findable, destructible Master Room objects

Global objects should be `UNFINDABLE` so they are not casually associated with their location, and protected against accidental destruction — on TinyMUX, check the current flag set for the protective flag your build uses rather than assuming a name from another codebase (**UNVERIFIED**: exact protective-flag naming differs between TinyMUX, TinyMUSH, and PennMUSH lineages; verify with `help @set` / `help flags` on your server). The Master Room itself gets the same treatment.

*Daemon Studios house standard (not universal law):* global objects are `INHERIT SAFE`, never `WIZARD`-flagged, live in the Master Room (#2), are owned under the Shape 1 bot-ownership scheme, and are listed in a registry object. See `~/MUX-STANDARDS.md` §3–§4.

### 8. Objects flagged `WIZARD`, or powered objects whose owner was demoted

An object with wizard powers is a wizard that never sleeps and never gets demoted — unless you remember to demote it too. Demotions happen in bad weeks, in a hurry, with feelings running high. That is exactly when a sweep of the person's objects does not happen. The safe pattern is inheritance: an object takes the powers of its current owner, so when the owner loses the bit, the objects lose it too. Do not flag individual objects `WIZARD` to solve a permissions problem. Solve the permissions problem.

**PennMUSH note:** PennMUSH's power model differs, and this item does not transfer literally. The underlying rule does: power should follow a current, reviewable grant, not a flag set once and forgotten.

### 9. `VISUAL` on powered or staff-owned objects

A `VISUAL` object can be examined by people who do not own it. On a powered object that means strangers reading your source code looking for the weak line — and, on servers and objects where function evaluation can be reached through an attribute, sometimes more than reading. Never set staff code `VISUAL` as a teaching aid. Teach from a de-powered copy in a sandbox area, or from your git repository, where the code is supposed to be read.

### 10. Locks that were never set

Flags are the blunt instrument; locks are the precise one, and they are chronically under-used. The recurring failures have not changed since the original: guests wandering into chargen, ordinary players joining staff channels, takeable objects that were meant to be scenery. Every channel, room, exit, and command has an intended audience. Write it down, set the lock to match, and — this is the 2026 addition — **test it both ways** with real test characters: one who should get in, one who should not. A lock you have only read is a lock you are hoping about.

### 11. Over-powered objects

Give an object the minimum flags and powers its job requires. Every extra power is a capability waiting for an input path to reach it. Flags and settings that only *remove* ability (halt, no-command, and your server's anti-side-effect settings) are the exception: those are cheap insurance, not risk.

### 12. Quotas given away

Quota is a resource limit, not a welcome gift. New and unapproved players start with little or none. Build quota is earned by approved builders for approved projects. Robot/puppet creation, where your server supports it as a distinct operation, should be staff-only — a player who can mint puppets cheaply can mint work for your queue and your staff cheaply too. Exact quota costs per object type are a configuration choice; the principle is not: default low, raise deliberately, record the raise.

### 13. Robots and puppets

Following from §12: treat puppets as potential queue and spam amplifiers. Know who owns every puppet on the game, why it exists, and what it listens to. A puppet with a broad listen pattern and a powerful owner is a remote-control command line.

### 14. Too little `UNFINDABLE`

If exits and objects can be found and traced remotely, an attacker can map your game from a guest account: where exits lead, which rooms cluster together, where the staff area probably is. Make exits `UNFINDABLE` by default on your game if your server allows default exit flags to be configured (**UNVERIFIED** for the exact configuration directive on TinyMUX 2.12 — check your `mux.config` / wizhelp), and spot-check that new building does not quietly reintroduce findable exits.

### 15. Long fingers: remote information access

"Long fingers" is the original's term for being able to learn about distant objects — locations, contents, descriptions, flag state — without being there. The more remote information a default player can pull, the more reconnaissance is free. Restrict remote examination and remote location-tracing to those who need it (staff, builders working on their own objects). This is the single change the original rated as tripling or quadrupling practical security, and while the multiplier was always rhetoric, the direction is right: most attacks start with a map.

### 16. Slammability

A "slam" is making the game spend disproportionate resources — CPU, memory, disk, queue slots — by invoking something repetitious or expensive, over and over. Three families:

- **Attribute slams:** mass-writing or mass-reading attributes. Especially nasty because they hit disk and memory, not just CPU.
- **Object slams:** mass creation/destruction. Usually self-limiting because creation is slow and quota-bound — if your quotas are sane (see §12).
- **Processor slams:** a function or command chain that burns CPU and stalls the queue for everyone.

Know what your server's countermeasures are before you need them: queue limits, function invocation and recursion limits, command cost controls. And hear the original clearly on this point: **if a code package requires you to raise `FUNCTION_INVOCATION_LIMIT` or `FUNCTION_RECURSION_LIMIT` to run, that is a finding about the package, not a configuration task.** Do not raise global limits to accommodate one hungry system. Refactor the system, sandbox it, or decline it.

### 17. The staff factor

Politics is the permanent tax on a running game. It does not secure anything, it consumes the attention that would secure things, and it turns routine decisions (who gets a bit, whose code ships) into factional ones. You cannot eliminate it. You can starve it: written criteria for staff appointments and bits, written audit trails for code and discipline, and decisions recorded where other staff can read them later. Sunlight is not a softcode feature, but it is a security control.

### 18. The coder factor

The people with code access hold, in effect, all the keys. A coder can leave a back door, and no scanner run by that same coder will find it. The original's advice stands and is not cynicism: have a head coder you actually trust, treat coders well, and — the modern additions — make sure **no single coder is the only person who can read the code**. Code in a git repository that at least two trusted people can review is the structural answer to the back-door problem. A back door committed to a shared repo is a back door that has to survive review and history. See Section VI.

### 19. The problem-player factor

Call them what the original called them or something politer; every open game eventually hosts someone whose hobby is the game itself — its rules, its staff, its other players. Have the tooling ready *before* you need it at 2 a.m.: site locks, boot/disconnect procedures, guest controls, registration gates, and a written escalation ladder so the staffer on duty is executing a policy, not inventing one under pressure. Log first, act second, document third.

### 20. Perfect is not on the menu

There is no perfectly secure game, just as there is no perfect encryption in practical use — there is only "hard enough that the cost of attack exceeds anyone's motive." Your job is to move your game along that scale: no free maps, no free powers, no free second chances in the queue, no unreviewed code with a wizard's reach. Do that and you have done what this guide asks.

---

## Section II — The fun begins: evaluation, queues, and races

This section needs coding knowledge. It teaches by breaking small examples on purpose. **Do these experiments on a scratch database or a test object you own, never on live globals.**

### II.1 The list that evaluates itself

Consider a toy command that adds up a list of numbers typed by the player (dbrefs and names in this example are invented teaching examples):

```
&CMD_SUM Example Object=$sum *:@pemit %#=[setq(0,0)][iter(%0,setq(0,add(%q0,##)))]The sum is: %q0
```

Type `sum 1 2 3` and you get 6. Type something stranger — a bracketed function call, smuggled in with percent-escaping so it survives the trip — and you may discover the sum is not the only thing that got evaluated. The player's text got evaluated too, *with the object's powers*.

The mechanism, in plain terms: `iter()` substitutes each list element directly into the body it is given (the `##` substitution) and the result is evaluated. A list element is therefore not data inside `iter()`; it becomes code-shaped. Any function in that family — anything that splices untrusted text into a string that will be evaluated — has the same property.

House rules that follow:

1. **Prefer `map()` over `iter()` for untrusted lists.** `map()` calls a named attribute and passes the element as an argument (`%0` to that attribute) instead of splicing it into evaluated text. Passing registers into the mapped attribute is less pretty than `iter()`'s inline body; use `ulocal()` where your server supports it to keep register state tidy (**UNVERIFIED**: confirm `ulocal()` semantics on your TinyMUX 2.12 build with `help ulocal`).
2. **Do not reach for `secure()` / `escape()` as a general fix.** They change the data — sometimes in ways that break legitimate input, sometimes in ways that leave a gap at the edges — and a fix that mangles data to stay safe is a fix you will route around later. If you find yourself needing them around user input, the design of the command is usually the real problem.
3. **Treat `s()` and `eval()` as loaded tools.** If you cannot state, in a comment, exactly what string will be evaluated and why every part of it is trusted, do not ship the line.
4. **Side-effect functions raise the stakes.** Evaluation mischief matters most when the evaluating object can also *do* things — set attributes, move money, change flags. Keep side-effect capability off objects that handle untrusted text wherever your server lets you separate the two.

*TinyMUX 2.12 traps that bite in exactly this territory (proven, from Daemon Studios build work — see MUX-STANDARDS §7):* registers are single-character (`%qa`–`%qz`); multi-character register names silently kill a command. Plain capturing groups only in `$`-command patterns — a non-capturing group `(?:…)` silently breaks matching. After any bulk code change, audit stored attribute values for error strings that got saved as data.

### II.2 `VISUAL` turns a bug into a public bug

Take the summation object above and set it `VISUAL` so people can "learn from it." Now anyone can read the vulnerable attribute. Worse, on configurations where an attribute's function content can be invoked from outside (the classic route is calling the attribute with `u()` and crafted arguments), a readable bug is not just an embarrassment — it is an invitation with instructions attached. The fix sequence is the one the original modelled: recognise the exposure, `@set <object>=!VISUAL`, and then fix the code as if it had already been read by the wrong person — because it may have been. Then destroy test objects. Teaching copies belong de-powered, in a classroom area or in the repo, never live and powered.

### II.3 The vote that counted four times

A voting object (example) checks how many votes the enactor has used, and if any remain, triggers a helper that records the vote:

```
&CMD_VOTE Vote Object=$vote *:@switch [get(%#/votes)]=<[v(VOTEMAX)],{@trigger %!/TR_VOTEFOR=%#,%0},{@pemit %#=You have used up all your votes.}
```

One vote at a time, it behaves. Now fire the command several times in a single burst — `@fo` a batch, or `@dolist` it. Queued commands run later, in order, but the *check* in each queued copy can still pass before the *write* from the first copy lands, because the check and the write are separated by the queue and by the `@trigger`. Result in the original's demonstration: four votes recorded against a maximum of two. This is §I.4 with its sleeves rolled up.

The classic repair is a semaphore on the object:

- At startup, drain and prime the semaphore (`@drain` then `@notify` on the object itself) so exactly one execution is admitted.
- Wrap the command body in `@wait <object>={ … }` so concurrent invocations queue behind the semaphore instead of racing.
- Ensure **every** exit path from the body notifies the object again — success, failure, and error branches alike. A branch that forgets its `@notify` does not create an exploit; it creates a command that silently stops working until a wizard unsticks it, which is its own kind of incident.
- Re-prime after a server restart; a startup attribute on the object is the usual vehicle.

Two modern alternatives deserve equal billing:

- **Design the race away.** If the authoritative count is derived, at decision time, from a single record that the write path updates atomically within one queued command — check and write in the same command body, no `@trigger` gap — there is nothing to race. This is one reason the Daemon Studios house standard routes writes through a single Writer object: one write path is one place to get atomicity right.
- **Make the operation idempotent.** Give each vote (payment, grant, claim) a unique key — enactor plus ballot plus round — and make recording a second vote with the same key a no-op. Idempotency survives retries, double-clicks, reconnects, and queue weirdness that semaphores alone do not.

Whichever you choose, *test the burst case*, not just the polite one-at-a-time case. If your test plan cannot produce two invocations in the same second, it cannot find this class of bug.

### II.4 Ordering, `@force`, and deferred evaluation

Two smaller traps from the original, still current:

**Queued output is not sequential prose.** A command body that runs an `@switch` and then emits a "done" line as a separate queued command may show the player the "done" line *before* the switch's own output, because each queued command runs on its own schedule. If order matters, defer the trailing output with a zero-second wait (`@wait 0={ … }`) so it queues behind the work, or fold the output into a single `@pemit` with `ifelse()` inside the argument.

*TinyMUX 2.12 note (proven):* do not nest `@switch` inside `@switch` braces, and do not put a leading raw `[setq()]` element before a command keyword in a body. Both fail in ways that look like logic errors and are actually structure errors.

**`@force` evaluates, then enqueues.** The text you hand to `@force` is evaluated in the forcing context before the forced object runs it — which means substitutions, and semicolons hiding in substituted data, can smuggle extra commands into what gets forced. The full treatment (including the attribute-content version of this attack) is in *An Introduction to MUSH Security (2026 Update)*, §"Commands." Ian's rule is shorter: avoid `@force` in globals; where you truly need deferred execution, `@wait 0` with a braced body is usually the tool you actually wanted; and never build a forced command string out of raw player input.

### II.5 The coding posture underneath all of this

Secure code and fast code are not enemies, but when they fight, secure wins and readable comes second — because insecure code cannot be maintained, and unmaintainable code cannot be audited. Comment the *why* on every guard, lock check, and semaphore. If a line exists to stop a specific abuse, say which abuse, or the next coder will tidy it away. If you are unsure whether a construct evaluates its argument, assume it does until a test on a scratch object proves otherwise. Paranoia, in this one trade, is a professional qualification.

---

## Section III — Flags, locks, and people (not just for geeks)

Everything in this section applies to every staffer, not only coders. If a term is unfamiliar, look it up in your server's help before you touch anything — and note that flag names and semantics vary between TinyMUX, TinyMUSH, and PennMUSH more than their shared ancestry suggests.

### III.1 Decide who each space is for, then enforce it

Access control starts as a sentence, not a command: "This room is for unapproved characters," "This channel is for staff," "This object is for approved builders." Then the mechanism:

- **Unapproved / unregistered players** should not be able to teleport freely, build, or reach IC areas. The traditional mechanism is a restrictive default (historically the `FIXED` flag on new players, lifted on approval). **Flag the difference:** the exact flag name and default-player configuration are server-specific — **UNVERIFIED** for TinyMUX 2.12 defaults; check `help @config` / your configuration file and test with a real new character.
- **Movement loopholes are a system, not a single flag.** Teleport commands, the home mechanism, `STICKY` drops, linkable objects — each is a path around the others. Review them together, or do not claim the review happened.
- **Money and quota for new players:** minimal. Enough to learn the interface, not enough to build a spam engine or a mule.

On approval, grant the normal player's normal freedoms — movement, a modest quota, standard pennies/currency — deliberately, as part of the approval act, so the grant is visible in logs.

### III.2 The three flags, again, for the people who set them in-game

`JUMP_OK`, `ABODE`, `LINK_OK` (§I.1–3) are usually set by builders, not coders, in the middle of making something work. That is why they leak. House rule worth adopting on any game: these flags are set from a short, written list of approved uses, and a periodic scanner (Section IX) reports every object that has them outside that list.

### III.3 The Master Room, for non-coders

You do not need to code to protect it: an unremarkable name, no exits in, `UNFINDABLE` on the room and its contents, locks set, and a standing rule that nothing goes in there without the head coder's knowledge. If you find an exit leading somewhere you cannot identify, or a global object you can examine that you should not be able to, that is a report to make the day you find it — not a curiosity to mention next month.

### III.4 The request you must refuse

Sooner or later someone personable, helpful, and apparently senior will ask you to use your bit to power *their* object: "Just set #1053 WIZARD for me, it needs it for the new system." Run the sentence through §I.8: powering their object gives *them* your powers, permanently, silently, including after any future falling-out. The correct answers are "no," or "the head coder reviews power requests." There is no third answer that ends well. If the requester resigns in a huff over the refusal, the refusal just paid for itself.

### III.5 Exits, quietly

Most exits should be `UNFINDABLE`, so remote tracing cannot turn your exit network into a map (§I.14). If your game can set that as a default for new exits, do; if not, add it to the builder checklist — *Xanadu's Building Checklist (2026 Update)* in this set includes it — and to the scanner.

---

## Section IV — Upping the ante: make the game hard to map

Section I's flags and locks are the substance. This section is about the reconnaissance that precedes an attack, and about being honest concerning what obscurity can and cannot do.

**Obscurity is a cost-raiser, not a wall.** An unremarkable Master Room name, `UNFINDABLE` objects, and restricted remote information do not stop a determined attacker who already has a foothold. What they stop is the casual sweep: the guest account scripting `loc()` traces, the ex-player browsing for the staff area, the scanner looking for `VISUAL` globals. Most real incidents are casual sweeps that found something. Raise that cost and you prevent most incidents; keep your locks and code correct for the rest.

Practical measures:

- **Restrict remote information by default** (§I.15): remote examine, remote location, and remote description-reading are staff/build tools, not player defaults, on any server that lets you separate them.
- **Assume descriptions are public.** Anything in a `@desc` can be read and, where code is embedded, potentially invoked by a reader's client of functions. Never put secrets, staff notes, or unguarded function calls in descriptions. Staff notes belong in locked attributes on staff objects.
- **Watch the noisy signals.** Remote `@pemit` to distant players/objects, spoofing, and anonymous emits are quality-of-life features with an abuse tail. Know your server's `NOSPOOF` and related settings, set a policy, and write it into your news files so enforcement is not improvised.

*Server-difference flag:* PennMUSH, TinyMUSH, and TinyMUX expose these controls under different configuration names and defaults. Treat every directive name in this section as **UNVERIFIED** until you have found it in your own server's wizhelp/configuration documentation. The policies transfer; the spelling often does not.

---

## Section V — All-out war: active abuse, slams, and guests

Security is also what happens on the bad night. Preparation, in order:

1. **Limits left at sane values.** Function invocation/recursion limits, queue limits, and per-command cost controls at or near defaults (§I.16). If your server supports killing runaway commands or capping attribute counts per object, know whether those options are on *now*, not during the incident. (Which of these a stock TinyMUX 2.12 build exposes is configuration-specific — **UNVERIFIED**; inventory yours and write the inventory down.)
2. **Site controls ready.** Sitelock and boot procedures documented, tested by staff on a test character, and usable by the staffer on duty without waking the God player. Include the appeal path in the same document; a ban with no review route becomes a grievance with no end.
3. **The guest system is an attack surface.** A guest system that creates a fresh character per connection and reaps slowly can be turned into a character-creation flood. Prefer a small pool of reusable guest characters, rate-limit guest creation, and reap aggressively. Test the flood case on your staging copy the way you test the vote-burst case in §II.3.
4. **Evidence before counterattack.** Log connections (IP, time, account) with a retention period you have decided in advance and disclosed in your privacy policy (Section VII). If abuse crosses into real-world harassment or crime, that log — preserved, unedited — is what an ISP or a platform trust-and-safety team can act on. Do not edit logs after an incident; copy them, hash the copies if you know how, and work from the copies.
5. **Restart is a tool, not a failure.** A controlled checkpoint and restart beats an hour of fighting a slammed queue live. Know your checkpoint discipline before the night you need it. *Daemon Studios house standard:* checkpoint, don't restart from scratch, on long operations; databases are checkpointed at every tranche boundary on build games.

---

## Section VI — Managing it all: scanners, notes, and version control

None of the above stays true by itself. Flags drift, packages land, staff change. Three habits keep a secured game secured:

### VI.1 Scan the database on a schedule

Write (or adapt, Section IX) a scanner that walks the database in paced batches and reports invariant violations: `JUMP_OK`/`ABODE`/`LINK_OK` outside the approved list, `VISUAL` on staff-owned objects, powered objects with weak use-locks, findable exits, objects in the Master Room that are not in the registry. Paced batches matter — a scanner that monopolises the queue is a self-inflicted slam (§I.16). Run it after every package install, every staff change, and on a calendar reminder otherwise. File the output; a clean run is evidence, and a dirty run is a work list.

### VI.2 Keep staff-only code notes

Big systems outlive their authors' memories. Keep a staff-locked notes system — an in-game `+codehelp`-style object, a wiki, or best of all both — recording what each global does, which locks and flags are load-bearing and *why*, and where the bodies are buried: the semaphore that must be re-primed, the package with the known sharp edge, the config value nobody may raise. If a fact lives only in one coder's head, that is a security finding (§I.18).

### VI.3 Put the code in git — the 2026 habit the original could not assume

Softcode is code. Export it per-object into readable files, keep it in a git repository, and review changes like changes. This buys you: history (who changed the global, when, from what to what), review (a second pair of eyes before wizard-powered code ships), recovery (last week's known-good version, restorable), and the coder-factor mitigation of §I.18. *Daemon Studios house standard:* exports go to Vael's own folder in Billy's Drive and GitHub repositories, refreshed as work lands, with originals and adaptations distinguished in a README (MUX-STANDARDS §15). Whatever your game's equivalent is, write it down and follow it. Never commit passwords, God credentials, or player private data to the repo — code only.

Backups are the sibling habit: scheduled database checkpoints copied off the server, one copy offline or in a separate account, and a restore you have actually practised. An untested backup is a rumour.

---

## Section VII — Miscellany: the risks outside the softcode

- **User-defined functions (`@function`).** Know whose powers a UDF runs with on your server. The historical trap: a function defined on an object that others can modify, later invoked in a wizard-powered context, runs the modifier's code with borrowed reach. Prefer privileged/protected function registration where your server offers it (**UNVERIFIED**: exact `@function` privilege switches on TinyMUX 2.12 — check wizhelp), keep function-defining objects locked and non-`VISUAL`, and treat changes to them as code review events.
- **The God account.** No shared God logins. One human, one strong unique password, credentials in a password manager / secure vault, never in a document, a repo, or a chat log. God owns as little as possible and is used as rarely as possible; daily work happens on named wizard characters that can be individually audited and individually demoted. (The companion manual treats God hygiene in depth.)
- **Hosting and accounts.** The VPS/VM, the registrar, the Discord server, the git host: strong unique passwords plus two-factor authentication on every one. More games die by a phished hosting account than by an elegant softcode exploit. Keep the server OS and the MU* server itself patched on a schedule, and expose no services you do not use.
- **Transport.** Raw telnet is plaintext, passwords included. Front the game with a TLS proxy or a web client over HTTPS where you can, and tell players plainly what is and is not encrypted. The exact proxy setup is host-specific and outside this guide's scope — flagged here because "we still use telnet" is a fact to state, not a detail to hide.
- **Player data is real data.** Connection logs, registration emails, and application text are personal data. Collect the minimum, retain it for a stated period, restrict who can read it, and never sell, share, or casually browse it. A short written privacy policy, honoured in practice, is both an ethical floor and — in many jurisdictions — a legal one.
- **Community bridges.** Discord bridges, web clients, and bots are code with credentials. A bridge bot token is a password; a bridge that relays without checking channel locks re-opens §I.10 through a side door. Audit bridges like globals.

---

## Section VIII — Summary

- Be careful with `JUMP_OK`, `ABODE`, and `LINK_OK`. Locks, not hope.
- Use locks skilfully, and test them both ways with real characters.
- `UNFINDABLE` is your friend — mostly, and as a cost-raiser, not a wall.
- Name the Master Room something unremarkable; secure it as if its name were printed in the help files, because its dbref effectively is.
- Never let powered or staff-owned objects sit `VISUAL`.
- Never flag objects `WIZARD` to solve a permissions problem (PennMUSH's model differs; the principle travels).
- Check-then-act without a semaphore, an atomic write, or idempotency is asking for the burst test to fail.
- Give every object, room, and player only the powers its job needs.
- Quota is earned. Guest and puppet creation are controlled.
- Keep function and queue limits sane; refuse packages that demand you raise them.
- Scan on a schedule. Keep staff code notes. Keep the code in git. Practise your backups.
- One trusted head coder, no unreviewable code, no shared God account, 2FA on everything around the game.
- Watch the politics. Watch the reconnaissance. Be a little bit paranoid, on paper, in advance.

---

## Section IX — A scanner pattern to adapt

The original closed with a small, deliberately incomplete scanner: paced, batch-based, built from test functions so a coder could add checks. This update keeps the pattern and modernises the presentation. The code below is a **teaching sketch in fresh form — UNVERIFIED against a live TinyMUX 2.12 server.** Adapt it, test it on a scratch database, and have your head coder review it before it runs anywhere near production. Example object names and attribute names are invented for the example.

Design:

- One staff-locked scanner object in the Master Room, use-locked to staff (`=me`-style is-lock — see the companion manual on why the exact lock form matters).
- A data attribute holding the size of the database (from `@stats` or your server's equivalent) so the scan can walk dbrefs in batches of, say, 100.
- One test attribute per check (`FN_OF` = "has any of these flags," `FN_AF` = "has all of these flags," `FN_LO` = "is located in one of these places"), each emitting a one-line report to the enactor only.
- A driver that walks the batches with `@dolist` over batch numbers and calls the tests per object — paced so the scan yields the queue to the game. On TinyMUX 2.12, pace bulk work: unpaced fan-out trips runaway protection (MUX-STANDARDS §7); batch and chain with short waits rather than firing the whole database at once.

```text
@@ Scanner sketch (example only — test before use)
@create Security Scanner <example>
&DATA_NUM_OBJECTS Security Scanner=<set from @stats on your game>
&CMD_SCAN Security Scanner=$+scan *=*:@dolist [lnum(ceil(fdiv(v(DATA_NUM_OBJECTS),100)))]={@pemit %#=Scanning batch ##...; @trigger %!/TR_SCANGROUP=mul(##,100),%0,%1}
&TR_SCANGROUP Security Scanner=@dolist [lnum(100)]={@trigger %!/FN_%0=[add(%1,##)],%2}
&FN_OF Security Scanner=[ifelse(orflags(%0,%1),pemit(%#,%0 [name(%0)] [flags(%0)]))]
&FN_AF Security Scanner=[ifelse(andflags(%0,%1),pemit(%#,%0 [name(%0)] [flags(%0)]))]
&FN_LO Security Scanner=[ifelse(member(loc(%0),%1),pemit(%#,%0 [name(%0)] [flags(%0)]))]
```

Checks worth adding first, in order: staff-owned objects set `VISUAL`; objects carrying any of `JUMP_OK`/`ABODE`/`LINK_OK` not on your exception list; exits not `UNFINDABLE`; powered objects whose use-lock is empty or a bare carry-lock. Checks worth adding second: attributes on globals containing the dangerous-evaluation patterns discussed in §II (`iter(` over input, `s(`, `eval(`, unguarded `@force` built from arguments) — a text search will over-report, which is fine; a human reviews the list.

Two warnings the original gave and this update repeats verbatim in spirit: a scanner is itself powered code — lock it, keep it non-`VISUAL`, and review who can run it. And a scanner finds *patterns*, not intentions; every report line is the start of a human judgement, not the end of one.

---

## Section X — Credits

- Original guide: Ian Elliot (Ian@BrazilMUX), with revision help from Moe@ChicagoMUSH. The structure, the twenty-point overview, the worked voting/semaphore and evaluation examples, and the scanner concept are his; this update follows them deliberately.
- 2026 update: Vael, for Billy Mott (Daemon213), 2026-11-28 — fresh wording throughout, TinyMUX 2.12 orientation, and the modern operations material (git, hosting, 2FA, transport, player-data care, community bridges) added under the original's headings.
- House standards flagged in the text as "Daemon Studios house standard" are Billy's, from `~/MUX-STANDARDS.md`, and are offered as a worked example of a game's own rules — not as universal MU* law.
- Companion in this set: *An Introduction to MUSH Security (2026 Update)* — powered objects, `INHERIT`, is-locks, `@force`, and attribute injection in depth.
