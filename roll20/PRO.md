# Roll20 Pro: what it allows

Reference for skills and agents. Sources are Roll20's help center and community wiki, read on 2026-12-18. **Inferred** marks a conclusion no source states.

## Which game gets Pro features

Pro features follow the **game creator's** subscription, not the player's: "Feature access for the whole game is based on the Game Creator's current subscription" ([Roll20 Subscriptions][subs]).

| Game | Creator's tier | Mod scripts |
|---|---|---|
| Ruthol (9745396) | Free (game page, 2026-12-18); Sturla is a player | No |
| A game Sturla creates | Pro | Yes |

To get Mod scripts into Ruthol:

1. The creator gets Pro. Anyone can gift it from the creator's profile page ([gifting][gift]).
2. The creator installs the scripts, or promotes Sturla to GM. A GM can view and edit Mod scripts when the creator has Pro, and also sees GM whispers and rolls ([roles][roles]).

The other route is for the creator to transfer the game. Only the owner can request that ([transfer][transfer]). **Inferred:** Ruthol then follows Sturla's Pro; confirm with Roll20 support first.

Check the tier again before relying on this table: open the game page and read the line under "Created by".

## Mod (API) scripts

JavaScript that Roll20 runs on its server for one game. Pro or Elite.

| Capability | What it does | Limits | Docs |
|---|---|---|---|
| Install | One-click library, or paste code under Settings > Mod Scripts | Per game; no install across games | [One-click][oneclick], [settings page][settings] |
| Sandbox | One server-side VM per game; `_` (Underscore) is available | Runs only while someone is in the game. No HTTP requests, external libraries, `require` or DOM. One global scope for all scripts; an uncaught error can stop them all | [Sandbox model][sandbox] |
| Sandbox versions | 1.5 (formerly "Experimental") adds Beacon sheet access and more functions. Default since 2026-09-02 unless the game chose a version | `getComputed`, `setComputed` and `performAction` are for Beacon sheets. Read `Campaign().sandboxVersion` | [Functions][functions], [change log][changelog] |
| Objects | Read, create, change and delete characters, attributes, abilities, handouts, tokens, macros, tables, pins and more | A character's or handout's `bio`, `notes` and `gmnotes` need a callback and can't be set in `createObj`. Images must come from the user's own library; 1.5 can also copy Marketplace images from existing objects | [Objects][objects] |
| Attributes | `getAttrByName` reads, with the sheet default as fallback; `setAttrs` writes and runs sheet workers unless `silent` | Auto-calculated fields return the formula, not the result | [Objects][objects], [functions][functions] |
| Events | `on("ready" / "change:…" / "add:…" / "destroy:…" / "chat:message")` | A script's own `set()` fires no change event. Wait for `ready`, or `add` fires for existing objects | [Events][events] |
| Chat | Text starting with `!` reaches scripts as type `api` and isn't shown. `sendChat` posts, whispers, rolls, or returns a roll to a callback. `[Label](!command)` makes a button | `sendChat` can't call `#Macro` and doesn't expand `@{selected\|…}`; use `msg.selected`. A button runs as the player who clicks | [Chat][chat] |
| `state` | Object kept between sessions | Shared by all scripts; JSON only, no functions or cycles | [Functions][functions] |
| Turn order | Read and set `Campaign().get("turnorder")`, a JSON string | | [Objects][objects], [events][events] |
| Effects, pings, jukebox | `spawnFx`, `sendPing`, `playJukeboxPlaylist` | `beam`, `breath` and `splatter` need `spawnFxBetweenPoints` | [Utility functions][utility] |
| Vision and light | Set token vision, night vision and light | Needs Dynamic Lighting to have an effect (**inferred**) | [Dynamic Lighting support][dlapi] |
| Debugging | `log()` and errors go to the Mod Output Console | A serious error locks all scripts until you save a fix. A script that blocks is stopped as a possible infinite loop | [Debugging][debugging] |

