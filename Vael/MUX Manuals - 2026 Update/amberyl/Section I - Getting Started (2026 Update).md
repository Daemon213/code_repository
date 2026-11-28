# Amberyl's MUSH Manual — Section I: Getting Started (2026 Update)

> **Original:** *Amberyl's MUSH Manual*, Version 2.008, Section I — "Getting Started. Basic commands and objects," by Lydia Leong ("Amberyl"), © 1993–1995, last revised 22 May 1995. Written for TinyMUSH 2.2 / 2.0 and PennMUSH 1.50.
> **Source:** Billy Mott's code repository, `Daemon213/code_repository`, path `!MUX Files/Manuals/!Amberyl_s MUSH Manual/Section I - Getting Started.txt` (HEAD 2b0ec72).
> **This file:** 2026 update by Vael for Billy Mott (Daemon213), 2026-11-28. Fresh wording throughout. Target server: **TinyMUX 2.12 first**; PennMUSH differences flagged; unconfirmed syntax marked **UNVERIFIED**.

---

## Contents

1. The basics — terms, connecting in 2026, looking, communicating, moving, handling objects, command syntax, flags
2. Attributes — description, success/failure, drop, movement, editing, your first character setup
3. A short parser discussion
4. Objects — creating, puppets, privacy and `@sweep`, action lists, machines and parents, charges, listening, locks and keeping things safe
5. Do it! — the falcon, modernised

---

## 1. The basics

### 1.1 Terms you need on day one

