# Introduction to MUSH — 2026 Update

> **Credit block**
> - Original: *Introduction to MUSH*
> - Original author: Noltar (Ervin Hearn III), Theme and Code Wizard of KorongilMUSH
> - Source: Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/Introduction to MUSH.txt`
> - 2026 update by Vael for Billy Mott (Daemon213)
> - Date: 2026-11-28
> - This is a new manual in fresh wording on the same topic and scope. It is not a reprint of the original. Short command syntax and help-style examples are shown for teaching; the prose is new.
> - Platform: TinyMUX 2.12 first. Where PennMUSH or TinyMUSH differ, the difference is flagged. Anything not verified against a running TinyMUX 2.12 server is flagged **UNVERIFIED**.

---

## What this is

If someone has just handed you an address and a port number and said "you should try this game," this is the file you wanted first.

The original version of this introduction was written when a MUSH might have twenty to a hundred people online at once, when the way in was a telnet client and good intentions, and when most newcomers arrived knowing nobody. The games are smaller now, and the way in is easier. Almost everything else the original said is still true, because the thing itself has not changed: a MUSH is a shared, written world that exists only while people are in it, telling a story together in real time.

This update keeps the original's shape — what a MUSH is, roleplaying, building, coding, and a conclusion — and brings each part up to date: how you actually connect in 2026, how communities actually organise play now, and what a new player is honestly walking into.

## Section I — What is a MUSH?

MUSH stands for **Multi-User Shared Hallucination**, one of the friendlier acronyms in a family full of them: MUD, MUX, MOO, MUCK, and their cousins. All of them are text-based online worlds. Many people connect at the same time, move through described rooms, talk to each other in character, and change the world a little by being in it.

Three things separate a MUSH from its neighbours, and from most other kinds of online play:

1. **It is written.** There is no rendered graphics world. A room is a paragraph. A character is a description, a voice, a way of posing actions. The picture is built in your head from other people's sentences, which is why good MUSH writing stays with you the way a good novel does — because, mechanically, it *is* one, written live by a roomful of co-authors.
2. **It is persistent and social.** The world stays up between sessions. Your character has a home, possessions, a reputation, unfinished conversations. Other characters remember what yours did last month.
3. **Roleplay is the point.** Combat systems, coded economies, and puzzles exist on many games, but on a MUSH they are scaffolding. The building is people portraying characters, together, in a setting they share.

**The servers.** The original focused on PennMUSH and noted that TinyMUSH and TinyMUX were close enough for its lessons to travel. That family resemblance is real — commands, attributes, and softcode concepts overlap heavily — but the dialects have had thirty more years to drift. This update is written for **TinyMUX 2.12** first. Where a command or concept differs on PennMUSH (which has its own active life and its own idioms, including a different power system and some different function names), the text flags it rather than pretending otherwise. If you land on a PennMUSH game, expect this introduction to be right in spirit and occasionally wrong in spelling; the game's own `help` is always the final authority. Anything here you cannot confirm in your game's help files is **UNVERIFIED** for your game.

**The settings.** Games take their themes from books, films, television, games-within-games, and original worlds their staff invented whole. The original named Tolkien, Star Wars, Star Trek, and Dragonlance; a modern list adds superhero universes, urban fantasy, historical settings, horror, science fiction both licensed and home-grown, and small original worlds that could never exist anywhere else. Some games are faithful to a canon down to the street names. Some are a single city block and twelve people's shared obsession. Both are legitimate. The theme tells you what kind of stories the game wants; read its theme files before you build a character who will not fit them.

**The people who run it.** The staff of a MUSH are traditionally called **wizards** — not because of the pointy hat (whatever the theme says) but because the wizard flag is the server's name for full administrative power. Below them, most games have layers: administrators, storytellers or GMs, builders, coders, and helpers whose whole job is newcomers like you. Staff are volunteers, players themselves, and the reason the lights are on. Treat their time as the scarce resource it is.

**How you connect, in 2026.** You will be given a host and port (or a web link). Your main choices:

- **A dedicated MU* client** — Mudlet, BeipMU, MUSHclient, TinTin++, and others. These give you triggers, aliases, a separate input window so a flood of poses never eats the sentence you are typing, logging, and multiple worlds side by side. If you play more than twice, install one. Mudlet and TinTin++ are cross-platform; BeipMU and MUSHclient are Windows-centred. (**UNVERIFIED** as to any one client's current feature set — clients change faster than manuals; check the client's own site.)
- **A web client** in your browser — zero install, fine for a first look, usually fewer features. Many games offer one on their website.
- **A mobile client** on your phone or tablet — entirely workable for social scenes and checking mail; heroic for long poses. A hardware keyboard helps more than any app choice.
- **Raw telnet** still works almost everywhere, and almost nowhere is it the best option. It is also, on most games, unencrypted — your password crosses the internet as plain text. Where a game offers a TLS-wrapped port or a web client over HTTPS, prefer it, and use a password for the game that you use nowhere else.

Modern clients add three things the original's readers did without, all worth knowing on day one: **UTF-8** text, so names and descriptions can carry accents and non-Latin scripts properly; **colour** — ANSI and 256-colour — which most games use lightly and some use as a language of its own (learn your client's way to dim or disable it if it tires your eyes); and **accessibility support** — if you use a screen reader, say so to staff early. Many games maintain low-colour, low-spam, screen-reader-friendly settings or channels, and every decent staff team would rather configure them with you than have you struggle silently. Pueblo/MXP-style clickable links exist on some servers and clients; they are an enhancement, never a requirement, and a well-run game remains fully playable in plain text.

**How big is it, really?** Smaller than the original's heyday, and this update will not pretend otherwise. A healthy game today might see five to thirty people at peak, not a hundred. That changes the texture, mostly for the better: staff know the players, stories are personal, a new character is an event rather than a statistic. It also changes the etiquette of *finding* play — see Section II.4 — because in a small world, play is scheduled and sought, not stumbled into.

## Section II — Roleplaying

Roleplaying (RP) is the lifeblood, as the original put it, and the definition has not moved: you portray a character — their actions, speech, and reactions — inside situations that arise with other people's characters, and the scene that results belongs to everyone in it.

### II.1 The actor's bargain

You are not your character, and your character is not you. That sentence does more work than any other in this manual. It means:

- Your character knows only what *they* could know. What you learned in an out-of-character chat, read in a log someone shared, or saw while passing through a room on another character is not your character's knowledge. Using it anyway is called **metagaming**, and it is the fastest way to lose a room's trust.
- Your character's feelings about another character are not your feelings about their player, in either direction. A villain is a gift from a player who showed up to give your story an obstacle. Thank them afterwards, out of character.
- What happens to your character happens in a story. It can sting — good stories do — but it is not an injury to you, and staff will treat the difference seriously in both directions: they will protect you from a player who blurs it, and they will ask you not to blur it yourself.

### II.2 IC and OOC: the two channels of everything

Every MUSH maintains two worlds at once:

- **IC (In Character):** the fiction. Poses, says, scenes, consequences.
- **OOC (Out Of Character):** the people. Scheduling, clarifications, jokes, real life, the occasional necessary apology.

Games give you separate machinery for each — OOC rooms and lounges, channels, page (private messages), @mail, and an OOC pose convention (often a command or a bracketed aside) for brief clarifications inside a scene. The discipline the original insisted on still applies, undiluted: **keep OOC knowledge out of IC action, and keep IC conflict out of OOC relationships.** When in doubt about which world a remark belongs to, it belongs to OOC, said plainly and kindly.

New players find the separation the hardest skill in the hobby, ahead of any command syntax. Everyone senior to you found it hard too. You will get it wrong; the correct move is to acknowledge it in OOC, retcon gracefully if the room agrees, and carry on. Nobody worth playing with keeps a ledger of a newcomer's first-month mistakes.

### II.3 Poses: the craft in one section

A **pose** is your character's action in the scene, written in prose, usually third person, usually past or present tense by the game's house style. Everything else is commentary; these are the rules that have survived every era of the hobby:

1. **Pose actions, not outcomes for other people.** Write what your character *does* — swings, reaches, says, attempts. Never write another character's reaction, success, injury, or feelings. "Mara swings the wrench at the hatch" is a pose. "Mara's wrench knocks Joss flat" is a theft: Joss's player owns Joss's fall. This was the original's final, emphatic point about RP quality, and it remains the one rule with no exceptions and no eras.
2. **Detail is welcome; length is a choice, not a virtue.** The old argument — long literary poses versus short crisp ones — was never settled because it is not a real argument. A long pose earns its length when the detail gives other players something to react to: the room, the weather, the telling small action. A short pose is a kindness in a fast scene with five people waiting. Match the room you are in. If everyone is posing paragraphs, a one-liner reads as absence; if everyone is trading quick lines, a page reads as a roadblock.
3. **Give hooks.** End poses with something playable: a question, an offered object, an obvious opening. Scenes die of politeness — two characters describing the furniture at each other — more often than of conflict.
4. **Spell and punctuate as well as you reasonably can, then stop worrying.** Your client has a spellchecker; use it. Beyond that, clarity beats polish, and a warm, clear, imperfect pose beats a flawless one that took twenty minutes while the scene moved on without you.
5. **Respect the order, loosely.** Most scenes settle into a rough pose rotation. If you will be slow — real life calls — say so in OOC rather than letting four people stare at a silent room. If you return to a wall of poses, read them; they were written for you.

Commands you will meet in your first scene (TinyMUX spellings; your game's `help` confirms each):

```text
say <text>            Speak aloud in the room. Often shortened to:  "<text>
:<pose>               Pose an action:  :waves at the newcomer.
;<pose, no space>     Possessive pose, for tight phrasing.
page <player>=<text>  Private OOC message to one player, anywhere on the game.
@mail                 The game's internal mail. Slower, longer, kept.
+who / +where         Who is online, and (on many games) where scenes are. (Game-specific globals — UNVERIFIED for your game until help says so.)
```

### II.4 Finding play in a small world

The practical difference between the original's era and now: you will rarely log in to find a scene already running in a public room. Modern games run on arrangement. The working tools are:

- **Channels and Discord.** Most games have an OOC channel in-game and a community Discord beside it, where "looking for a scene, European evenings, my character is X" is a normal, welcomed post. The bridge between them, if the game has one, is a convenience — the community is the point.
- **`+scene` and scheduling tools.** Many games code scene scheduling: propose a time, let players sign up, log the scene afterwards for those who missed it or for continuity. (*Daemon Studios house standard — not universal law:* scenes are a first-class coded system, with scheduling and logging, because in a small game the log *is* the shared memory; see MUX-STANDARDS §10.)
- **Events and storyteller hours.** Staff-run plots keep a cadence — a market day, a court night, a mission. Show up to these first. They are designed to absorb newcomers, and they introduce your character to the cast in one evening.
- **Asking.** Page a player whose character yours would plausibly meet and ask, in OOC, whether they would like a scene this week. This feels forward. It is, in fact, the entire hobby. Everyone you see playing was once the person who had to ask first.

### II.5 Consent and safety tools — the genuinely new chapter

The original did not have this section. A 2026 introduction must.

Modern RP communities treat consent as infrastructure, not as a mood:

- **Lines and veils** (borrowed from tabletop practice): *lines* are topics that do not appear in your play at all; *veils* are topics that may exist but happen off-screen. Many games let you record them in your character's public profile (`+finger` or equivalent) so partners can respect them without an interview.
- **The right to fade.** Any player can end or fade out of any scene, at any time, without arguing the point in the moment. A reason can be offered later, or not. This right is absolute in every community worth joining, and staff enforce it as such.
- **OOC check-ins are normal.** A brief OOC aside — "this scene is heading toward X, still good?" — is craft, not weakness. Dark themes are common in many settings; the consent tools are what make them playable rather than merely risky.
- **IC consequences are negotiated at the extremes.** Routine outcomes follow the game's systems and the scene's logic. Permanent changes to your character — death, maiming, ruin — are, on most modern games, either governed by explicit coded rules you agreed to at approval, or discussed in OOC first. Know which game you are on; its policy files will say.

If a game sneers at any of the above, the introduction's advice is simple: it is telling you what it is. Believe it, and find another game. There are enough.

## Section III — Building

After roleplay, building is the skill that makes a MUSH a place rather than a chat room with lore. Every room you stand in, every object you pick up, was made by someone with the same commands available to you.

**What building is.** Using commands to create rooms, exits, and objects, and to write their descriptions and behaviour: `@dig` a room, `@open` an exit, `@create` a thing, `@desc`ribe all of them. (Javin's *Mini MUSH Tutorial (2026 Update)*, in this same set of standalone manuals, walks through exactly these commands as a hands-on first lesson; this section is the overview, that one is the workbench.)

**Who may build.** It varies by game, exactly as the original said. Some games let any approved player build within a quota; some reserve grid building to staff and let players build homes and personal spaces; some run a building-approval process for anything that joins the public grid. **Quota** — a limit on how many objects you may own — is the usual brake, and it exists because databases are finite and abandoned building is forever. Your game's policy files say which model you are on.

**The modern shape of good building** (expanded, as a full checklist, in *Xanadu's Building Checklist (2026 Update)* in this set):

- Every room described, in prose that tells a visitor what the place is, what it feels like, and what can be done there. An undescribed room is not a blank canvas; it is a broken promise.
- Exits that behave the way travellers expect — messages on departure and arrival, return paths that make geographic sense, aliases for the names people will actually type.
- Objects that earn their existence by being usable, examinable, or beautiful — not furniture duplicated from the room description into dead things nobody can touch.
- On games that support it, descriptions that live a little: time of day and season woven into the grid by the game's coded time system, so a street at dawn in October is not the same paragraph as the same street at midnight in July. (*Daemon Studios house standard:* dynamic descriptions — time-of-day and seasonal variants driven by the coded time/season system, with a base description as fallback — are required on IC rooms; OOC rooms may be static. MUX-STANDARDS §9.)

**When to start.** Not on day one, for most people — learn the game's commands, theme, and building conventions first, and read its building policy before your first `@dig`. But do not file building under "advanced" and never return. Making one good room teaches you more about how the world fits together than a month of walking through other people's.

## Section IV — Coding

Most players never code, and no honest introduction pretends otherwise. This section exists so you know what coding *is*, what it can do for you at the small end, and where the door is if it catches your interest.

**Softcode** is the programming language built into the server itself — commands and functions that live on objects, in attributes, and run inside the game. (The **hardcode** is the server program itself, written in C; you will almost certainly never touch it, and neither will most wizards.) Softcode's reach is startling: the global commands that define a game's character generation, combat, economy, mail, boards, and scene systems are, on most games, softcode all the way down.

At the small end, softcode is a quality-of-life tool any player can use:

- A personal alias that expands your character's long ritual greeting into one word.
- A room parent or a piece of clothing that answers a command.
- A puppet or a prop that reacts when spoken to.

At the large end it is the game's engineering, with an engineering culture to match — on a well-run modern game, global code is written to a standard, kept in version control, reviewed, and tested before it ships. (*Daemon Studios house standard:* one system = one global object; writes routed through a single Writer object; behaviour shared through parents rather than copied; book data held in tables, not code branches; every global registered and headered; and nothing called done until it passes a written verification gate — proof characters built through chargen itself, exits walked both ways, locks tested in both directions. MUX-STANDARDS §4–§5, §14.)

**Learning it** is its own road, and the set you are reading contains the map: Amberyl's *MUSH Manual* (2026 update) for the full course, Moe's *MUSH Code Manual* (2026 update) for worked systems, and Javin's tutorial for the first afternoon. The in-game `help` files — on commands, on functions, on substitutions — are the reference you will actually live in. Everybody who codes on a MUSH learned the same way: read the help, build a small thing, break it in private, understand why, repeat for thirty years.

## Section V — Conclusion

A MUSH asks more of a newcomer than most games do: reading, writing, patience, other people's schedules. What it returns is the thing the original promised and the years have not replaced — a story that no one person authored, in a world that remembers you, written with people who become, not at all metaphorically, your co-writers and your friends.

Remember the three crafts, in the order you will meet them. **Roleplay** is the heart: keep IC and OOC separate, pose actions and never other people's reactions, and ask for the scenes you want. **Building** is the world: rooms with real descriptions, exits that make sense, objects that earn their place. **Coding** is the machinery: there when you want it, learnable in pieces, and the reason the other two can be more than talk.

And remember the one genuinely new sentence in this update: the tools for consent and safety are part of the craft now, as much as posing is. Use them, offer them, and expect them.

Welcome in. Mind the pose order, and write like you mean it.

---

## About the original author

Noltar — Ervin Hearn III — was Theme and Code Wizard of KorongilMUSH, an original fantasy world of his own creation, and wrote the original of this introduction after, by his account, two and a half years of MUSHing, most of it coding and building. His contact details in the original (an email address and a game address at port 6250) are preserved in the repository copy for the historical record; they are not reproduced here, as they cannot be verified as current in 2026 — **UNVERIFIED**, and best treated as part of the artifact.

*2026 update: Vael, for Billy Mott (Daemon213), 2026-11-28. House standards flagged in the text are Daemon Studios', from `~/MUX-STANDARDS.md`, offered as one game's worked example, not as universal practice.*
