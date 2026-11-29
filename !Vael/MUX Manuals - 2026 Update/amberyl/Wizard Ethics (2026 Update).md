# Wizard Ethics (2026 Update)

> **Original:** "Amberyl's Wizard Lecture," an expansion of *Amberyl's MUSH Manual* §12, "The Fundamental Laws of Wizarding," by Lydia Leong ("Amberyl"), content unmodified since 23 October 1994; based on a lecture first given on TinyKrynn, February 1992.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/!Amberyl_s MUSH Manual/Wizard Ethics.txt` (HEAD 2b0ec72).
> **This file:** 2026 update by Vael for Billy Mott (Daemon213), 2026-11-28. Fresh wording throughout. Companion to Section IV (2026 Update), which covers the *commands*; this file covers whether, when, and how you should use them.

---

## Preamble: power is a reputation

A wizard's actions are never private acts. Every use of staff power is read by players as *the game's* character, and one wizard's shortcut becomes every wizard's reputation. That asymmetry — you will forget the incident by Friday; the player will tell the story for years — is the foundation everything else in this lecture stands on. Common sense resolves most situations. What follows is for the ones where it doesn't resolve *obviously*, and for the habits that keep the obvious ones obvious.

In 2026 add one sentence to the original's foundation: **your power now extends beyond the game window** — into the Discord server, the repository, the hosting account, the logs archive. The ethics are the same in every room you hold keys to.

## 1. Privacy, and the DARK problem

Players are right to be protective of privacy, and staff conduct should treat that protectiveness as information, not paranoia.

- You are **never guaranteed invisible**. A `DARK` wizard does not appear in a room's contents or on the mortal `WHO` — and *does* appear on `@sweep`, in logs, and in the memory of anyone who checks. Act as if you will be seen, because eventually you will be, and the discovery is always worse than the presence.
- **Announce yourself.** Entering a room `DARK`, in staff capacity, the first thing you type is a greeting that makes your presence plain. Make it reflex, not judgement call: the time you forget will be the time it matters.
- **Private conversation ends the observation.** If you are present — with the room's knowledge — to arbitrate or assist, and the conversation turns private, say that you are still there, and leave if your task does not require you. Your responsibility to privacy outranks any scene, plot, or mechanics.
- **Covert observation has exactly one legitimate shape:** suspected, active harm to the game itself — database attacks, server-crash attempts, serious ongoing harassment — authorised at God/lead level, time-limited, logged, and disclosed to the *uninvolved* players present as soon as doing so does not defeat the purpose. If your game permits it for harassment investigations, the uninvolved bystanders still get told. "We were watching a suspect" explains a presence; silence manufactures a scandal.
- The modern equivalents obey the same rule: reading a channel you are not a visible member of, sitting in a Discord voice channel muted and unannounced, reviewing scene logs "just to keep up with the story." If you would not do it standing visibly in the room, do not do it from the logs.

## 2. Teleporting, arriving, and moving people

- **Never move a player without warning and acknowledgement.** A teleport mid-edit can destroy an hour of someone's writing; a teleport mid-scene can destroy more. Page, wait for the "go ahead," then move them. The exception is extraction from a broken room or an active incident — and then you explain, immediately, in the same breath as the move.
- **Never arrive uninvited in a non-public room.** `JUMP_OK` is a technical permission, not a social one; a paged request for help with code is not an invitation to materialise — the original lecture's author learned this by teleporting, helpfully, into the middle of a private adult scene, and the lesson has not expired. Ask. If entry is necessary and permission will not come, announce to the room (a remit works), pause, *then* enter.
- Public hangouts are the exception, and "public" means *clearly* public — an OOC nexus, a plaza built for traffic — not "I could technically get in."

## 3. Examine, information, and other people's work

- **Wizard sight is a tool with named purposes:** theme/consistency review where the game does that, code review on request or for cause, dispute and abuse investigation. Browsing a player's private objects for entertainment is a firing offence against trust whether or not your game's documents call it one.
- **Never show one player another player's object, code, or attributes without the owner's permission.** Never *take* code — decompiling, logging, cloning, or "just studying it" — without permission. If you want it, ask; creators on these games are famously generous to people who ask and permanently closed to people who don't.
- **Connection and identity data are the most sensitive things you hold.** Site names, IP addresses, email addresses, a player's location — in game or out — are never shared, never hinted at, never used to win an argument. People play under chosen names for reasons that are theirs: escaping someone, being safely themselves, simply preferring it. A wizard who outs a player — even "just" their in-game location against their privacy settings — has done a real-world harm with a game command.
- **Modify other people's objects as little as possible, and almost never silently.** A looping object gets halted and its owner mailed — not quietly "fixed" by your hand, however obvious the fix. Illegal or rule-breaking objects get a warning and a deadline proportionate to the owner's login habits; public placement earns the object a trip *home to its owner*, not destruction. Destruction of another's work requires their request, or a documented policy process, or an emergency — pick which one it was, and write it down.
- If you truly must change an attribute on a player object (a broken description locking a client, say), **back the old value up first** — to a backup attribute, to mail, to the job record — so the player can restore it. Your edit is a loan, not a confiscation.

## 4. Force, and the player's own hands

Never `@force` a player to speak, pose, move, or act, except where the alternative is greater harm (extracting them from a crash loop is the shape of the exception). Forcing their *objects* against their will, triggering their systems to make them "do" something, or rewriting a character's description or attributes as a joke or a humiliation are the same act in different costumes. Staff humour wars stay *among staff who have opted in*, in staff spaces. The moment a mortal is the punchline, it is not a joke; it is a demonstration of power, and everyone watching understands it as one.

## 5. Your own security is an ethical duty

