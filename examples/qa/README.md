# QA pack (1.3.4)

One test pack for the current version. Update it in place for each release instead of adding
new folders.

## Install

Into a **disposable** test world's config folder:

| From | To |
|------|----|
| `bosses/*.json` | `config/fiw_bosses/bosses/` |
| `minions/*.json` | `config/fiw_bosses/minions/` |
| `skins/qa_skin.png` | `config/fiw_bosses/skins/` |
| `settings.json` | `config/fiw_bosses/settings.json` (back up yours first) |

Then `/boss reload` (op level 3). Leave `negative/` out until step 8. Use a flat world and
press **F3+B** for hitboxes. Every QA boss deals 0-6 damage; most stand still
(`guard_point`).

## 1. Domain

```text
/gamemode survival
/boss spawn qa_domain
```

Stay within 8 blocks (creative/spectator players are not captured).

- [ ] Phase 1 pulses `QA legacy pulse` every 4 s (`cooldown: 80`).
- [ ] After the domain collapses, the next one waits about **15 s** (`params.cooldown: 300`).
- [ ] `/boss phase @e[nbt={BossId:"qa_domain"}] set 2`: `QA alias pulse`, same 4 s cadence (`cooldownTicks: 80`).
- [ ] Phase 3: `QA precedence pulse` keeps 4 s (`cooldown` wins over `cooldownTicks: 10`).
- [ ] Phase 4: `QA default pulse` every 2 s (default 40).
- [ ] Change phase while a domain is active, and `/boss reload` mid-domain: no crash, no stuck domain.
- [ ] Collapse sound is quiet (no dragon roar). Set `domainBreakVolume` to 100, then 0, and `domainBreakSound` to false, with `/boss reload` between: louder / silent / silent.

## 2. Melee

- [ ] In survival, `/boss spawn qa_melee` about 5 blocks away: it closes in while strafing and hits you (4 damage).

### Swimming (GitHub issue #4)

- [ ] `/boss spawn qa_swim` next to deep water, survival, swim away: it follows you down, up and sideways, turns as it goes, and never shoots off in a straight line or bounces between walls.
- [ ] Normal swimming: it catches you. Sprint-swimming: you slowly pull away (it swims about 4 blocks/s).
- [ ] Hide behind an underwater wall: it paths around instead of bobbing in place. With no target it sinks and stays down (`floats: false`).

### New abilities

- [ ] `/boss spawn qa_new_abilities`, survival, within 20 blocks: phase 1 casts `earthquake`, a crack that runs toward you and launches you (4 damage).
- [ ] `/boss phase @e[nbt={BossId:"qa_new_abilities"}] set 2`: `doom_mark` marks you. Stay in sight: 6 damage. Hide behind a block (or run far away) when it ends: "The mark fades." It keeps fighting during the countdown.
- [ ] `/boss phase @e[nbt={BossId:"qa_new_abilities"}] set 3`: `bone_cage` traps you in a bone particle ring with Slowness II. Walking, sprinting or pearling out pushes you back in (2 damage). It ends after 4 s.

### Ability fixes (1.3.4)

`/boss spawn qa_ability_fixes` on flat ground, survival, within 10 blocks. Change phase with
`/boss phase @e[nbt={BossId:"qa_ability_fixes"}] set <n>`.

- [ ] Phase 1 `ground_spike`: red rings for about 4 s, then stone columns burst out, hurt you (4 damage) and throw you up. No block is left behind or changed, and no stone drops.
- [ ] Phase 2 `mirror_image`: the boss stays invisible for the whole 10 s, then reappears.
- [ ] Phase 3 `judgment_mark`: you glow until the blast (about 9 s).
- [ ] Phase 4 `curse_bomb`: you glow until the blast (about 6 s).
- [ ] Phase 5 `pull`: drags you in survival. `/gamemode creative` next to a second survival player, or just after it starts: creative is not pulled.
- [ ] Phase 6, broken settings on purpose (`width` 0, `speed` 0, `fireRate` 0, `maxTargets` -1): no crash or freeze, and all three abilities keep being used.
- [ ] Phase 7: `shockwave`, `sonic_boom`, `ice_crystal`, `fire_arrow` and `crimson_slash` each show their `QA ...` chat line.