More: [introduction][intro], [advanced guide][advanced], [cookbook][cookbook]. The wiki's [Player API][playerapi] page lists scripts that give players GM-like abilities.

**Rate limits:** the pages read give no request quota. They advise against 100 3D rolls within a second ([chat][chat]).

**Access:** check `playerIsGM(msg.playerid)`, or compare `msg.playerid` with the allowed player, before a command changes anything. Any player can type a `!` command (**inferred** from the chat event).

### Community scripts that fit

| Script | Use | Note |
|---|---|---|
| [ChatSetAttr][chatsetattr] | Change attributes from chat or inside a macro | Players can change only characters they control, by default. The page has a "Pathfinder Official" example for uses per day |
| [TokenMod][tokenmod] | Change token bars, auras, markers, light | Players need `players-can-ids` to target tokens they don't control |
| [GroupInitiative, CombatMaster, RoundMaster][combat] | Initiative, condition and effect durations | Compatibility with this sheet not checked |
| [Meta scripts][meta] (Fetch, SelectManager, ZeroFrame) | Read repeating rows; keep the token selection across script calls | |
| [Pathfinder Companion][system] | Pathfinder automation | Built for the **Community** sheet, not Caladrel's `pathfinderofficial` |

The [script index][index] has the full list.

## Pathfinder sheet names

Caladrel uses "Pathfinder by Roll20" ([sheet guide][pfsheet], [roll templates][pftemplates]). Hover over a field to see its attribute name. These work in macros without Pro; scripts can use them too.

| Thing | Name |
|---|---|
| Ability and modifier | `@{intelligence}`, `@{intelligence_mod}` |
| Repeating row | `@{repeating_attacks_$1_atkammo}`; rows count from 0. A row's id, as in `repeating_attacks_-ABC123_…`, never changes, so prefer it ([source][sheetdev]) |
| Rolls | `%{selected\|initiative}`, `%{selected\|will}`, `%{selected\|repeating_spell-3_$0_spell}` |
| Concentration | The guide says `caster1_concentration_roll`; on Caladrel `roll_caster1_concentration_roll` works (`CHECKLIST.md`, D21) |
| Buff | `+4 armor to AC`: sign, value, optional type, `to`, stat. Same-type bonuses don't stack, except dodge, circumstance and untyped |
| Buff targets | `will_bonus`, `initiative_bonus`, `caster1_concentration_bonus`, `caster1_dcbonus_level_0` to `_9` |
| Roll card | `&{template:pc} {{name=…}} {{type=spell}} {{roll=[[…]]}} {{descflag=1}} {{desc=…}}` |

956 of Caladrel's attributes exist twice (`README.md`). Check which copy `getAttrByName` and `findObjs` return before a script writes anything.

## Other features

| Feature | What it does | Limits | Docs |
|---|---|---|---|
| Transmogrifier | Copies pages, characters, handouts, decks, tables and more between games | Pro. Both games must be yours, so not Ruthol. The page lists macros as both copyable and not | [Transmogrifier][transmog] |
| Roll20 Characters (Character Vault) | Imports characters you can edit, as a snapshot, and adds them to games | All tiers; free-tier games accept 3 exports, which subscribers don't use up. As a player you need the game's "Allow Players to Import Characters" setting, and the sheets must match. **Add to Game** links the copy to that one game and changes sync both ways | [Roll20 Characters][characters] |
| Custom sheets | Your own HTML, CSS and sheet workers, plus a Custom Sheet Sandbox for testing | Pro, set per game. No ids, no DOM access, no `<svg>` | [Sheet development][sheetdev] |
| Sheet workers | `getAttrs`, `setAttrs` and change events inside the sheet | Run on the player's computer. Adding one means editing the sheet code | [Sheet workers][workers] |
| Dynamic Lighting | Line of sight, light, night vision, doors and windows | Plus and up. The GM sets it up | [Overview][dl], [as a player][dlplayer] |
| Rollback | Restores the whole game to a daily save, up to 7 days back | Pro, and only the creator, not a co-GM. All or nothing | [Rollback][rollback] |
| Custom effects | Your own particle effects | Creating them needs Pro; built-in effects are free | [Effects][fx] |
| Early Access | New features before general release | Pro. The old Dev Server closed in 2023 | [Early Access][early] |
| Roll20 Reserve | One free Marketplace item a month | Pro; claim it within the month, then it's yours | [Reserve][reserve] |
| External Journal | Read handouts and character bios outside the tabletop | The creator must be a paid subscriber. No character sheet or attributes | [Game page][gamepage] |

