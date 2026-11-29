# Amberyl's MUSH Manual — Section IV: Wizard's Supplement (2026 Update)

> **Original:** *Amberyl's MUSH Manual*, Version 2.008, Section IV — "A Guide for Administrators / Wizard's supplement," by Lydia Leong ("Amberyl"), © 1993–1995, last revised 22 May 1995. Written primarily with the PennMUSH 1.50 wizard in mind.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/!Amberyl_s MUSH Manual/Section IV - Wizard_s Supplement.txt` (HEAD 2b0ec72).
> **This file:** 2026 update by Vael for Billy Mott (Daemon213), 2026-11-28. Fresh wording throughout. Target server: **TinyMUX 2.12 first**; PennMUSH differences flagged; unconfirmed syntax marked **UNVERIFIED**.

---

## Contents

8. Owning and seeing everything — privileges, attribute and object ownership, the queue, the database, privacy
9. Wizard commands — staff channels, walls and MOTDs, logins, player administration, dumps and shutdowns
10. Database control — quotas, money, consistency
11. Zones — shared control without shared accounts
12. Modern operations (new in 2026) — hosting, git, backups, verification
13. The Fundamental Laws of Wizarding — summary (the full treatment is the companion *Wizard Ethics* file)

> A note on scope: this section teaches *administration*. The ethics of administration — when power should and should not be used — has its own file in this set, as it did in the original. Read both. Technique without ethics is how games die with their databases intact.

---

## 8. Owning and seeing everything

### 8.1 Privileges, royalty, and powers