- **Player** — the human at the keyboard. **Character** — the person they play in the world. Keep the two distinct in your head and in staff work: a character's sins are not the player's, and vice versa.
- **Object** — anything in the database. Every object has exactly one of four types: **PLAYER**, **THING**, **ROOM**, or **EXIT**, and a unique number, its **dbref**, written `#1234`. Names can repeat; dbrefs cannot. Code should rely on dbrefs or on unambiguous lookups, never on "the only thing called…".
- **Flag** — an on/off property on an object (`OPAQUE`, `PUPPET`, `TERSE`…). Set one with `@set <object>=<FLAG>`, clear it with `@set <object>=!<FLAG>`.
- **Attribute** — a named storage slot on an object holding text or code: a description, a message, a list, a program.
- **Puppet** — a THING set `PUPPET` that relays what it hears to its owner and can be driven by them. The ancestor of today's NPC puppets and service bots.
- **Machine** — any object programmed to react: a vendor, a door, a weather clock.
- **Wizard** — a game administrator. **Royalty** — a junior administrator tier on servers that support it (TinyMUX supports powers and royalty-style setups; exact grants are per-game — **UNVERIFIED** for any specific game's configuration). **God** — the `#1` character, the server's ultimate authority. On Billy's games `#1` carries a game-appropriate name rather than the literal name "God" (Daemon Studios house standard).
- **IC / OOC** — in character / out of character. The single most important social distinction on the game.
- **Control** — the right to modify an object. Owners control their objects; wizards control everything; locks, flags (`INHERIT`, `VISUAL`), and zone/parent arrangements create the in-between cases this manual returns to often.
- **Client** — the program you connect with. In 1995 that meant TinyFugue on a Unix shell. In 2026 see §1.2.
- **Quota and money** — historical servers charged in-game pennies/marks for building and expensive commands and limited object counts by quota. Many modern games keep quota as an anti-bloat tool but make currency purely in-fiction. Check `news` on your game for which model it uses; do not assume the 1995 economy.

Abbreviations have moved on, too: alongside RL (real life) and OOC/IC you will meet AFK, BRB, and game-specific shorthand in `news`. LOL survives. ROTFL mostly does not.

### 1.2 Connecting in 2026 — clients, encoding, accessibility

You no longer need a university Unix account and telnet. Current choices:

| Client | Platform | Notes |
|---|---|---|
| Mudlet | Windows/macOS/Linux | Free, powerful scripting, maps, triggers; a good default recommendation |
| BeipMU | Windows | Polished, inline images/links, strong logging |
| TinTin++ | Terminal, all OSes | The TinyFugue lineage's modern heir; scriptable, fast |
| MUSHclient | Windows | Long-lived, extensive plugin ecosystem |
| Atlantis | macOS | Clean multi-world client |
| Web clients | Browser | Zero install; quality varies; good for a first look and for guests |
| Mobile clients (e.g. MUDRammer-class apps) | iOS/Android | Fine for chat and light scenes; painful for building — **UNVERIFIED**: specific app availability changes often, check your store |

Set your client up properly once:

- **Encoding: UTF-8.** Names, descriptions, and poses may contain accented characters and typographic punctuation. If you see mojibake, your client's encoding — not the game — is the first suspect.
- **Colour: ANSI / 256-colour on, if you can use it.** Games must never make colour the *only* carrier of meaning (see below), but much modern formatting assumes it is available.
- **Wrap at your window, not the server's.** Let the client wrap; hard-wrapped output mangles on phones.
- **Log your sessions**, with timestamps. Logs are your memory, your evidence in a dispute, and your raw material for scene posts. Tell scene partners you log if your game or your conscience requires it; follow the game's policy.
- **Multiple characters/worlds:** every modern client supports separate profiles. Keep them separate — cross-posting a pose to the wrong world is the 2026 version of the mistyped page.

**Accessibility is a design requirement, not a favour.**

- If you use a **screen reader**, tell staff. Ask whether the game offers a low-ASCII mode, a `SCREENREADER`-style flag or equivalent setting (**UNVERIFIED** as a universal flag name — this is per-server/per-game), and brief room headers. Set yourself `TERSE` (see §1.3) if long descriptions scroll past your reader.
- If you *build or code*, assume a screen-reader user and a colour-blind user will meet your work: put the important word in the text, not only in red; do not build mazes out of box-drawing characters; keep tables readable as plain lines (test with a `vcolumns()`-style layout read aloud — does it still parse?).
- Games: publish an accessibility note in `news`. Players: it is always acceptable to ask for a re-pose in plain text.

**Connection security.** Classic MU* traffic is plaintext telnet. In 2026, prefer a game fronted by a TLS proxy or a web client over HTTPS where offered, never reuse your game password anywhere else, and use a unique, strong password — your character account is an identity people trust. Staff: enable 2FA on the hosting, domain, email, and repository accounts behind the game; the game password is the least valuable credential in the chain.

### 1.3 Looking around

- `look` (abbrev. `l`) shows the room: name, description, contents, obvious exits. `look <thing>` / `look <exit>` shows that object's description. `read` is an alias on most setups.
- Address things by name, by dbref (`look #1234` — example dbref), as `me`, `here`, or `*PlayerName` for a player not present. Possessive form: `look <person>'s <item>`.
- Entering a room looks at it automatically. Set yourself **TERSE** to suppress room descriptions and travel spam while crossing familiar ground; clear it (`@set me=!TERSE`) when you return to playing.
- Set **MYOPIC** if you do not want to see dbrefs and flags on objects you control in normal output — a "clean prose" mode. Coders usually leave it off.
- `examine <object>` (abbrev. `ex`) is the X-ray. On your own (or a `VISUAL`) object it lists owner, flags, locks, and attributes. On a stranger's, you get the public face only. `examine/brief` trims to the essentials; `examine <object>/<attribute>` shows one attribute; wildcards work: `examine object/DESC*`. Examining is also how you *audit*: before using anyone's public object, examine it.
- `@decompile <object>` prints the commands that would rebuild an object you control. In 1995 this was your backup medium, captured through a client log. **In 2026 it still matters, differently:** decompile (or your server's unload/checkpoint tooling) into *files*, keep those files in **git**, and you have version history, diffs, and off-game backup in one habit. Daemon Studios house standard: exports are per-object readable files, refreshed as work lands, kept in the owner's repository folder.
- `@grep <object>/<attr pattern>=<text pattern>` searches attribute *contents* — the fastest way to find which attribute on a big code object mentions a function or a dbref. Learn it early; you will use it weekly as a coder.

> **Platform note — PennMUSH:** `examine`, `@decompile` (Penn: `@decompile` exists with its own switches), and `@grep` all exist, but switch names and what a non-owner sees differ in detail. Verify against Penn help before scripting around the output.

### 1.4 Communicating

The four everyday verbs:

```
say <text>            or   "<text>
pose <action>         or   :<action>
pose/nospace, or ;<text>   for possessives and tight joins:  ;'s tail feathers...
whisper <person>=<text>    private, same room (abbrev. w)
page <person>=<text>       private, anywhere on the game (abbrev. p)
```

- **Say/pose etiquette in 2026.** Pose in the game's agreed tense and person (most games: third person, present or past — check `news`). Keep OOC remarks clearly marked — many games use `+ooc`, a bracket convention, or a separate OOC room/channel. Never blend an OOC complaint into an IC pose.
- **Posing to paged/whispered partners:** prefix with `:` to pose instead of speak, exactly as the original taught. Partial name matching still applies — and still bites. The modern defence is a client alias or a habit of checking the echo line before pressing on; a misdirected page is the most common privacy accident on any game, and it is an accident of *speed*, not malice.
- **Blocking and boundaries.** Use your page lock to control who may page you, e.g. `@lock/page me=!*<PlayerName>` to refuse one person, or `@lock/page me=#0` to refuse everyone (syntax pattern as in the original; verify lock-key details in your server's `help @lock`). Set an `@away` message for when you are disconnected and an `@idle` message for when you are connected but away, if your game supports them. A player who has set themselves not-accepting-pages is stating a boundary, not issuing a challenge: do not route around it with alts, puppets, or `@pemit` tricks.
- **The emit family.** `@emit` prints text to the room with no name attached; `@pemit <target>=<text>` sends to one object/person; `@oemit <target>=<text>` sends to everyone in the target's room *except* the target; `@remit` / `@pemit/contents` addresses a room or container's contents. Emits are the narrator's voice — and therefore an abuse vector. Set **NOSPOOF** on yourself if you want the server to label where non-standard output originated; staff investigating a spoofing complaint will ask whether you had it on. Games in 2026 should state a spoofing policy in `news`: who may emit, where, and how unattributed emits in IC spaces are treated.
- **HAVEN / GAGGED / SLAVE, in modern terms.** Page-refusal mechanisms (locks; on some servers a HAVEN-style flag — **UNVERIFIED** as a TinyMUX 2.12 player flag with 1995 semantics; check `help flags`) are player tools. `GAGGED` and similar restriction flags are *staff sanctions* that remove a player's ability to communicate or alter the database. They belong in a documented, graduated discipline process (see Wizard Ethics), never as an informal joke between wizards.
- **Channels and Discord.** Most 2026 games run a channel/comsys in game (public, faction, staff channels) *and* an off-game community server. House rule of thumb, and Daemon Studios house standard: channel access is locked to its audience — public channels open, faction channels member-locked, staff channels staff-locked — and those locks are **tested both ways** with real test characters before the game is called done. Remember that off-game chat is not logged by the game, is not under the game's locks, and must never become the place where IC secrets or staff deliberations leak by habit.

**Consent, briefly — because Section I is where habits form.** Modern RP games use explicit safety tools: lines (never), veils (fade to black), an OOC check-in word, and scene commands (often `+scene`) to log and close scenes cleanly. Ask before involving another character in violence, intimacy, or lasting consequences. "My character would" is not consent. Staff chapters (Section IV, Wizard Ethics) carry the full treatment; the player-level rule fits in one line: *you may always stop, skip, or renegotiate a scene, and so may everyone else.*

### 1.5 Going places

- Walk by typing the exit's name or alias. Exits may be `TRANSPARENT` (you see the room beyond) — a builder's choice covered in Section II.
- `@teleport` (abbrev. `@tel`) moves you — or an object you control — instantly: `@tel <room>`, `@tel <object>=<room>`. You must pass the destination's teleport/enter locks and the room must be `JUMP_OK` or yours. Teleporting is a convenience with a fiction cost: many RP games restrict it ICly. Follow local policy.
- Finding people: older `@whereis` behaviour is largely superseded on modern games by softcoded `+who` / `+where` / `+finger` globals that respect privacy settings. **UNVERIFIED:** whether `@whereis` exists with 1995 semantics on a given TinyMUX 2.12 install — check `help`. The etiquette survives unchanged: locating someone is mildly intrusive; follow up with a page, and accept `UNFINDABLE`-style privacy settings (flag name per server) without argument.
- `enter <object>` / `leave` move you inside enterable things — vehicles, furniture, tents — if the object is `ENTER_OK` or yours and you pass its enter lock. Enter/leave aliases (`@ealias`, `@lalias`) let a chair be sat on with `sit`. Section III builds whole vehicles on this foundation.

### 1.6 Handling objects

- `get <thing>`, `drop <thing>`, `give <person>=<thing>` or `give <person>=<amount>`, `inventory` (abbrev. `i`).
- Possessive get (`get <container>'s <item>`) requires the container to be enterable/open to you and the item's lock to pass. If a "get" fails, read the failure message — it is usually telling you exactly which lock or flag stopped you.
- Receiving is gated too: give/receive locks and `ENTER_OK`-style settings decide whether you can be handed things. When a transfer fails mysteriously, examine both parties and the object before blaming the server.

### 1.7 Command syntax, flags, and finding things out

- Plain verbs act in the world; `@`-commands change the database or the server. Switches refine a command: `command/switch`. Multiple compatible switches can stack on TinyMUX (`command/sw1/sw2`) — verify per command in help.
- `@set <object>=<FLAG>` / `@set <object>=!<FLAG>` toggles flags. `@set` also copies attributes in its `:` form in some dialects — prefer the dedicated copy/move commands in §2.4 and verify syntax in help (**UNVERIFIED** for cross-server scripts).
- The session commands: `WHO` (who is connected, with `@doing` strings — set yours: `@doing <text>`), `QUIT` (disconnect), and on TinyMUX `LOGOUT`-style return-to-connect behaviour where configured (**UNVERIFIED** per install).
- Idle timeouts still exist and are configurable; `@list options` on TinyMUX shows a great deal of a server's configuration, and `@list commands` / `@list functions` are the fastest way to answer "does this server even have that?" — the 2026 descendant of the original's advice to check `@list` before assuming.
- When in doubt: `help <topic>`, then `help <command>`, then ask on the game's help channel. Help text is per-server law.

#### Worked example — a first five minutes (all dbrefs are examples)

```
> look
Nexus — OOC Area(#100R)            [example dbref]
A plain, friendly staging room. Described, as every room should be.
Contents: Greeter Puppet(#140p)    [example dbref]
Obvious exits: CharGen <cg>   Nexus Lounge <nl>

> "Hello — I'm new here.
You say, "Hello — I'm new here."
> :looks around and reads the board.
<YourName> looks around and reads the board.
> ex me
… your own flags, description (unset), and attributes …
> @desc me=A traveller in a dark coat, still reading the signs.
Set.
```

## 2. Attributes

### 2.1 The standard families

An attribute stores text *or* a program. The standard message attributes come in families of three:

- **base** (`@desc`, `@succ`, `@fail`, `@drop`) — what the actor sees.
- **o- form** (`@odesc`, `@osucc`, …) — what others in the room see; the enactor's name is prepended automatically.
- **a- form** (`@adesc`, `@asucc`, …) — the *action list*: commands the object runs when the event happens.

Set them as `@desc me=A slim figure in a travel-stained coat.` and so on.

- **DESC** — shown by `look`. Write it in the game's style, keep it screen-reader sane (no ASCII-art bodies), and remember: a description is a promise about what roleplay with this character or object will be like.
- **SUCC / FAIL** — shown on success/failure at using, taking, or traversing the object; failure usually means a lock refused (locks: §4.8). A good `@fail` explains *in fiction* why not: "The falcon snaps at your fingers" teaches more than "You can't."
- **DROP / ODROP / ADROP** — on dropping, and (for exits) on arriving. 
- **MOVE / TELEPORT families** (`@move`, `@tport`, `@otport`, `@oxtport`, and kin) — messages and actions for changing location by any means or by teleport specifically. Exact attribute inventory varies by server — check `help movement` / `@list attributes` (**UNVERIFIED** as a complete list here, deliberately: this family grew between dialects).
- **KILL and `@kill`** — the historical combat-by-wallet mechanic. Most 2026 RP games disable, ignore, or replace it with coded systems and consent rules. It is documented here so old code makes sense; do not build new play on it.
- **SEX and pronouns** — `@sex me=<value>` drives pronoun substitution (`%s`, `%o`, `%p`, `%a` — subject, object, possessive, absolute). Modern games accept a wider range of values and may add softcoded pronoun attributes; the principle is the player's to declare and the code's to respect. If your game's substitution set cannot express a player's pronouns, that is a code bug to file, not a player problem.

A caution the original gave and 2026 keeps: `@odesc` **and** `@adesc` tricks on a *player* (announcing every looker, posing automatically) wear thin fast. Use `@adesc me=@pemit me=%N just looked at you.`-style self-notification if you want awareness — sparingly. `%N` is the enactor's name; substitutions are Section II's subject, but you will meet `%N`, `%n`, `%#`, `%p` constantly from here on.

### 2.2 Editing without retyping

- `@edit <object>/<attr>=<old>,<new>` — replace text in place. `^` as the old string prepends; `$` appends. Brace-protect strings containing commas and special characters: `@edit me/desc={old, text},{new, text}`.
- Wildcards multiply both power and risk: `@edit obj/V*=a,b` edits every matching attribute. On code objects, prefer editing the *file* in git and re-uploading (pacing bulk sends — about 0.45 s per command is proven on Billy's 2.12 installs) over in-game wildcard surgery on a live system.
- `@cpattr` / `@mvattr` copy and move attributes between objects (copy keeps the source; move can be made to copy by including the source name among the destinations). Exact argument syntax differs subtly between TinyMUX and Penn — verify in help before writing a script that depends on it (**UNVERIFIED** for verbatim cross-server use). Modern alternative for big work: decompile → edit files → version in git → re-install. Slower for one typo, vastly safer for fifty.

### 2.3 Do it! — basic character setup (2026 edition)

```
@desc me=<two to five lines: appearance, in the game's style>
@sex me=<your character's pronouns/gender, as the game records it>
@lock me=me
@lock/page me=<your preference: open, friends-only via a lock expression, or #0>
@fail me=<an in-fiction refusal, for when someone tries to pick you up>
@doing <what you are here for, e.g. "In CharGen — say hi!">
```

Then: set your client's logging on, read `news`, find the OOC area, and introduce yourself. You are described, locked, correctly pronouned, and reachable on your own terms — the 2026 descendant of the original's five lines, with page-lock and `@doing` promoted to first-day business because community is now the scarce resource.

### 2.4 A parser discussion (short version; the long one is Section V)

The TinyMUX parser evaluates nested brackets, functions, and substitutions in a defined inside-out order, and TinyMUX 2.12 and modern PennMUSH agree on far more than the 1.50/2.0 pair did in 1995. What still differs is mostly *error behaviour and edge cases*: a missing brace or bracket garbles output in dialect-specific ways, and each server has functions the other lacks. Practical rules that survive every dialect:

1. Match every `[` with `]`, every `(` with `)`, every `{` with `}` — and count them in long lines before sending.
2. When output comes back full of stray closing brackets and leading spaces, suspect a mismatch first, logic second.
3. Build long code in a file, in an editor, with the game's code in git — not in a client's input line. The parser discussion continues in Sections II and V.

## 3. Objects

### 3.1 Creating, naming, forcing, destroying

- `@create <name>=<cost>` makes a THING in your inventory and reports its dbref. Refer to it by name (mind partial-match ambiguity) or dbref thereafter.
- `@name <object>=<new name>` renames. Player renames may require extra confirmation/password on some servers — check help.
- `@force <object>=<command>` (or `<dbref> <command>`) makes an object you control act. Semicolons separate multiple forced commands; brace-protect a semicolon you mean literally. `@force` is the puppet-string of all softcode debugging — and an audit point: forcing is logged by good systems and should never be used on another player's objects except by staff process.
- `@destroy <object>` removes an object you own (others' objects need `DESTROY_OK` and possession, or wizard rights). Set **SAFE** on anything you must not lose to a typo; `SAFE` demands the override form of destroy. Set **DESTROY_OK** on deliberate disposables (notes, temporary props) so scenes can clean up after themselves.
- Set **VISUAL** on an object to let others `examine` its code — the 1995 mechanism, and still the politest way to share a technique in game. The 2026 addition: also publish the decompiled file in the game's repository, so the lesson survives the object.
- **Database hygiene is a community virtue, updated:** the risk is less "the disk fills" than "the grid fills with abandoned objects nobody may touch." Use quota sensibly, destroy your scratch objects, and parent instead of clone (§3.5).

### 3.2 Puppets — and their descendants

Set a THING `PUPPET` and it hears its room and relays to its owner, prefixed by its name; drive it with `@force` or by addressing its dbref. It does not echo when co-located with its owner, to spare you double output. Puppets count as listeners everywhere privacy is calculated (§3.3), and locks treat them strictly: a puppet cannot be assumed to pass locks its owner passes, and `KEY`-style restrictions exist to keep puzzle and IC spaces honest (exact flag semantics per server — **UNVERIFIED** in detail for 2.12; test before designing a puzzle around them).

In 2026 the puppet pattern is also infrastructure:

- **NPCs** on Billy's games are staff-possessable puppets run by one parent engine with role-as-data (Daemon Studios house standard) — greeters, clerks, bartenders.
- **Service bots** (the modern meaning of "bot" in Billy's foundation: wizard-owned bot *players* such as Code-BC, Grid-BC, Job Tracker) own domains of code under the Shape 1 ownership pattern (house standard). They are players, not puppets — do not confuse the layers when reading old code, where "robot" could mean an external program logged in as a player. External bot *programs* still exist (bridges to Discord, logging daemons); treat them as staff infrastructure: dedicated accounts, least privilege, no shared God login, ever.

### 3.3 Privacy: `@sweep` and the limits of privacy

`@sweep` lists what in your location (and, by default, your inventory) can hear: connected players, puppets, objects with `@listen` or `^`-patterns, objects with `$`-commands, audible exits/objects, parents. Switches narrow the question (`/listeners`, `/commands`, `/players`, `/connected`, `/here`, `/inventory`, `/exits` — switch inventory varies by server; verify in help).

Use it before a private scene, and use it knowing its limits, which are the real lesson:

- A sweep finds *mechanisms*, not *intentions*. A quiet player with a client log hears everything a puppet does.
- Wizards set `DARK` do not appear in room contents; staff presence is a policy question (see Wizard Ethics), not a sweep result.
- **You are never guaranteed privacy on a MU\*.** Say nothing in game — in any room, on any channel — whose publication would harm you in real life. Modern addition: assume logs exist (yours, theirs, the server's), and write the game's logging/retention policy down where players can read it.

### 3.4 Attributes on objects: action lists

Any a-attribute (`@asucc`, `@adrop`, `@ahear`, `@aenter`…) holds an **action list**: commands run as the object when the event fires. Deferred chunks are brace-grouped: an object can rewrite its own `@adrop` inside braces so the *second* drop behaves differently from the first — the original's self-splattering pie is the canonical toy example, and it still teaches the two ideas that matter: **objects can modify themselves**, and **braces control when a command is evaluated**. Keep toy examples toys; production code puts logic in functions and parents (Sections II, V), not in self-rewriting message attributes.

### 3.5 Machines, payment, and parents over clones

The vending pattern survives intact: `@cost` sets a price; payment triggers `@pay` / `@opay` / `@apay`; the machine dispenses. The 1995 implementation cloned a stock object per sale. **The 2026 way is parenting:**

- `@parent <child>=<parent>` makes a child inherit every attribute it does not itself override; flags and locks are *not* inherited; some attributes (notably `@startup`-class) are not inherited either — check help for the non-inherited list on your server.
- A dispenser therefore creates a cheap child of the product's parent (or hands out a pre-made child) instead of cloning a full copy: the parent's code is maintained once, every instance updates together, and the database stays lean.
- Daemon Studios house standard states this as law for Billy's games: **items exist once, as parents; instances are children carrying only their data**, granted through one engine (CharGen, shops, and clinics all use the same grant path), with an idempotent ledger so re-entry never duplicates an item.
- Set dispensed goods `DESTROY_OK`, the vendor `OPAQUE` (so its stock is not on display), and the vendor `QUIET` if deposit-refund chatter would spam the room.

### 3.6 Limiting uses: `@charges` and `@runout`

`@charges <object>=<n>` gives an object a use budget, consumed by action-attribute firings and `@trigger`/`@verb`-driven uses; when the budget is exhausted the `@runout` action list runs. The historical off-by-one flavour (an object with *n* charges fires *n+1* times, the last firing running `@runout`) is exactly the sort of detail to **verify on your server before designing around it — UNVERIFIED for TinyMUX 2.12 in this update; test with a two-charge mug on a scratch db.** The design lesson is durable regardless: model consumables as *state plus an exhaustion event*, and make the exhaustion event do the fiction (the mug empties, the torch gutters) before it does the mechanics.

### 3.7 Reacting to the environment: `@listen`, `@ahear`, `^`-patterns

- `@listen <object>=<pattern>` + `@ahear` / `@amhear` / `@aahear` (hear others / hear self / hear all) is the simple, single-pattern ear.
- **Named `^`-pattern attributes** are the grown-up tool: `&CMD_GREET obj=^* has arrived.:<action list>`-style attributes, each pattern its own attribute, active when the object is set **MONITOR** (TinyMUX) / **LISTENER** (Penn usage). The message's author must pass the object's use lock. Captures land on the stack (`%0`, `%1`, … for successive wildcards) — Section II explains the stack properly.
- **Cost discipline:** a `*`-listen in a busy room evaluates on *every line anyone says*. The 1995 warning — you will not notice the drain until the money is gone — translates in 2026 to queue and CPU load and to spam liability: narrow patterns, use-lock your listeners, and put busy reactors on parents with the logic in one place.
- Auto-greeters remain the canonical first exercise and the canonical mild annoyance. Build one, learn from it, then set its pattern to something narrower than "has arrived."

### 3.8 Keeping your objects safe: locks

A lock is a key expression tested against whoever attempts an action. Failing triggers `@fail`; passing triggers `@succ`.

- `@lock <object>=<key>` sets the basic lock; `@unlock` clears it. `@lock <object>=me` is the everyday "mine only." Lock to `#0` to refuse everything.
- Key grammar: a plain object/player key passes if the attemptor **is or carries** the key (`*Name` forces player interpretation); `+key` = carries only; `=key` = is only; `!key` negates; `&` ANDs, `|` ORs; parentheses group. `@otherobj` copies another object's lock (indirect locks — the way to keep a standard). `$owner` and ownership forms lock by owner. Attribute locks test the attemptor's attributes (`@lock door=sex:f*`-style, with wildcard and comparison forms); evaluation locks run an attribute as a function and compare the result — powerful, advanced, and to be used with Section III's security chapter open.
- **Named locks** guard specific verbs: `@lock/enter`, `/leave`, `/use`, `/page`, `/give`, `/receive`, `/tport` (teleport-in), `/link`, `/telout` and kin — the exact roster is per-server; `help locks` is authoritative (**UNVERIFIED** as a complete roster here). The two to set on day one: `/use` on anything carrying `$`-commands you do not mean to share, and `/page` on yourself per §1.4.
- **Ownership transfer:** `@chown` changes an object's owner — mortals need the object `CHOWN_OK` and physical/positional access; wizards can chown directly. **TinyMUX 2.12 trap, proven on Billy's installs:** `@chown` sets HALTED and strips INHERIT — always follow with unhalt and restore-INHERIT as one unit, or the object silently stops working (Daemon Studios house standard records this as a single indivisible step).
- `STICKY` + home set to you (`@link <object>=me`) makes dropped objects return to you — insurance for tools you lend.
- **Finding lost things:** `@find [<text>]` searches by name across what you control (expensive on big databases — scope it by dbref range); `@search` filters your objects by class, type, name, and flags and is usually the cheaper first tool; `@stats` / `@stats/me` counts what you own. On a 2026 server the cost is seconds and wizard patience rather than pennies; spend both thoughtfully, and prefer a scoped `@search` to a database-wide trawl at peak time.

### 3.9 Do it! — the falcon, modernised

The original's capstone still works as a lesson — a puppet that follows you — with 2026 hygiene added:

```
@create <FalconName>                  [note the dbref the server returns]
@set <FalconName>=PUPPET
@desc <FalconName>=<what the bird looks like, plain-text friendly>
@lock <FalconName>=me
@lock/use <FalconName>=me
@succ <FalconName>=You whistle, and the falcon drops to your glove.
@osucc <FalconName>=whistles, and the falcon drops to %p glove.
@fail <FalconName>=The falcon snaps at your fingers and sidesteps.
@ofail <FalconName>=tries to take the falcon and is snapped at for %p trouble.
@drop <FalconName>=You loft the falcon off your glove.
@odrop <FalconName>=lofts the falcon off %p glove.
```

The follow-you `@listen`/`@ahear` with a timed `@wait` and teleport-home is left as the Section II exercise it always secretly was — you need the queue and `INHERIT` security (§§II–III) to do it safely, and doing it *safely* is the point. When yours works, decompile it, commit the file to git, and write one sentence in the commit message about what the `INHERIT` flag cost you in debugging time. Everyone's first falcon teaches the same lesson; yours can at least be versioned.

---

*End of Section I (2026 Update). Next: Section II — Building and an Introduction to Programming.*