## Access from outside Roll20

- Mod scripts have no "outward pointing endpoint to hook into" ([wiki use guide][wikiuse]) and can't make HTTP requests ([sandbox][sandbox]). No page read describes a public REST API or webhooks.
- `roll20/sync.py` therefore stays the route in and out. It drives the game page through the browser.
- **Inferred bridge** for a game with Mod scripts: the browser types a `!command`; the script answers with a whisper or writes JSON to a handout; the browser reads it. Keep someone in the game, or the sandbox stops.

## Free, Plus and Pro

Prices and limits from the [feature breakdown][tiers]; Rollback from [its own page][rollback]. Elite ($14.99 a month) adds 50 GB storage and Dungeon Scrawl Pro.

| | Free | Plus | Pro |
|---|---|---|---|
| Price per month | $0 | $5.99 | $10.99 |
| Storage / largest upload | 100 MB / 20 MB | 4 GB / 50 MB | 10 GB / 100 MB |
| Content sharing | 1 game, 5 players | 3 games, 10 players | 5 games, 15 players |
| Dynamic Lighting, External Journal | No | Yes | Yes |
| Mod scripts, custom sheets, Transmogrifier, Rollback, Early Access | No | No | Yes |

## Publishing scripts

Roll20's [AI policy][aipolicy] covers scripts and sheets submitted to its library, not scripts used only in your own game. AI-assisted code is allowed there if the submitter understands it and answers for it.

## What an agent could do for Caladrel

All of these are proposals (**inferred** from the features above). `AGENTS.md` still applies: no writes to Roll20 without Sturla's go-ahead.

| # | Idea | Built on | Works today in |
|---|---|---|---|
| 1 | Test game: import a copy of Caladrel into a game Sturla creates with the same sheet, and try macros, scripts and level-ups there | Roll20 Characters, Mod scripts | Sturla's own game |
| 2 | Turn menu: `!cal` whispers buttons for saves, concentration, prepared spells and buffs | Chat buttons, sheet rolls | Own game. In Ruthol, a plain macro menu without scripts |
| 3 | Cast tracker: casting lowers the slots left; "new day" resets them | `setAttrs`, `state` | Own game |
| 4 | Buffs with durations: switch on Mage Armor, add it to the turn order, warn when it ends | `repeating_buff`, `turnorder` | Own game |
| 5 | Summon helper: place Summon Monster tokens with Augment Summoning applied and initiative set | `createObj`, `createToken`, `turnorder` | Own game; each creature needs a prepared character |
| 6 | Safer sync: writes through `setAttrs` run the sheet workers. `sync.py` writes don't, and need `recalc` | `setAttrs` | Own game |
| 7 | Snapshot before a level-up or a large push | Roll20 Characters import | Ruthol too |

For the Caladrel assistant: plan Ruthol features on browser reads, macros and token actions. Keep Mod scripts as an optional layer until Ruthol's creator has Pro.