A wizard controls effectively everything except God (`#1`): examine by dbref, read any attribute that is not a server-internal secret (passwords are never readable — a lost password is *replaced*, never retrieved), teleport, locate, and bypass most mortal restrictions. Extended wizard `WHO` shows connection metadata mortals never see; wizard `lwho()`-family functions expose the full connected list (**UNVERIFIED** in exact form per dialect — the capability is standard, the spelling is help's business).

Two delegations soften the wizard/mortal cliff, and both survive into modern servers in some form:

- **Royalty** — examine-and-go privileges without modification rights: the auditor, the trusted builder, the staff-alumnus tier.
- **Powers** — granular grants (teleport, examine, boot, and kin) assignable per object/player, PennMUSH's great contribution to the model and present in TinyMUX's own privilege system in its dialect (**UNVERIFIED**: grant-by-grant correspondence between Penn `@power` and TinyMUX 2.12 mechanisms — check `@list powers` / help on your install).

Rules for either: grant the *least* privilege that does the job, grant it to a *named role* (on Billy's games, to the wizard bot players that own each domain — Code-BC, Grid-BC, CharGen-BC and their siblings, under Shape 1 ownership; Daemon Studios house standard), review grants on a schedule, and revoke without ceremony when a role ends. A power left behind by a departed staffer is an unlocked door with a nostalgic justification.

**2026 addition — the accounts behind the accounts.** Wizard privilege is only as strong as the credentials around it: unique strong passwords for every staff character (never shared, never the God password reused), passwords and bot credentials held in a vault or protected files — never in briefs, findings, or chat (house standard) — and 2FA on the hosting account, the domain registrar, the email account that can reset everything else, and the code repository. Audit *those* logins with the same seriousness as the wizard list.

### 8.2 Attribute ownership: `@atrchown`, `@atrlock`, `@lock <obj>/<attr>`

Attributes have their own owners and locks, independent of their object. The last modifier owns an attribute; a *locked* attribute can be changed only by its owner (a wizard can unlock, then act — and should log having done so). Modern command spellings unify this under `@lock <object>/<attribute>`, `@unlock …`, and `@chown <object>/<attribute>=<player>`, with `@atrchown`/`@atrlock` as the Penn-flavoured forms (**UNVERIFIED** which spellings a given 2.12 build enables — verify once, write it in your game's staff help, and use that spelling consistently).

Why staff care: attribute locks are how a *system* protects its state on a shared object — the Writer's ledger attributes, a character's approved sheet data — and how you discover, mid-incident, that the attribute you cannot edit is locked to a staffer who left in March. Examine shows attribute owners and lock marks; read them before concluding code is broken.

### 8.3 Object ownership: `@chown` and `@chownall`

Wizard `@chown <object>=<player>` transfers any object (no `*` before the player name). `@chownall` transfers *everything a player owns* — treat it as a database migration, not a command: consent of both parties, in writing, announced to God/staff lead, done at a quiet hour, verified afterward with `@search`. It is difficult to reverse and unforgiving of a mistyped name.

**TinyMUX 2.12 trap, again, because this is where it bites staff:** `@chown` sets HALTED and strips INHERIT. Every chown — manual or mass — is a three-step unit: chown → clear HALTED → restore INHERIT where the object needs it (house standard). A tranche of "mysteriously dead" objects after an ownership pass is this trap, every time. Also verify the database's structure/attribute files are a matched, current pair after any unclean shutdown before restarting and building further — a skewed pair boots fine and lies quietly (hard lesson from Billy's own servers).

### 8.4 The queue from above

Wizards read the whole queue (`@ps` with a player argument or the all form — spelling per dialect) and wield the global halt (`@halt/all` in the TinyMUX lineage; `@allhalt` in Penn's). Global halt is an *incident command*: it stops clocks, vendors, NPCs, and every timed scene prop on the game. Use it when a runaway threatens the server, then **retrigger what must run continuously** and note the incident. If you find yourself halting weekly, the problem is a system that needs a semaphore, a batching fix (§III), or retirement — not a queue that needs a firmer hand.

### 8.5 The database from above: `@entrances`, `@find`, `@search`, `@stats`

- `@search` is the staff workhorse: class-, type-, name-, flag-, and owner-scoped, and *scoped is the operative word*. An unscoped wizard `@find` enumerates effectively the whole database — slow, spammy, and occasionally a privacy event in its own output. Search narrow, widen reluctantly.
- `@stats <player>` audits a player's footprint (quota discussions start here); database-wide `@stats` belongs in scheduled maintenance, not peak hours.
- `@entrances` on any room exposes the link topology — who homes there, what drops there, which exits land there. It is the first command of any "this room behaves strangely" investigation and of any pre-deletion check: **never destroy a room until `@entrances` says what will dangle.**

### 8.6 Security and privacy — the staff edition

Everything in §III.6.5 applies to code; this is the human layer:

- **There is no private data from a wizard's chair.** You *can* read anything; therefore the game's policy must say when you *may*: code review, dispute evidence, abuse investigation — named purposes, logged access. "I was curious" is a resignation letter written slowly.
- **DARK is not invisibility.** Dark wizards still appear on `@sweep`, still act in logs, and still owe the room an announcement when they arrive in staff capacity. The legitimate uses of DARK are narrow: not being pestered while working, and observing a *suspected server-threatening* abuse in progress. Spying on private roleplay is not on the list (full treatment: Wizard Ethics).
- **Check before you arrive.** Look up a player's location, ask by page, and accept "not now" — being paged is not an invitation to materialise. Never teleport a player without consent except to extract them from a broken room or an active incident, and say what you did and why, immediately.
- **Your own objects are attack surface.** A wizard's `INHERIT` object with a broad listener is a remote-control for a wizard account (§III). Staff objects get the strictest locks on the game, not the loosest.
- **Idle-dark and timeouts** exist so an abandoned wizard terminal is not an open throne. Set your `@timeout` honestly; a hijacked idle wizard session is a foreseeable accident, and foreseeable accidents are policy failures.

### 8.7 The Master Room and command processing

Global `$`-commands live on objects in the **Master Room** (`#2` on Billy's foundation: `#1` God — game-named — `#2` Master Room, `#3` Daemon; house standard) and are consulted *last* in command resolution, after exits, built-ins, local objects, and zones. Two consequences shape all global design:

1. **Cost.** Every unmatched input is tested against every global command pattern. Keep Master Room objects few, their non-command attributes minimal (data belongs on parents or a data object — `NO_COMMAND` flags help, absence helps more), and patterns tight. A bloated Master Room taxes *every keystroke every player makes*.
2. **Precedence.** A local or zone command shadows a global of the same name — a feature for area-specific overrides, a bug farm when accidental. When a global "stops working" in exactly one area, look for the shadow before rewriting the global.

House standard, stated once for the whole manual: one system = one global object in the Master Room, with a header, a tag, a registry entry, its help on the object, INHERIT and SAFE set, never WIZARD-flagged. If a proposed global cannot name its object, it is not designed yet.

---

## 9. Wizard-specific commands

Exact spellings below follow the TinyMUX lineage; Penn equivalents are noted where the original drew the contrast. When a spelling matters, `help` on your server outranks this page.

### 9.1 Talking to staff: wizard walls

`@wizwall` / `@wall/wizard` (say), its pose and emit forms, broadcast to connected wizards only; Penn's royalty-inclusive variant (`@rwall`-family) adds the royalty tier under an "Admin:" prefix. Use the wizwall for *operational* chatter — "dumping in five," "that loop is mine, halting it" — and keep *decisions* in mail/jobs where they persist. A decision made only on the wizwall was made in a room with no minutes.

### 9.2 Messages to everyone: `@wall`, MOTDs

- `@wall <message>` reaches every connected player and cannot be blocked; reserve it for openings, closings, emergencies, and scheduled-event calls. A game that walls daily teaches players to ignore walls.
- MOTD family: the connect message (`@motd`), the wizard connect message (`@motd/wizard`-style), the down message shown when logins are disabled, and `@listmotd` to review them. Keep the MOTD *current* — version, status, where to get help — and keep the ASCII-art connect screen (house standard: game-specific, ~78 columns, plain-text safe, colour never load-bearing, verified by actually connecting) as the game's front door, not the stock server screen.

### 9.3 Locking the doors: logins off

Disable logins (`@disable logins` in the TinyMUX lineage; `@login` toggling in Penn's) for maintenance windows and active incidents, set the down/reject message to say *why and until when*, and — the step everyone forgets — **re-enable them and verify with a mortal test login** before announcing the game back. More games have "been down" an extra day to a forgotten login flag than to any crash.

### 9.4 Dealing with players: the sharp tools

- `@pcreate <name>=<password>` — staff-created characters (registration-mode games). Never create a character *for* someone with a password you both keep; hand over and require a change.
- `@newpassword <player>=<password>` — the recovery and lockout tool. Recovery: with the player's verified request, set it, tell them, and have them change it immediately to something you do not know. Lockout: it is the *reversible* ban — prefer it to destruction (see §13 and Wizard Ethics), and mail the staff record the same hour.
- `@boot` — disconnect now; `@boot/port` (with the descriptor from `SESSION`/wizard WHO) kills one frozen session, the kind use players request by name. `@boot/quiet` exists; a silent boot of a *person* (as opposed to a dead session) is a statement — make it deliberately or not at all.
- `@toad` / `@destroy` on a player — the end of an account: objects chowned to the acting wizard, character gone. On modern games this is a God-level, policy-level decision with data-retention consequences (what happens to their rooms in other people's areas? their mail? their scenes in logs?) — answer those questions in policy *before* the first time you need the command. Verify the dbref. Then verify it again. There is no undo; there is only the backup you are about to be grateful for.
- `slay`-type instant kills are puzzle machinery, not discipline.

### 9.5 Dumps and shutdowns

- `@dump` checkpoints the database to disk. On TinyMUX's disk-based storage, routine dumps are cheap insurance; still announce heavy maintenance dumps on the wizwall so two staff do not stack operations.
- `@shutdown` dumps, announces, disconnects everyone, and stops the server — only by someone who can *restart* it, with a restart plan and a time announced to players in advance whenever it is not an emergency.
- **Corruption rule (unchanged since 1995, still the most valuable paragraph in this section):** if the database is damaged, a normal shutdown *saves the damage*. Use the abort form (`@shutdown/abort`) or kill the process from the host, preserve the core/dump for diagnosis, and restore from the last known-good checkpoint. This is why backups are plural and tested (§12).

---

## 10. Database control

### 10.1 Quotas

Where quotas are enabled, `@quota`/`@squota` (per player) and `@allquota` (everyone) report and set object allowances — remembering the historical arithmetic: a set limit is interpreted against objects already owned, so read the report before and after. In 2026 quota is less about disk than about *stewardship*: a soft cap that starts a conversation ("what are the 400 objects?") before bloat becomes a grid problem. Pair caps with amnesty/cleanup events and a painless `@destroy`-your-scratch norm, not with surprise enforcement.

### 10.2 Money

Wizard money powers (`give` with wizard funds, negative gives, `@poor` to reset everyone's balance) belong to the era when server currency bought building. Where currency is now in-fiction and coded (Billy's games: tracked balances, integer units, ledger-derived, no code path that silently deletes a balance — house standard), staff do **not** adjust it with raw wizard gives: they use the system's own audited commands, so the ledger stays true. `@poor`-class global resets are museum pieces; if your game still has one enabled, disable it before someone's curiosity becomes an economic incident.

### 10.3 Consistency checking and repair

`@dbck` runs internal consistency checks and recycles dead objects; `@purge` handles the destroyed-object list (and runs inside `@dbck`). Paranoid dump modes exist on the Penn lineage for writing a *clean* copy out of a sick live database (**UNVERIFIED** as a TinyMUX 2.12 spelling — know your own server's equivalent *before* the emergency). The in-game surgical tools (`@cut`, `@fixdb`-family) rewrite object chain pointers directly: they can rescue a database and they can loop it into a hang with equal ease. Rules: God or designated database staff only; checkpoint first; one change, one verification; never during player hours. The modern first resort is usually not surgery at all — it is *restore the last good checkpoint and replay the small loss*, which is a backup-policy decision made in §12, not a heroics decision made at 2 a.m.

---

## 11. Zones

Zones are how a game shares control without sharing accounts — the middle tier between "mine" and "a wizard did it."

- **Object zones (ZMO):** objects `@chzone`d to a Zone Master Object are controlled by anyone passing the ZMO's enter lock — examine, modify, set flags — with ownership acts (`@chown`, `@destroy`) reserved to the true owner, and players never controlled via a zone. A project team (a city's builders, a faction's coders) shares a zone; a wizard `@chzone`s a *player* so their new builds are born into it. Never zone a wizard's objects into a mortal-shared zone: zone control over an `INHERIT` wizard object is a privilege-escalation kit (§III).
- **Parent-room zones:** the zone master is a room; its exits and the `$`-commands of objects inside it become *local globals* for zoned rooms — a district with its own weather voice, transit commands, or dialect. Richer and heavier than object zones; choose per need, and remember local commands shadow Master Room globals (§8.7).
- **Zone-wide emit** (`@zemit`-family) announces to every room in a zone — the space station's intercom. Expensive; use for events, not chatter (**UNVERIFIED** exact cost/spelling on 2.12).
- **ZoneMaster players** invert the model: objects are *owned* by a dedicated builder character whose enter lock defines the controllers — tidy quotas, uniform ownership, no inherited-command side effects. Billy's foundation generalises this idea: domain bot players (Grid-BC owns the grid, CharGen-BC owns CharGen) *are* ZoneMaster thinking applied to the whole game's organisation (house standard, Shape 1).
- **Local wizards** via zones — a zone controller with near-wizard reach over one self-contained area — remain possible and remain, as in 1995, a governance decision disguised as a technical one. Amberyl's recommendation survives: only for very large, genuinely compartmentalised games, and only with the accountability written down. A local wizard with no records is a wizard-shaped hole in your policy.

> **Platform note:** zone mechanics are among the least portable parts of the family — Penn zones, TinyMUSH 2.2 zones, and TinyMUX 2.12's implementation differ in commands and edge semantics. Treat this chapter as the *concepts*; take spellings from your server's `help @chzone` and test control behaviour with two mortal characters before zoning anything real. **UNVERIFIED** for verbatim 2.12 command syntax throughout this chapter.

---

## 12. Modern operations (new in 2026)

The original's Section IV assumed a server someone else ran, on a machine down the hall. In 2026 the wizard *is* the operations team:

- **Hosting.** A small VPS/VM is the norm. Know your restart path (service manager/auto-restart), your port, your resource ceiling, and what else shares the box. Never run two games' live databases in a way that lets a broad process kill take both — kill by exact PID, one server at a time (a scar Billy's own VM carries; treat it as law).
- **Version control for softcode.** Decompile/export per object into readable files; commit to git (Billy's repository, in Vael's folder for Vael's code — house standard §15 pattern); tag releases at tranche boundaries. Git gives you diffs when a system "suddenly" breaks, blame when a dbref crept in, and a second backup of everything except player data.
- **Backups and checkpoints.** Checkpoint at every tranche boundary; keep rotating off-box copies; *test a restore* on a scratch port at least once per major phase — an untested backup is a hypothesis. After any unclean death, verify structure/attribute file pairing before building (§8.3).
- **Front ends and transport.** Offer a TLS-wrapped connection or HTTPS web client where you can; publish the plain port honestly as plaintext where you cannot. Put connection instructions, the connect screen, and client recommendations where a new player finds them in one click from the game's community page.
- **Community infrastructure.** Discord/forum bridges, scene-log schedulers, and wikis are part of the game's surface: moderate them under the same policies, keep IC secrets out of OOC plumbing, and never let the bridge account hold more game privilege than a puppet needs.
- **Player data care.** Connection metadata, email addresses from registration, logs, and staff notes are personal data. Collect little, retain on a schedule, share never, and answer "what do you hold about me?" from policy, not improvisation. GDPR-style duties may literally apply depending on your players; the ethical floor applies regardless of jurisdiction.
- **Verification gate (house standard).** No tranche is "done" on a claim: proof characters built through CharGen itself, a non-wizard fresh-character pass, exits walked both ways, every room described, help present for every command, channel locks tested both ways, connect screen viewed on a real connection, regression re-run, database checkpointed. Staff sign the findings file, not the group chat.
- **Incident habit.** Findings and incident notes are written *incrementally, as the work goes*, so a stalled pass or a crashed session still leaves its record on disk. Installed ≠ exercised ≠ proven — reports say which.

---

## 13. The Fundamental Laws of Wizarding — summary

The full lecture is the companion **Wizard Ethics** file; the pocket version:

1. **Never `@force` a player** to speak, pose, or act. Duplicate the effect yourself if an effect is truly needed.
2. **Ask before arriving; ask before moving anyone.** A page is not an invitation; `JUMP_OK` is not consent.
3. **Do not wander DARK.** Announce staff presence; spy only on suspected server-threatening abuse, and log that you did.
4. **Do not read private things without a named reason**, and never lift a player's code without permission — wizard access is not authorship.
5. **Graduate discipline:** polite warning → firm warning → restriction (gag-class) → boot → password lockout; destructive steps are God's, documented, and reversible where possible. Spammers and active database attacks skip the queue.
6. **Know the sharp commands' blast radius before touching them** — global halt, `@chownall`, `@dump`, login toggles, `@shutdown` (and its abort form), consistency surgery. §9–§10 of this section is the checklist; Wizard Ethics is the conscience.
7. **Never wiz impaired, exhausted, or angry.** Judgement *is* the job; a mistyped dbref at the wrong hour is a database event.
8. **Use common sense, in writing.** If a decision would look bad read aloud from the log, it is bad. Make the log entry you'd be proud to read aloud.

— *End of Section IV (2026 Update). Companion file: Wizard Ethics (2026 Update).*