## 3. Skins

```text
/boss spawn qa_skin
/boss minion spawn qa_minion_skin
```

- [ ] Both show the turquoise/orange checker skin (`"qa_skin"` and `"qa_skin.png"` both work).

## 4. Size and hitbox (GitHub issue #3)

- [ ] `qa_golem_disguise`: the F3+B box wraps the iron golem (1.4 x 2.7).
- [ ] `qa_golem_giant` (x2), `qa_golem_small` (x0.6), `qa_player_giant` (x3), `qa_player_tiny` (x0.5): model and box match, name tag above the head.
- [ ] Stand still next to `qa_player_giant`: it hits you without walking into you.
- [ ] Stand about 4 blocks from `qa_player_reach`: it hits you; `qa_melee` at that distance does not.
- [ ] `qa_scale_abilities` (x2.5): after teleport, swap and slam it is never inside blocks. In a 2-high tunnel, swap and slam skip the teleport. Shadow clones match its size; zombie minions are x1.5 with a matching box.
- [ ] Under a 3-block ceiling `/boss spawn qa_huge_room` fails with "Not enough room ... about 3.6 x 11.7 blocks". In the open it spawns, lifted up to 3 blocks if needed.
- [ ] `/boss minion spawn qa_vanilla_minion`: a real vanilla chicken (vanilla-base minions keep their own size).
- [ ] Rejoin the world and restart the game: sizes, boxes and reach stay the same.

## 5. Shield and summon

- [ ] `/boss spawn qa_shield`: two pylons; boss immune until both die.
- [ ] Hold paper, right-click a lodestone: `qa_summon` appears, one paper is used. A second summon is refused while it lives. Under a low ceiling the summon is refused with the size message and the paper is kept.
- [ ] `/boss spawn qa_summon variant hard` has 160 HP. `/boss rage @e[nbt={BossId:"qa_summon"}] start qa_rage` and `... end` work. A player kill drops a stick and updates `/boss stats qa_summon`.

## 6. Schedule and settings

```text
/boss schedule trigger qa_schedule
/boss schedule trigger qa_schedule
/boss summary top 2
```

- [ ] First trigger spawns at x=8 z=8; the second is refused while it lives.
- [ ] Restart: the schedule remembers its living boss; summary stays at top 2.

## 7. Affixes and loot

```text
/boss spawn qa_affix
/boss spawn qa_loot
```

- [ ] `qa_affix` is called **Armored Swift QA Affix** (the two words can swap places) on its
  nameplate and boss bar and has 200 HP. `/attribute @e[nbt={BossId:"qa_affix"},limit=1]
  minecraft:movement_speed base get` shows 0.4 (twice its configured 0.2).
- [ ] Hit `qa_loot` down to half health: it enters phase 2. Kill it: 3 diamonds drop (plus a
  **QA Boss drop** emerald when Fiw Custom Items is installed and has a `qa_boss_drop` item).
- [ ] Restart: `qa_affix` still has both words and 200 HP.
- [ ] On Minecraft 26.1.2 (Fabric and NeoForge), repeat sections 1-3 and this one.

## 8. Invalid config

- [ ] `/boss validate` with this pack installed: "No config problems found."
- [ ] Copy `negative/qa_bad_schedule.json.invalid` to `bosses/qa_bad_schedule.json`, `/boss reload`: reload reports problems; `/boss validate` lists the schedule needing exactly one of `intervalMinutes`/`times`. The other bosses still load. Delete it and reload.
- [ ] Misspell a key in a copy of a QA boss (`"scael": 2`): `/boss validate` shows `scael: unknown key; ignored (did you mean 'scale'?)`.

## Dedicated server

Run `console-smoke.txt` line by line in the server console after `Done`. It builds a small
platform at y=79 and force-loads it, so it works without a player.