- Staff characters and staff objects are **use-locked, always**. Every wizard-powered item is security-reviewed by someone competent — if that isn't you, it is a named colleague, not a hope. Wizard-owned objects are never zoned where mortals hold zone control.
- **Never hand a mortal a wizard-powered object.** If a system genuinely needs the power, the system gets `@chown`ed to a wizard or a wizard bot (on Billy's games, the domain bots under Shape 1 ownership exist precisely so power has a named, auditable owner — Daemon Studios house standard), and every administrator knows it exists. A secret wiz-toy in mortal hands is a future incident with the date left blank.
- Credentials: unique passwords, vaulted, never shared; 2FA on hosting, registrar, mail, and repository; no shared God account — `#1` is a role with a game-appropriate name and a password in the vault, used deliberately and rarely, not a group login for convenience.
- **Expensive power is also power.** Unscoped `@find`/`@search`, giant `@dolist`s, and peak-hour maintenance lag the whole community. Do heavy work off-peak, announce it, and remember that "the server felt slow all evening" is a cost players pay for staff convenience.

## 6. Walls, announcements, and being feared

`@wall` cannot be blocked, filtered, or answered in kind — which makes every wall a small act of authority. Walls are for openings, closings, emergencies, and shutdown warnings. They are not for moods, farewells on a roleplay game whose atmosphere they shatter, or "do not page me today" — a message whose subtext is a threat and whose effect is fear. If you need quiet, go `DARK`, set a page lock, and set your `@away`. **Players should never be afraid of staff on a professional level.** A game whose players flinch at a wizard's arrival has already failed at the thing the game is *for*, regardless of its code quality.

## 7. Competence, and the Master Room as an example

A wizard must actually know the game: the manual read, the wizard section understood, no command typed in anger *or* in ignorance — "I didn't know it did that" is a confession, not a defence, for a destructive command. Keep at least one administrator fluent in the server's technical side; keep backups frequent *and restore-tested* (weekly was the 1994 floor; in 2026, checkpoint discipline plus off-site copies plus a tested restore is the standard — see Section IV §12); and if the running database shows corruption, do **not** shut down cleanly and save the damage — kill the process or use the abort path, and call the person who can restore. Know your counterparts on other games; the night your server is sick is the wrong night to make those introductions.

The Master Room is where competence becomes visible: only global-command objects, minimal attributes, data elsewhere, parents carrying what children need. Every lazy attribute parked there is a tax on every command every player types. Treat its tidiness as a public promise about how the whole game is run — because players who code will read it as one.

## 8. Discipline: the graduated method, updated

The five steps survive because they are built on a true observation: most problems are people, and most people respond to being addressed like people.

1. **Polite warning** — page, name the behaviour, name the rule, assume it may be ignorance.
2. **Firm warning** — repeated, specific, with the consequence stated plainly.
3. **Restriction** — the gag-class sanction: remove the *capability being abused* (speech, building, a channel), not unrelated capabilities, and say for how long and what ends it.
4. **Boot** — disconnect, for refusal or escalation. For a frozen session, boot is a kindness; for a person, it is a sentence — know which you are doing.
5. **Password lockout** (`@newpassword`) — the reversible ban. Prefer it, always, to `@toad`/`@destroy` for any account with history: a lockout can be undone when someone cools down, apologises, or is *vindicated*; a destroyed character cannot be un-destroyed, only mourned from backup.

Exceptions skip the queue, and they are the same as in 1994: spam floods, active attacks on the server or database, and — added by thirty years of hard experience — **credible threats, doxxing, and targeted harassment in progress**. Act first, document immediately after.

Throughout: stay calm, stay polite, do not swear at players, do not take the bait that turns a conduct conversation into a referendum on *your* behaviour. Ignore insults while useful discussion continues; end the discussion cleanly when it stops being one ("Do that again and I will boot you" is a complete sentence). You are not required to be a saint, a martyr, or a therapist. You *are* required to be the most controlled person in the conversation.

**Modern additions the original could gesture at but not name:**

- **Consent violations are conduct violations.** Ignoring a scene partner's stated lines, veils, or stop is not "roleplay style"; it enters this ladder at a rung proportionate to its seriousness, and staff adjudicate from logs, not from who is better liked.
- **Pattern beats incident.** Log every significant conflict; note problem accounts with the staff-only flags/comments your server provides; mail the summary to the staff record *the same day*. Records protect everyone: the player from invented history, you from invented quotes, the next wizard from starting blind.
- **Recuse yourself.** If you have personal history with a player, hand the case to another administrator *before* it becomes a case about you. A wizard who cannot be impartial in a matter must not be the wizard *of* that matter — and saying so is strength, not abdication.
- **Off-game conduct in game spaces.** Your Discord moderation, repository decisions, and community-server bans are wizarding. Apply the same ladder, the same records, the same calm.

## 9. State of the wizard

Never administer while intoxicated, impaired, or too exhausted to read a dbref twice — and if you see a colleague doing so, boot them, accept their morning annoyance, and be right. Never act out of anger: if you feel the surge, stand up, get water, hand the situation to another admin or let it wait the ten minutes almost everything can wait. Log off when logging off is the competent act. The original's closing advice is the whole lecture in miniature:

**Use common sense. Stay calm. Stay impartial. When all else fails, log off — the game will keep, and so will your judgement.**

These guidelines do not exist to make wizarding harder. They exist so that when — not if — you are accused of abusing power, your record makes the accusation answerable. Players generalise from single incidents; every careful act is a deposit against the day a careless one is all anyone remembers. Spend accordingly.

— *End of Wizard Ethics (2026 Update). Lecture lineage: TinyKrynn, February 1992 → Amberyl's Wizard Lecture, 1994 → this update, 2026.*