[subs]: https://help.roll20.net/hc/en-us/articles/28498571071255-Roll20-Subscriptions
[gift]: https://help.roll20.net/hc/en-us/articles/28498725435031-Gifting-and-Applying-Subscription-Credit
[roles]: https://help.roll20.net/hc/en-us/articles/29620515876375-Invite-Promote-and-Manage-Players
[transfer]: https://help.roll20.net/hc/en-us/articles/30963241719575-Transferring-Game-Ownership
[oneclick]: https://help.roll20.net/hc/en-us/articles/360046238454-How-to-Install-Mod-Scripts-via-1-Click-Install
[settings]: https://help.roll20.net/hc/en-us/articles/360037772753-Mod-Scripts-Settings-Page-Overview
[sandbox]: https://help.roll20.net/hc/en-us/articles/360037772853-Mod-Scripts-Sandbox-Model
[functions]: https://help.roll20.net/hc/en-us/articles/360037772833-Mod-Scripts-Function-Documentation
[changelog]: https://help.roll20.net/hc/en-us/articles/360037772613-Change-Log
[objects]: https://help.roll20.net/hc/en-us/articles/360037772793-Mod-Scripts-Objects
[events]: https://help.roll20.net/hc/en-us/articles/360037772813-Mod-Scripts-Events
[chat]: https://help.roll20.net/hc/en-us/articles/360037256754-Mod-Scripts-Chat
[utility]: https://help.roll20.net/hc/en-us/articles/360037256774-Mod-Scripts-Utility-Functions
[dlapi]: https://help.roll20.net/hc/en-us/articles/360046490373-Mod-API-Support-For-Dynamic-Lighting
[debugging]: https://help.roll20.net/hc/en-us/articles/360037772873-Mod-Scripts-Debugging
[intro]: https://help.roll20.net/hc/en-us/articles/360037256714-Introduction-to-Mod-Scripts
[advanced]: https://help.roll20.net/hc/en-us/articles/360037772773-Mod-Scripts-Advanced-Use-Guide
[cookbook]: https://help.roll20.net/hc/en-us/articles/360037772893-Mod-Scripts-Cookbook
[playerapi]: https://wiki.roll20.net/Player_API
[chatsetattr]: https://wiki.roll20.net/Script:ChatSetAttr
[tokenmod]: https://wiki.roll20.net/TokenMod
[combat]: https://wiki.roll20.net/Combat/API
[meta]: https://wiki.roll20.net/API:Meta_Scripts
[system]: https://wiki.roll20.net/API:System_Specific
[index]: https://wiki.roll20.net/Mod:Script_Index
[pfsheet]: https://help.roll20.net/hc/en-us/articles/360037773733-Pathfinder-by-Roll20
[pftemplates]: https://help.roll20.net/hc/en-us/articles/360039142474-Pathfinder-Official-Templates
[transmog]: https://help.roll20.net/hc/en-us/articles/360037774433-Transmogrifier
[characters]: https://help.roll20.net/hc/en-us/articles/360037258594-Roll20-Characters
[sheetdev]: https://help.roll20.net/hc/en-us/articles/360037773413-Intro-to-Sheet-Development
[workers]: https://help.roll20.net/hc/en-us/articles/360037773513-Sheet-Worker-Scripts
[dl]: https://help.roll20.net/hc/en-us/articles/4403801475479-What-Is-Dynamic-Lighting
[dlplayer]: https://help.roll20.net/hc/en-us/articles/11786989363479-Using-Dynamic-Lighting-As-A-Player
[rollback]: https://help.roll20.net/hc/en-us/articles/32139162477719-Rollback-Feature
[fx]: https://help.roll20.net/hc/en-us/articles/360037258714-Effects-FX-Tool
[early]: https://help.roll20.net/hc/en-us/articles/360037256514-Early-Access
[reserve]: https://help.roll20.net/hc/en-us/articles/360055314134-Roll20-Reserve
[gamepage]: https://help.roll20.net/hc/en-us/articles/29620064514071-Game-Details-Page-GM-Only
[wikiuse]: https://wiki.roll20.net/Mod:Use_Guide
[tiers]: https://help.roll20.net/hc/en-us/articles/360037774633-Feature-Breakdown
[aipolicy]: https://help.roll20.net/hc/en-us/articles/43164327041943-AI-Policy-for-Community-Mod-Scripts-Character-Sheets
