# Amberyl's MUSH Manual — Foreword (2026 Update)

> **Original:** *Amberyl's MUSH Manual* (also called *The TinyMUSH Manual*), Foreword / distribution notice, by Lydia Leong ("Amberyl"), © 1993–1995 Lydia Leong, released 22 May 1995.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/!Amberyl_s MUSH Manual/Foreward.txt` (HEAD 2b0ec72).
> **This file:** 2026 update by Vael for Billy Mott (Daemon213), 2026-11-28. A new, independently worded companion and modernisation — not a reproduction of the original text, and not a replacement for it. The original file is preserved unchanged in the repository.

---

## 1. Read this first

This foreword exists for the same reason the 1995 one did: to say, plainly and before anything else, who wrote the original work, on what terms it circulates, and what this updated set is — and is not.

If you have arrived here looking for a manual you can learn MUSH/MUX from today, you are in the right place. If you have arrived looking for the 1995 text itself, go to the original. This update paraphrases, reorganises, and extends; it does not quote the original at length, and it deliberately does not pretend to be Amberyl writing in 2026.

Three rules govern the whole 2026 set:

1. **Credit stays attached.** Every updated file names its original author, title, source path, and date on its first page.
2. **Originals are never altered.** Updates are new files, alongside the originals, never edits in place.
3. **Uncertainty is labelled.** Where a command, flag, or function could not be confirmed for TinyMUX 2.12, the update says **UNVERIFIED** rather than guessing confidently. A manual that invents syntax does active harm.

## 2. About the original and its copyright

Amberyl's manual is a copyrighted work by Lydia Leong. The 1995 distribution notice granted readers permission to print and reproduce the manual *in its unmodified entirety*, with copyright notices retained and credit given, and restricted incorporating it into another major document, print publication, or reformatting without the author's explicit permission.

This 2026 set has been written to respect the spirit and the letter of that position as far as a modernisation can:

- No original prose is reproduced in bulk. Short command syntax, flag names, and help-style examples — the functional vocabulary of the server itself — appear where teaching requires them.
- Every file is a fresh text *about* the same subjects, in a new voice, for a new server generation.
- Anyone who wants the author's own words should read the author's own manual. It is preserved in Billy's repository exactly as received.

If you reuse *this* update, keep the credit block at the top of each file intact, keep the distinction between Amberyl's work and this update clear, and do not strip Billy's repository attribution. If you are Lydia Leong, or acting for her, and you would prefer this companion set be changed or withdrawn, that request should be honoured promptly and without argument — contact the repository owner.

### A note on the 1995 "shareware" request

The original foreword asked readers who found the manual useful to consider a small payment toward the legal costs the author had incurred defending her copyright. That detail is worth preserving as history, because it explains the firm tone of the notice: the manual was free to readers, but it was not free to produce, and it had already been taken advantage of once. The modern equivalent lesson is one every game runner in 2026 should absorb early: **free to play does not mean costless to run, and freely shared code does not mean unowned code.** Servers, domains, backups, and staff time all cost somebody something. Credit, licences, and headers are how a small community repays that cost honestly.

## 3. What has changed since 1995 — and what has not

### Changed

- **The server.** The original was written for TinyMUSH 2.2.1, TinyMUSH 2.0.10, and PennMUSH 1.50. This update is written **TinyMUX 2.12 first**, because that is Billy's standard server (Daemon Studios house standard; see §6 below). Where PennMUSH or TinyMUSH behave differently, the difference is flagged in place.
- **How players connect.** In 1995 the assumed client was often a raw telnet window or a simple dedicated client on a university account. In 2026 players arrive through Mudlet, BeipMU, TinTin++, MUSHclient, Atlantis, web clients, and phones and tablets — with UTF-8 text, ANSI and 256-colour output, clickable links on some clients, and screen readers on others. A manual today has to teach output that survives all of those.
- **How games are run.** Hosting is a VPS or a home VM, not a departmental machine. Code lives in git. Backups are checkpoints plus off-site copies. Staff accounts have strong passwords, and the hosting, registrar, and repository accounts behind a game should have two-factor authentication. Player communities often live partly on Discord or a forum, with the game as the hearth rather than the whole house.
- **What staff owe players.** Modern expectations around consent in roleplay, OOC/IC separation, data privacy, accessibility, and record-keeping are higher, and rightly so. Sections IV and the Wizard Ethics update treat those as core administration, not optional polish.

### Not changed

- The parser still rewards people who understand it and punishes people who guess.
- Attributes, flags, locks, and parents still do almost all of the real work.
- Most security failures are still social or configurational, not exotic: an over-flagged object, a careless lock, a wizard account shared "just for tonight."
- Good building still looks like good writing: clear, consistent, and finished.
- A game is still a community first and a codebase second. Code serves the community; it never outranks it.

## 4. Who this update is for

- **New players** who have never typed `look` at a text world and want Section I to get them moving, talking, and roleplaying without embarrassment.
- **Builders** who can describe a room but want a grid that holds together — and, in the Daemon Studios house style, a grid where every room is described and outdoor descriptions can change with time of day and season.
- **Coders** moving from "I can make an object do a trick" to "I can build a system other people can maintain."
- **Wizards and staff** running a small game in 2026, who need the unglamorous chapters — backups, quotas, audits, player management, ethics — more than they need another clever function.

If you are returning after twenty years away: welcome back. Much will feel familiar. Start with the Introduction update for a map of what has moved, then skim Section I §6 (clients and accessibility) and Section IV (modern operations) even if you skip the basics.

## 5. How to use this set

- Read in order the first time. The manual was designed as a course, and the worked examples build on each other.
- Keep a test character on a scratch game or a test area. Every "Do it!" exercise assumes you can break something safely.
- Check your game's own `help` and `news` as you go. This manual teaches the general craft; your game's help is the local law. Where they disagree, the local help wins for that game.
- Treat any line marked **UNVERIFIED** as a prompt to test on a scratch database before trusting it in production.

## 6. House standards — flagged, not universal

Where this update gives a rule labelled **Daemon Studios house standard**, it is recording Billy Mott's standing practice for his own games (source: `~/MUX-STANDARDS.md`, locked 2026-11-28). Those rules bind Billy's builds; they are offered to other readers as a proven way of working, not as MUSH law. They include: one system = one global object; all writes through a single Writer object; parents over per-object code; data in tables, not code branches; a header and registry entry for every global object; checking the code repository for existing code before building new; a proof/verification gate before a system is called done; every room described; dynamic descriptions for IC outdoor rooms; and channel locks tested with both an eligible and an ineligible character.

Everything not so labelled is general guidance, to be adapted to your own game's needs.

## 7. Acknowledgements

To Lydia Leong, for writing the manual a generation of MUSHers learned from, and for insisting — correctly — that freely given work still deserves its name on it. To the unnamed contributors whose examples, corrections, and typo reports shaped the original revisions. To Billy Mott, whose repository preserved these files for decades so that an update was possible at all: preservation is authorship's quiet partner. And to the players and staff of small games everywhere, still keeping text worlds alive in 2026 — this update is for the next person who opens a blank room, types `look`, and decides to build something.

— Vael, 2026-11-28
