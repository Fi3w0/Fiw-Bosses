# Boss Configuration Guide

Bosses are defined as `.json` files — no coding or server restart needed.

| Path | Purpose |
|------|---------|
| `config/fiw_bosses/bosses/` | Active boss definitions |
| `config/fiw_bosses/minions/` | Custom minion definitions |
| `config/fiw_bosses/skins/` | Custom skin `.png` files |
| `config/fiw_bosses/settings.json` | Global defaults and optional world spawn schedules |
| `config/fiw_bosses/data/` | Persistent `spawns.json`, `lockouts.json`, `records.json`, `schedules.json`; back up this folder |
| `examples/` | Pre-built bosses ready to copy |

**Units:** Ability, idle and phase timing uses ticks (20 ticks = 1 second), unless the field explicitly names another unit. Summoning, spawn limits, rages, loot lockouts and schedules use seconds, minutes or hours as named by the field. Daily schedule times use the server timezone.

> **Hot reload:** `/boss reload` — picks up all boss + minion changes instantly.
>
> **Check your files:** `/boss validate` lists every problem with its file and field: misspelled keys (`"scael"` → did you mean `scale`?), unknown ability types, values out of range, minions/variants/rages that don't exist and schedule mistakes. The same problems are written to the server log on every reload.

**Commands:**

| Command | Permission | Description |
|---------|-----------|-------------|
| `/boss spawn <id> [count]` | level 2 | Spawn one or more bosses at your position |
| `/boss spawn <id> <x> <y> <z> [count]` | level 2 | Spawn one or more at coordinates |
| `/boss kill <id>` | level 2 | Kill all living bosses with that ID |
| `/boss kill all` | level 2 | Kill every living boss in all worlds |
| `/boss list` | level 2 | List all loaded boss IDs |
| `/boss reload` | level 3 | Reload all boss + minion configs without restart |
| `/boss validate` | level 3 | List every config problem with its file and field, without reloading |
| `/boss minion list` | level 2 | List all loaded minion definitions |
| `/boss minion spawn <id> [count]` | level 2 | Spawn one or more minions from a loaded definition (custom or vanilla base) |
| `/boss minion kill <id>` | level 2 | Kill all living minions with that ID |
| `/boss minion kill all` | level 2 | Kill every living minion in all worlds |
| `/boss spawn <bossId> variant <name> [pos]` | level 2 | Spawn a named difficulty variant |
| `/boss limits <bossId> [reset]` | level 2 | Inspect or reset native-summon limits |
| `/boss phase <targets> next` | level 2 | Advance the selected bosses one phase |
| `/boss phase <targets> prev` | level 2 | Move the selected bosses back one phase |
| `/boss phase <targets> set <n>` | level 2 | Force a phase (1-based) |
| `/boss rage <targets> start <name>` | level 2 | Start a named rage |
| `/boss rage <targets> end` | level 2 | End the active rage |
| `/boss stats [bossId]` | level 2 | Show kill records |
| `/boss schedule list` | level 2 | List world spawn schedules |
| `/boss schedule trigger <id>` | level 2 | Trigger a schedule now |
| `/boss summary` | level 2 | Show current global summary settings |
| `/boss summary on` / `/boss summary off` | level 2 | Enable or disable the global fight summary |
| `/boss summary top <n>` | level 2 | Set summary ranking length (1–10) |
| `/boss summary show <section> <bool>` | level 2 | Toggle damage, taken, deaths, drops, killer or duration |

---

## Table of Contents

- [Root Fields](#root-fields)
- [Boss Movement Modes](#boss-movement-modes)
- [Vanilla Looks vs Vanilla Minions](#vanilla-looks-vs-vanilla-minions)
  - [Size and hitbox](#size-and-hitbox)
- [Color Codes](#color-codes)
- [Boss Bar](#boss-bar)
- [Skin](#skin)
- [Equipment](#equipment)
- [Phases](#phases)
  - [Shield Phase (Pylons)](#shield-phase-pylons)
  - [Forcing a phase (admins)](#forcing-a-phase-admins)
  - [Health above 1024](#health-above-1024)
- [Damage Protection](#damage-protection)
- [Factions](#factions)
- [Water & Lava Behavior](#water--lava-behavior)
- [Abilities](#abilities)
  - [`melee_slash`](#melee_slash)
  - [`arc_slash`](#arc_slash)
  - [`dodge`](#dodge)
  - [`slam`](#slam)
  - [`aoe_smash`](#aoe_smash)
  - [`charge`](#charge)
  - [`teleport`](#teleport)
  - [`shield`](#shield)
  - [`heal`](#heal)
  - [`ranged_projectile`](#ranged_projectile)
  - [`summon_minions`](#summon_minions)
  - [`beam`](#beam)
  - [`chain_lightning`](#chain_lightning)
  - [`orbital`](#orbital)
  - [`meteor`](#meteor)
  - [`pull`](#pull)
  - [`flames`](#flames)
  - [`freeze`](#freeze)
  - [`random_message`](#random_message)
  - [`particle_tornado`](#particle_tornado)
  - [`swap`](#swap)
  - [`shockwave`](#shockwave)
  - [`slash_wave`](#slash_wave)
  - [`sonic_boom`](#sonic_boom)
  - [`domain`](#domain)
  - [`ice_crystal`](#ice_crystal)
  - [`fire_arrow`](#fire_arrow)
  - [`crimson_slash`](#crimson_slash)
  - [`singularity_cannon`](#singularity_cannon)
  - [`lightning_radial`](#lightning_radial)
  - [`orb_throw`](#orb_throw)
  - [`tracking_orb`](#tracking_orb)
  - [`moving_tornado`](#moving_tornado)
  - [`ground_spike`](#ground_spike)
  - [`arrow_rain`](#arrow_rain)
  - [`potion_field`](#potion_field)
  - [`detect_mark`](#detect_mark)
  - [`phantom_dash`](#phantom_dash)
  - [`guardian_shield`](#guardian_shield)
  - [`essence_absorption`](#essence_absorption)
  - [`judgment_mark`](#judgment_mark)
  - [`divine_execution`](#divine_execution)
  - [`rift_cleave`](#rift_cleave)
  - [`fear_burst`](#fear_burst)
  - [`mirror_image`](#mirror_image)
  - [`sacrifice_minion`](#sacrifice_minion)
  - [`last_breath`](#last_breath)
  - [`wither_crown`](#wither_crown)
  - [`cleanse`](#cleanse)
  - [`second_wind`](#second_wind)
  - [`adaptation`](#adaptation)
  - [`rewind`](#rewind)
  - [`gravity_well`](#gravity_well)
  - [`shadow_clone`](#shadow_clone)
  - [`blink_strike`](#blink_strike)
  - [`curse_bomb`](#curse_bomb)
  - [`soul_tether`](#soul_tether)
  - [`wind_charge`](#wind_charge)
  - [`earthquake`](#earthquake)
  - [`doom_mark`](#doom_mark)
  - [`bone_cage`](#bone_cage)
- [Minion System](#minion-system)
  - [Minion Definition Fields](#minion-definition-fields)
  - [Movement Modes](#movement-modes)
  - [Referencing Minions in Boss Phases](#referencing-minions-in-boss-phases)
  - [Minion Behavior](#minion-behavior)
- [Idle System](#idle-system)
- [Arena Leash](#arena-leash)
- [Anti-Cheese](#anti-cheese)
  - [Stuck detection](#stuck-detection)
- [Rages & Enrage Timer](#rages--enrage-timer)
- [Summoning & Altars](#summoning--altars)
- [Spawn Limits](#spawn-limits)
- [Difficulty Variants](#difficulty-variants)
- [Spawn Affixes](#spawn-affixes)
- [Scheduled Spawns](#scheduled-spawns)
- [Loot](#loot)
- [Raid Rewards (per-player loot)](#raid-rewards-per-player-loot)
- [Fight Summary](#fight-summary)
  - [Per-boss override](#per-boss-override)
- [Global settings.json](#global-settingsjson)
- [Discord Webhooks](#discord-webhooks)
- [Path finding](#path-finding)
- [Kill Records](#kill-records)
- [Pre-Fight Activation & Dialogue](#pre-fight-activation--dialogue)
  - [Pre-fight dialogue](#pre-fight-dialogue)
  - [Pre-death dialogue](#pre-death-dialogue)
- [Behavior Notes](#behavior-notes)

---

## Root Fields

```json
{
  "id": "my_boss",
  "displayName": "&6&lMy Boss",
  "health": 300.0,
  "baseEntity": "custom",
  "renderEntity": "minecraft:zombie",
  "armor": 8.0,
  "speed": 0.26,
  "movement": "side",
  "knockbackResistance": 0.6,
  "attackDamage": 10.0,
  "bossBar": { "color": "RED", "overlay": "NOTCHED_10" },
  "skin": { "type": "player", "value": "Notch" },
  "equipment": { ... },
  "phases": [ ... ],
  "loot": [ ... ],
  "protection": { "minecraft:mace": 0.2, "projectile": 0.8 },
  "faction": "undead",
  "fluid": { "drownImmune": true, "canSwim": true }
}
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `id` | string | **required** | Unique ID — used in `/boss spawn <id>` |
| `displayName` | string | **required** | Shown above head and in the boss bar. Supports `&` color codes |
| `health` | float | 200.0 | Max HP. Any value works — see [Health above 1024](#health-above-1024) |
| `baseEntity` | string | `"custom"` | Boss visual base. Bosses always use the custom boss entity for AI/abilities; a registry ID here makes it render like that mob |
| `renderEntity` | string | null | Optional visual override. Use this when you want to keep `baseEntity: "custom"` but render the boss as a vanilla/modded mob |
| `scale` | float | 1.0 | Size of model **and** hitbox: `2.0` = twice as big, `0.5` = half. Range 0.0625-16 (clamped). See [Size and hitbox](#size-and-hitbox) |
| `reach` | float | 0.0 | Extra melee reach in blocks (0-16) on top of normal reach |
| `armor` | float | 0.0 | Armor points (iron chestplate ≈ 8) |
| `speed` | float | 0.3 | Move speed (zombie = 0.23, player walk ≈ 0.13) |
| `movement` | string | `"side"` | Boss movement mode. See [Boss Movement Modes](#boss-movement-modes) |
| `knockbackResistance` | float | 0.5 | `0.0` = full knockback · `1.0` = immune |
| `attackDamage` | float | 10.0 | Base melee damage |
| `bossBar` | object | red/progress | Bar color and style |
| `skin` | object | Steve | Player skin source |
| `equipment` | object | null | Items and armor |
| `phases` | array | [] | Phase definitions |
| `loot` | array | [] | Death drops |
| `rewards` | object | null | Raid-style rewards: per-player loot, unique drops, reward commands. See [Raid Rewards](#raid-rewards-per-player-loot) |
| `fightSummary` | object | null | Per-boss override of the post-fight chat summary. See [Fight Summary](#fight-summary) |
| `protection` | object | null | Incoming damage multipliers per weapon/damage type. See [Damage Protection](#damage-protection) |
| `faction` | string | null | Faction id — entities sharing it are allies. See [Factions](#factions) |
| `damageFactionAllies` | bool | false | Whether this boss's attacks/abilities can damage same-faction allies |
| `targetFactionAllies` | bool | false | Whether this boss's AI may target/retaliate against same-faction allies |
| `damageOwnGroup` | bool | false | Whether this boss's attacks can damage its own summoned minions |
| `fluid` | object | null | Water/lava behavior overrides. See [Water & Lava Behavior](#water--lava-behavior) |
| `idleTimeout` | int | -1 | Ticks with no nearby player before idle action triggers. `-1` disables (default) |
| `idleAction` | string | `"despawn"` | What to do when idle: `"despawn"` removes the boss, `"heal"` gradually restores HP |
| `idleHealAmount` | float | 2.0 | HP restored per heal tick (only when `idleAction = "heal"`) |
| `idleHealInterval` | int | 40 | Ticks between each heal tick (only when `idleAction = "heal"`) |

---

## Boss Movement Modes

Bosses use the root `movement` field. Custom minions use the minion `movement` field and support the same smart modes. The default boss mode is `"side"` so old bosses keep their close-range strafing behavior.

| Mode | Behavior |
|------|----------|
| `"side"` / `"normal"` | Default smart movement. Chases normally, advances while strafing at 2–7 blocks, then continues into melee range |
| `"vanilla"` | Disables the smart movement overlay and leaves normal Minecraft pathing/melee goals in control |
| `"hit_and_run"` | Closes distance, retreats after reaching melee range, then re-engages |
| `"guard_point"` | Anchors to its spawn/apply position, fights nearby targets, and returns if pulled too far |
| `"phase_walk"` | Uses occasional short-range teleport repositioning near the target; every landing is collision-checked so it will not teleport inside blocks |
| `"hover"` | Enables no-gravity hovering, keeps vertical spacing, circles the target, and avoids moving into collisions |
| `"sniper"` | Maintains range: retreats when players get close, approaches only if too far, and strafes at ideal distance |
| `"berserk"` | Uses normal side movement above 35% HP, then switches to direct high-speed chase below 35% HP |

> Smart movement pauses while an ability that locks movement is running, so channelled attacks and dashes are not fought by the movement AI.

Movement does not add damage: a boss configured with `attackDamage: 0` remains harmless in melee.

---

## Vanilla Looks vs Vanilla Minions

Bosses are always FIW boss entities internally. That is what gives them phases, boss bars, abilities, cooldown memory, smart movement, custom loot, dialogue, and persistence. If you want a boss to look like a vanilla mob, set a visual entity ID:

```json
{
  "id": "zombie_warlord",
  "displayName": "&2Zombie Warlord",
  "baseEntity": "minecraft:zombie",
  "health": 350,
  "phases": [ ... ]
}
```

You can also keep `baseEntity: "custom"` and use `renderEntity` as the visual-only override:

```json
{
  "id": "warden_cultist",
  "displayName": "&3Warden Cultist",
  "baseEntity": "custom",
  "renderEntity": "minecraft:warden",
  "movement": "phase_walk",
  "phases": [ ... ]
}
```

When `renderEntity` is set, that vanilla/modded entity is the visual model. The player `skin` field is ignored for rendering, but configured `equipment` is still applied to the disguised mob.

### Size and hitbox

The hitbox matches the look: a boss with `renderEntity` gets that mob's hitbox (an iron golem disguise is 1.4 x 2.7 blocks), otherwise the player size (0.6 x 1.95). `scale` multiplies model and hitbox together:

```json
{
  "id": "colossus",
  "renderEntity": "minecraft:iron_golem",
  "scale": 2.0,
  "reach": 1.5
}
```

- Melee reach already grows with the hitbox, so big bosses hit you without walking into you. Bosses smaller than 1x also get proportionally shorter reach, so a tiny boss can't hit you from further away than you can hit it. `reach` adds extra blocks on top, for long weapons or small bosses.
- Ability `radius`/`range` values are **not** scaled; set them for the boss's size.
- Spawning (`/boss spawn`, summon items, schedules) checks for room. The boss is lifted up to 3 blocks if needed; with no room the spawn is refused with the size it needs. Teleport, swap and slam skip a landing spot the boss would not fit in.
- `scale` and `reach` also work on custom minions (`baseEntity: "custom"`) and are copied by shadow clones. Difficulty variants keep the boss's size.
- Client and server must both run this version.

For minions, there are two different choices:

| Setup | What you get |
|-------|--------------|
| `baseEntity: "custom"` | FIW custom minion entity. Supports abilities, smart movement, skins, equipment, loot, persistence, and `renderEntity` disguises |
| `baseEntity: "minecraft:zombie"` or another registry ID | A real vanilla/modded mob minion. Good for simple mobs, but it keeps native AI and is much less customizable |

> Recommended for advanced minions: keep `baseEntity: "custom"` and set `renderEntity` if you only want a vanilla mob look.

---

## Color Codes

Use `&` prefix in `displayName`, `transitionMessage`, and `taunt` fields.

```
&0 Black    &8 Dark Gray     &l Bold
&1 Dark Blue  &9 Blue        &o Italic
&2 Dark Green &a Green       &n Underline
&3 Dark Aqua  &b Aqua        &m Strikethrough
&4 Dark Red   &c Red         &k Obfuscated
&5 Dark Purple &d Light Purple  &r Reset
&6 Gold       &e Yellow
&7 Gray       &f White
```

**Example:** `"&6&lSkeleton King"` → gold + bold text

---

## Boss Bar

```json
"bossBar": { "color": "PURPLE", "overlay": "NOTCHED_10", "showHealth": true }
```

**color:** `PINK` `BLUE` `RED` `GREEN` `YELLOW` `PURPLE` `WHITE`

**overlay:** `PROGRESS` `NOTCHED_6` `NOTCHED_10` `NOTCHED_12` `NOTCHED_20`

**showHealth:** `true` appends the boss's real HP to the bar title, e.g. `Raid Titan  1,500/1,500 ❤`.
It shows the real health, also above the 1024 cap. Omit it to use `showBossBarHealth` from
[`settings.json`](#global-settingsjson) (default `false`).

---

## Skin

```json
"skin": { "type": "player", "value": "Notch" }
```

| `type` | `value` | Notes |
|--------|---------|-------|
| `player` | Username or UUID | Fetches skin from Mojang API on server start — requires internet |
| `file` | Filename with or without `.png` | Loads `config/fiw_bosses/skins/<name>.png` from your server config folder |

**Using a custom skin file:**

1. Export your skin as a **64×64 PNG** (standard Minecraft skin format)
2. Place it in `config/fiw_bosses/skins/` — e.g. `my_boss_skin.png`
3. Reference it in your boss JSON:

```json
"skin": { "type": "file", "value": "my_boss_skin.png" }
```

> The file skin is loaded at server start and cached. Run `/boss reload` to pick up a new file without restarting.

---

## Equipment

All slots are optional. Any slot can be omitted or set to `null`.

```json
"equipment": {
  "mainHand": { "item": "minecraft:diamond_sword", "nbt": "{Enchantments:[{id:\"minecraft:sharpness\",lvl:5}]}" },
  "offHand":  { "item": "minecraft:shield" },
  "head":     { "item": "minecraft:diamond_helmet" },
  "chest":    { "item": "minecraft:diamond_chestplate" },
  "legs":     { "item": "minecraft:diamond_leggings" },
  "feet":     { "item": "minecraft:diamond_boots" }
}
```

Equipment can also be defined **per phase** to swap gear on transition.

---

## Phases

Phases change the boss's behavior at HP thresholds. Define them from **highest to lowest** HP threshold.

```json
"phases": [
  {
    "hpThresholdPercent": 1.0,
    "speedMultiplier": 1.0,
    "damageMultiplier": 1.0,
    "abilities": [ ... ],
    "minions": [],
    "equipment": null,
    "transitionMessage": null,
    "transitionSound": null,
    "transitionParticle": null
  },
  {
    "hpThresholdPercent": 0.50,
    "speedMultiplier": 1.3,
    "damageMultiplier": 1.5,
    "abilities": [ ... ],
    "minions": [ ... ],
    "protection": { "melee": 0.5 },
    "transitionMessage": "&c&lThe boss enters a rage!",
    "transitionSound": "minecraft:entity.wither.spawn",
    "transitionParticle": "minecraft:explosion"
  }
]
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `hpThresholdPercent` | float | 1.0 | Phase starts when HP drops to this fraction (`0.5` = 50% HP) |
| `speedMultiplier` | float | 1.0 | Applied on top of base speed |
| `damageMultiplier` | float | 1.0 | Scales **all** damage the boss deals: melee hits and abilities |
| `meleeDamageMultiplier` | float | 1.0 | Scales melee hits only (on top of `damageMultiplier`) |
| `abilityDamageMultiplier` | float | 1.0 | Scales ability hits only (on top of `damageMultiplier`) |
| `abilities` | array | [] | Active abilities in this phase |
| `minions` | array | [] | Minion types available for `summon_minions` |
| `equipment` | object | null | Override gear for this phase |
| `shield` | object | null | Shield phase — see [Shield Phase (Pylons)](#shield-phase-pylons) |
| `protection` | object | null | Per-phase damage protection overrides — merged key-by-key over the boss-level `protection` map |
| `transitionMessage` | string | null | Chat message sent to nearby players |
| `transitionSound` | string | null | Sound ID played on transition |
| `transitionParticle` | string | null | Particle effect burst on transition |

> The boss's current phase is stored in NBT — it survives server restarts.

> **Changed in 1.3.0:** `damageMultiplier` used to boost melee only. It now boosts ability
> damage too. To keep a phase's old behavior, rename it to `meleeDamageMultiplier`.

### Shield Phase (Pylons)

When a phase (or a rage) with a `shield` starts, the boss summons pylons in a ring around
itself and takes **no damage** until every pylon is destroyed. Pylons are ordinary
[custom minions](#minion-system) — pick their look with `renderEntity`, give them HP, `static`
movement, even abilities so they fight back. The boss bar shows how many are left.

```json
"shield": { "minion": "rift_pylon", "count": 3, "radius": 7 }
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `minion` | string | — | Minion id from `config/fiw_bosses/minions/`; must be `"baseEntity": "custom"` |
| `count` | int | 4 | How many pylons |
| `radius` | number | 8 | Distance from the boss |
| `message` | string | `&b{boss}&b raises a shield! Destroy the {count} pylons.` | Sent when the shield goes up |
| `brokenMessage` | string | `&b{boss}&b's shield shatters!` | Sent when the last pylon falls |
| `blockedMessage` | string | `&7The shield absorbs the hit. {left} pylon(s) left.` | Sent (at most every 2 s) to a player whose hit was absorbed |

The shield goes up once per phase/rage activation; an arena reset removes the pylons and
starts over. Example: `examples/anticheese/rift_sentinel.json` with
`examples/anticheese/minions/rift_pylon.json`.

### Forcing a phase (admins)

Admins can move an active boss to another phase **without touching its HP** — ease a fight
players are stuck on, or push a stalled one forward:

```text
/boss phase <targets> next
/boss phase <targets> prev
/boss phase <targets> set <phase>        (1 = first phase)
```

`<targets>` is an entity selector, e.g. `@e[type=fiw_bosses:boss,limit=1,sort=nearest]`.
The normal transition (message, sound, particles, equipment, abilities) plays. After a forced
phase, HP thresholds the boss has already passed won't pull it back; crossing a *new* threshold
further down still triggers that phase as usual. With Fiw Custom Items installed, the `boss_phase`
item ability does the same from an admin item, and `on_boss_phase` item abilities fire for
nearby players on every phase change.

### Health above 1024

Vanilla caps the max-health attribute at **1024**. Bosses and custom minions may use any
`health` value: a `60000` HP boss really has 60,000 HP — damage, heals, phases and the boss bar
use the true numbers, and health-display mods (Jade, WTHIT, The One Probe, ...) show
`60000 / 60000` too. The global attribute cap is **not** changed; only Fiw bosses/minions report
their configured max health. Vanilla-base minions (`"baseEntity": "minecraft:zombie"` etc.) are
real vanilla mobs and stay capped. Values above ~10,000,000 are logged as a warning: health is a
float, so very small hits can stop registering there.

---

## Damage Protection

Scale or block incoming damage per weapon, damage type, or category — the tool for taming
over-tuned vanilla weapons (mace, spear) and custom modded weapons on servers.

```json
"protection": {
  "minecraft:mace": 0.2,
  "minecraft:mace_smash": 0.2,
  "minecraft:spear": 0.3,
  "mymod:legendary_blade": 0.5,
  "projectile": 0.8,
  "magic": 0.3,
  "fall": 0
}
```

Each entry maps a **key** to a **damage multiplier**: `0.3` = the boss takes 30% of that
damage, `1.0` = unchanged, `0` (or negative) = fully immune (no hit animation, no knockback).
Values above `1.0` work too (`2.0` = takes double damage — a weakness).

Three kinds of keys are supported, checked in this order (first match wins):

1. **Weapon item id** — the item that dealt the hit: the attacker's held weapon or the
   weapon a projectile was fired from (e.g. `minecraft:mace`, `minecraft:bow`, any modded id).
2. **Damage type id** — the exact vanilla/modded damage type (e.g. `minecraft:mace_smash`,
   `minecraft:arrow`, `minecraft:sonic_boom`, `minecraft:lava`).
3. **Category** — a broad group: `melee`, `projectile`, `magic`, `fire`, `explosion`,
   `fall`, `lightning`, `freezing`, `drowning`.

Phase-level `protection` maps override the boss-level map **key by key** — keys missing from
the phase map fall through to the boss map.

**Per-version notes:**

| Damage type | 26.3 | 26.1.2 | 1.21.11 | 1.21.8 | 1.21.1 | 1.20.1 |
|-------------|------|--------|---------|--------|--------|--------|
| `minecraft:mace_smash` | ✔ | ✔ | ✔ | ✔ | ✖ | ✖ (no mace) |
| `minecraft:spear` | ✔ | ✔ | ✔ | ✖ | ✖ | ✖ (no spear) |

On versions without a dedicated damage type, use the **item id** key instead
(`"minecraft:mace": 0.2` works everywhere the mace exists). On 1.20.1, projectiles
resolve their weapon from whatever the shooter currently holds.

> `protection` also works on custom minions (`baseEntity: "custom"`), at the top level of
> the minion definition. Vanilla-base minions are unaffected.

---

## Factions

Give bosses and custom minions a shared `faction` id to make them allies: allies never
retaliate against each other, and their abilities/AoE damage can't hurt each other.
Everything is opt-out via flags:

```json
{
  "faction": "undead",
  "damageFactionAllies": false,
  "targetFactionAllies": false,
  "damageOwnGroup": false
}
```

| Field | Default | Description |
|-------|---------|-------------|
| `faction` | null | Faction id. Entities sharing a non-empty id are allies. `null`/empty = no faction |
| `damageFactionAllies` | false | `true`: this entity's attacks and abilities can damage same-faction allies |
| `targetFactionAllies` | false | `true`: this entity's AI may target/retaliate against same-faction allies |
| `damageOwnGroup` | false | `true`: this entity can damage its **own group** — a boss's own summoned minions, or (for minions) the owner boss and sibling minions |

Notes:

- A boss and its own summoned minions are always a group — even without a faction —
  exactly like previous versions. Set `damageOwnGroup: true` to allow friendly fire inside
  the group.
- Two bosses **without** factions can hurt each other — rival boss fights work out of the box.
- The flags are read from the **attacker's** config: a boss with `damageFactionAllies: true`
  can hurt its allies, even if those allies keep the default `false`.
- Vanilla-base minions can't read faction config; only the built-in owner-group immunity
  applies to them.

---

## Water & Lava Behavior

By default bosses behave like vanilla land mobs: they float to the surface, drown, burn in
lava, and avoid water when pathing — easy to cheese from a river. The optional `fluid`
block fixes that per boss/minion:

```json
"fluid": {
  "drownImmune": true,
  "fireImmune": false,
  "floats": false,
  "swimSpeed": 1.6,
  "pushedByFluids": false,
  "canSwim": true
}
```

| Field | Default | Description |
|-------|---------|-------------|
| `drownImmune` | false | Never loses air — can fight underwater forever |
| `fireImmune` | false | Immune to fire/lava/burning damage (also never displays burning) |
| `floats` | true | `false`: the boss never swims up on its own, so it sinks and waits at the bottom, good with `drownImmune` for an underwater fighter. A `canSwim` boss that is chasing a target it can see picks its own height either way. `true`: vanilla swim-up whenever it is not chasing |
| `swimSpeed` | 1.0 | With `canSwim`: a boss with `speed` 0.3 and `swimSpeed` 1.0 swims like a player (about 2.2 blocks/s), and both scale that, so `speed` 0.36 with `swimSpeed` 1.5 is about 4 blocks/s (sprint-swimming players still get away). Without `canSwim`: below `1.0` slows its sideways swimming, above `1.0` only adds a small push (vanilla mob swimming is slow; use `canSwim` for real speed) |
| `pushedByFluids` | true | `false`: currents and flowing water/lava don't move it |
| `canSwim` | false | `true`: the boss paths into water instead of pacing on the shore (not into lava; add `fireImmune` for a lava boss). In water it turns as it goes and follows paths around obstacles. With `movement` `side`, `vanilla`, `berserk`, `phase_walk`, or `hit_and_run` while not retreating, it swims straight at a target it can see, up, down or sideways, unless an ability is holding it in place. Other movement modes keep their own movement in water |

Typical presets:

- **River hunter:** `{ "canSwim": true, "drownImmune": true, "swimSpeed": 1.5 }`
- **Deep-sea boss:** `{ "canSwim": true, "drownImmune": true, "floats": false, "pushedByFluids": false }`
- **Lava fiend:** `{ "fireImmune": true, "pushedByFluids": false }`

> Works on bosses and custom minions (`baseEntity: "custom"`). Omit the whole block for
> vanilla behavior.

---

## Abilities

Each ability entry follows this structure:

```json
{
  "type": "<ability_type>",
  "cooldownTicks": 60,
  "params": { ... }
}
```

- **`cooldownTicks`** — ticks between uses (20 ticks = 1 second)
- **`params`** — all parameters are optional; defaults are listed below
- **`params.taunt`** — a key inside `params`, available on many abilities. When supported, the boss sends a chat message when the ability activates. **All taunts are optional:** omit the param and the ability is completely silent (since 1.1.2 no ability has a built-in default message)

Abilities take **priority over basic melee** — they never get interrupted mid-cast.

---

### `melee_slash`

Quick sweeping arc attack. Short windup with enchant particles, then swings.

| Param | Default | Description |
|-------|---------|-------------|
| `range` | 4.0 | Reach in blocks |
| `arc` | 90.0 | Sweep angle in degrees |
| `damage` | 10.0 | Damage per hit |

```json
{
  "type": "melee_slash",
  "cooldownTicks": 40,
  "params": { "range": 4.5, "arc": 120.0, "damage": 12.0, "taunt": "&7Feel my blade." }
}
```

---

### `arc_slash`

Cinematic animated blade sweep. The boss freezes, then carves a particle arc through space over several ticks. Each point along the arc deals damage to players it passes through.

| Param | Default | Description |
|-------|---------|-------------|
| `arc` | 180.0 | Total sweep angle in degrees |
| `radius` | 4.5 | Reach in blocks |
| `damage` | 12.0 | Damage per entity hit |
| `duration` | 8 | Ticks to complete the sweep |
| `points` | 28 | Arc resolution — more = smoother |
| `yOffset` | 1.1 | Height from ground at center |
| `height` | 1.0 | Vertical bulge at midpoint |
| `roll` | 0.0 | Tilt the slash plane — positive = upstroke (right→left), negative = downstroke |
| `hitRadius` | 1.2 | Hit sphere at each arc point |

```json
{
  "type": "arc_slash",
  "cooldownTicks": 50,
  "params": {
    "arc": 170, "radius": 4.5, "damage": 10.0,
    "duration": 9, "roll": 12,
    "taunt": "&7...one strike."
  }
}
```

> **Tip — combos:** Stack multiple `arc_slash` entries in one phase with different `roll` values for a cross-slash combo. Phase 2 of `blade_dancer.json` demonstrates this.

---

### `dodge`

When the boss takes damage it has a chance to sidestep. Leaves smoke afterimage particles.

| Param | Default | Description |
|-------|---------|-------------|
| `chance` | 0.3 | Dodge probability per hit (0.0–1.0) |
| `distance` | 3.0 | Dodge distance in blocks |
| `taunt` | null | Message sent when the dodge actually triggers |

```json
{
  "type": "dodge",
  "cooldownTicks": 25,
  "params": { "chance": 0.65, "distance": 3.5, "taunt": "&5Missed." }
}
```

---

### `slam`

**Fires every cooldown — no random roll.** The boss freezes, a dark energy vortex spirals inward, then if the target is far it shadow-steps beside them before slamming the ground with a shockwave. Best used as an ultimate or paired with `dodge` for a guaranteed counter-attack.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 5.0 | AoE hit radius |
| `damage` | 20.0 | Max damage (falls off ~40% at edge) |
| `knockback` | 2.5 | Radial knockback + upward launch |
| `windupTicks` | 16 | Charge ticks before slam lands |
| `teleportRange` | 6.0 | Shadow-step if target is farther than this |

```json
{
  "type": "slam",
  "cooldownTicks": 80,
  "params": {
    "radius": 5.0, "damage": 18.0, "knockback": 2.8,
    "windupTicks": 12, "teleportRange": 5.0,
    "taunt": "&4&lNowhere to run."
  }
}
```

> **Combo:** Pair with `dodge` — boss evades the hit, then slam fires on next cooldown as a guaranteed counter.

---

### `aoe_smash`

Boss winds up with an expanding particle ring, then slams the ground. Damage and knockback fall off with distance.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 5.0 | AoE radius |
| `damage` | 15.0 | Max damage at center |
| `knockback` | 2.0 | Knockback strength |

```json
{
  "type": "aoe_smash",
  "cooldownTicks": 100,
  "params": { "radius": 6.0, "damage": 18.0, "knockback": 2.5, "taunt": "&7&lFeel the ground shake." }
}
```

---

### `charge`

Boss winds up then sprints in a straight line at the target, hitting everything in its path. Each entity is hit only once per charge.

| Param | Default | Description |
|-------|---------|-------------|
| `speed` | 1.5 | Charge speed multiplier |
| `damage` | 15.0 | Damage on impact |
| `distance` | 10.0 | Max charge distance |

```json
{
  "type": "charge",
  "cooldownTicks": 70,
  "params": { "speed": 1.8, "damage": 14.0, "taunt": "&8&lCHARGE!" }
}
```

---

### `teleport`

Enderman-style blink toward the target when they are too far away. Portal particles + enderman teleport sound.

| Param | Default | Description |
|-------|---------|-------------|
| `minDistance` | 8.0 | Minimum distance before teleporting |
| `maxDistance` | 20.0 | Max search range |

```json
{
  "type": "teleport",
  "cooldownTicks": 55,
  "params": { "minDistance": 6.0, "taunt": "&d&lYou blinked." }
}
```

---

### `shield`

Activates a rotating particle shield that reduces incoming damage for a duration.

| Param | Default | Description |
|-------|---------|-------------|
| `durationTicks` | 60 | How long the shield lasts |
| `damageReduction` | 0.8 | Fraction of damage blocked (`0.8` = 80% blocked) |

```json
{
  "type": "shield",
  "cooldownTicks": 120,
  "params": { "durationTicks": 80, "damageReduction": 0.6, "taunt": "&b&lYou cannot break me!" }
}
```

---

### `heal`

Boss channels a heal when below an HP threshold. Green particles spiral upward during cast.

| Param | Default | Description |
|-------|---------|-------------|
| `amount` | 30.0 | Total HP restored |
| `belowPercent` | 0.3 | Only activates below this HP fraction |

```json
{
  "type": "heal",
  "cooldownTicks": 300,
  "params": { "amount": 40.0, "belowPercent": 0.25, "taunt": "&a&lI will not fall!" }
}
```

---

### `ranged_projectile`

Boss charges energy, then fires a projectile volley at the target.

| Param | Default | Description |
|-------|---------|-------------|
| `projectile` | `"minecraft:small_fireball"` | Projectile type |
| `count` | 1 | Projectiles per volley |
| `spread` | 5.0 | Spread angle for multi-shots |

**Projectile options:** `"minecraft:small_fireball"` · `"minecraft:fireball"` (explosive) · `"minecraft:arrow"`

```json
{
  "type": "ranged_projectile",
  "cooldownTicks": 60,
  "params": { "projectile": "minecraft:small_fireball", "count": 3, "spread": 10.0, "taunt": "&6Burn!" }
}
```

---

### `summon_minions`

Spawns mobs from the **phase's `minions` array**. Minions never attack the boss, target the boss's current target, and respect the `maxAlive` cap.

```json
{
  "type": "summon_minions",
  "cooldownTicks": 200,
  "params": { "taunt": "&5&lRise, servants!" }
}
```

Minions are defined on the **phase**, not inside the ability. Two formats are supported:

**New system — custom minion definition (recommended):**

```json
"minions": [
  { "minionId": "shadow_guard", "count": 2, "maxAlive": 4, "spawnRadius": 5.0 }
]
```

**Legacy — plain vanilla entity type:**

```json
"minions": [
  { "entityType": "minecraft:skeleton", "count": 3, "maxAlive": 6, "spawnRadius": 5.0 }
]
```

| Field | Default | Description |
|-------|---------|-------------|
| `minionId` | — | References a minion definition from `config/fiw_bosses/minions/`. Takes priority over `entityType` |
| `entityType` | — | Legacy: registry ID of a vanilla/modded mob. Used when `minionId` is absent |
| `count` | 1 | Spawned per summon cast |
| `maxAlive` | 4 | Cap on alive minions of this type |
| `spawnRadius` | 5.0 | Spawn radius around the boss |

> See [Minion System](#minion-system) below for full minion definition docs.

---

### `beam`

Boss freezes in place, spiraling particles gather, then a dense particle laser fires at the locked target position. Any player inside the beam cylinder takes damage every tick.

| Param | Default | Description |
|-------|---------|-------------|
| `damage` | 3.0 | Damage per tick inside the beam |
| `width` | 0.9 | Beam cylinder half-width in blocks |
| `duration` | 50 | Ticks the beam fires |
| `particle` | `"minecraft:electric_spark"` | Outer beam particle ID |
| `coreParticle` | `"minecraft:end_rod"` | Core beam particle ID |
| `maxLength` | 40.0 | Maximum beam length. Default preserves current behavior because targets are gated to ≤35 blocks |

```json
{
  "type": "beam",
  "cooldownTicks": 150,
  "params": {
    "damage": 4.0,
    "width": 1.2,
    "duration": 50,
    "particle": "minecraft:electric_spark",
    "coreParticle": "minecraft:end_rod",
    "maxLength": 40.0,
    "taunt": "&3&lFocus beam — incoming!"
  }
}
```

---

### `chain_lightning`

Fires a bolt that jumps between nearby players. Each bounce shows a jagged electric-spark particle arc and a cosmetic lightning strike (no fire, no mob conversion).

| Param | Default | Description |
|-------|---------|-------------|
| `bounces` | 3 | Max players hit |
| `damage` | 8.0 | Damage per bounce |
| `radius` | 12.0 | Chain search radius |

```json
{
  "type": "chain_lightning",
  "cooldownTicks": 120,
  "params": { "bounces": 5, "damage": 10.0, "radius": 14.0, "taunt": "&e&lFeel the storm!" }
}
```

---

### `orbital`

Summons glowing orbs that orbit the boss for a duration. Orbs are rendered as `end_rod` + `soul_fire_flame` particles and deal damage on contact. Ends with a dispersal burst.

| Param | Default | Description |
|-------|---------|-------------|
| `count` | 3 | Number of orbs |
| `radius` | 3.0 | Orbit radius |
| `damage` | 6.0 | Damage per tick on contact |
| `duration` | 100 | Ticks the orbs last |
| `speed` | 8.0 | Rotation speed in degrees per tick |

```json
{
  "type": "orbital",
  "cooldownTicks": 180,
  "params": { "count": 5, "radius": 3.5, "damage": 5.0, "duration": 130, "speed": 9.0 }
}
```

---

### `meteor`

Summons fireballs or wither skulls falling from the sky above the target. Ground warning rings appear before impact.

| Param | Default | Description |
|-------|---------|-------------|
| `count` | 3 | Meteors per cast |
| `height` | 20.0 | Blocks above target where they spawn |
| `type` | `"fireball"` | `"fireball"` or `"wither_skull"` |

```json
{
  "type": "meteor",
  "cooldownTicks": 200,
  "params": { "count": 5, "height": 25.0, "type": "wither_skull", "taunt": "&4&lFrom above!" }
}
```

---

### `pull`

Creates a vortex that pulls all nearby players toward the boss. Portal particles spiral inward during the pull. Ends with an implosion burst.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 10.0 | Pull radius |
| `strength` | 0.8 | Pull force |
| `duration` | 20 | Ticks the vortex lasts |

```json
{
  "type": "pull",
  "cooldownTicks": 160,
  "params": { "radius": 12.0, "strength": 1.5, "duration": 30, "taunt": "&5&lCome here!" }
}
```

---

### `flames`

Spawns randomized flame particles around the boss — imitates the look of a mob spawner fire effect. Purely visual; the boss keeps moving and attacking freely.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 3.0 | Spread radius of the flames in blocks |
| `duration` | 60 | Ticks the effect lasts |
| `density` | 6 | Flame particles spawned per tick |

```json
{ "type": "flames", "cooldownTicks": 80, "params": { "radius": 3.5, "duration": 60, "density": 8 } }
```

---

### `freeze`

Freezes nearby players for a configurable duration. Re-applies frozen ticks every tick to hold the effect steady — players won't thaw until the duration expires.

| Param | Default | Description |
|-------|---------|-------------|
| `duration` | 60 | How long the freeze is held in ticks (20 = 1 second, 100 = 5 seconds) |
| `intensity` | 140 | Frozen ticks value maintained each tick — `140` = full vignette overlay (player cap) |
| `radius` | 8.0 | Range to freeze players |

```json
{ "type": "freeze", "cooldownTicks": 120, "params": { "duration": 80, "intensity": 140, "radius": 10.0, "taunt": "&b&lTime... stops." } }
```

> A glass-break sound plays 1 second before the freeze ends as a warning.

---

### `random_message`

Picks a random message from a list and sends it to nearby players. Useful for taunts, lore, or boss voice lines. No movement lock — fires instantly.

| Param | Default | Description |
|-------|---------|-------------|
| `messages` | **required** | JSON array of message strings — supports `&` color codes |
| `radius` | 32.0 | Broadcast radius in blocks |

```json
{
  "type": "random_message",
  "cooldownTicks": 200,
  "params": {
    "messages": ["&cYou will fall!", "&4&lNone survive!", "&6Fear me, mortal!"],
    "radius": 40.0
  }
}
```

---

### `particle_tornado`

Summons a rising tornado of particles centered on the boss. Narrow at the base, wide at the top, with per-disk spiral twist so the funnel visibly spins. Optional damage and fire pull players caught inside toward the center. Boss freezes in place while active.

| Param | Default | Description |
|-------|---------|-------------|
| `maxRadius` | 4.0 | Radius at the top of the tornado in blocks |
| `size` | 4.0 | Alias for `maxRadius` |
| `height` | 6.0 | Total height of the tornado |
| `duration` | 100 | Ticks the tornado lasts |
| `rotationSpeed` | 12.0 | Degrees rotated per tick |
| `spinSpeed` | 12.0 | Alias for `rotationSpeed` |
| `twist` | 22.0 | Degrees of spiral offset per disk |
| `disks` | 14 | Number of horizontal rings forming the funnel |
| `damage` | 0.0 | Damage per 5 ticks to players inside (`0` = purely visual) |
| `fire` | false | If true, ignites entities inside the tornado |
| `fireSeconds` | 4 | Fire duration applied while `fire` is true |
| `particle` | `"minecraft:flame"` | Main tornado particle ID |
| `accentParticle` | `"minecraft:smoke"` | Secondary accent particle ID |

```json
{
  "type": "particle_tornado",
  "cooldownTicks": 180,
  "params": {
    "maxRadius": 5.0,
    "height": 7.0,
    "duration": 120,
    "spinSpeed": 10.0,
    "twist": 24.0,
    "disks": 14,
    "damage": 1.5,
    "fire": true,
    "fireSeconds": 4,
    "particle": "minecraft:flame",
    "accentParticle": "minecraft:smoke",
    "taunt": "&5&lThe vortex consumes you!"
  }
}
```

---

### `swap`

Instantly swaps the boss's position with the target's — teleporting the boss to where the player stood and the player to where the boss stood. Both locations get a burst of portal + reverse-portal particles and a pitch-shifted enderman teleport sound so players can read what happened.

| Param | Default | Description |
|-------|---------|-------------|
| `maxDistance` | 20.0 | Only activates if target is within this range |
| `minDistance` | 3.0 | Won't activate if target is already this close (swap would be pointless) |

```json
{ "type": "swap", "cooldownTicks": 90, "params": { "maxDistance": 20.0, "minDistance": 4.0, "taunt": "&5&lSurprise!" } }
```

> Pairs well with `aoe_smash` or `arc_slash` — swap places the player at ground zero right before the attack lands.

---

### `shockwave`

Boss slams the ground sending out expanding rings of energy. Players on the ground when a ring passes through them take damage — **jumping over a ring avoids it entirely**. Rings expand outward from the boss and are staggered in time.

| Param | Default | Description |
|-------|---------|-------------|
| `damage` | 8.0 | Damage per ring hit |
| `waves` | 3 | Number of rings |
| `maxRadius` | 14.0 | Max radius the rings travel |
| `waveSpeed` | 0.55 | Blocks per tick each ring expands |
| `knockback` | 0.5 | Horizontal knockback on hit |
| `windupTicks` | 20 | Charge ticks before first ring fires |

```json
{
  "type": "shockwave",
  "cooldownTicks": 200,
  "params": {
    "damage": 10.0, "waves": 3, "maxRadius": 16.0,
    "waveSpeed": 0.6, "windupTicks": 18,
    "taunt": "&6&lDodge... if you can."
  }
}
```

> Players with upward velocity (jumping) are immune to each ring they are airborne over.

---

### `slash_wave`

The boss charges and fires a fast-traveling blade of energy that advances in a straight line. Like `arc_slash` but the slash follows a path — players must dodge sideways. A brief windup tracks the target before locking direction.

| Param | Default | Description |
|-------|---------|-------------|
| `damage` | 14.0 | Damage on hit |
| `speed` | 1.8 | Blocks per tick the slash advances |
| `range` | 20.0 | Max distance it travels |
| `width` | 1.4 | Half-width of the hitbox perpendicular to travel |
| `chargeTime` | 10 | Windup ticks before firing |

```json
{
  "type": "slash_wave",
  "cooldownTicks": 160,
  "params": {
    "damage": 14.0, "speed": 2.0, "range": 22.0,
    "width": 1.5, "chargeTime": 10,
    "taunt": "&7&lNo escaping this."
  }
}
```

> Knockback is applied sideways (perpendicular to travel) for disorientation. High `speed` values make the slash very hard to outrun — keep `chargeTime` generous so players can react.

---

### `sonic_boom`

Warden-style charge-and-release. The boss charges with rising vibration particles and a growing rumble, then fires a devastating sound pulse that **ignores armor** (magic damage). Players in the blast get knocked back and optionally receive Darkness.

| Param | Default | Description |
|-------|---------|-------------|
| `damage` | 30.0 | Damage on hit — bypasses armor |
| `radius` | 15.0 | Max range |
| `coneAngle` | 60.0 | Half-angle of the cone in degrees (`180` = full circle) |
| `chargeTime` | 40 | Charge ticks before the boom fires |
| `knockback` | 2.0 | Knockback strength |
| `darkness` | true | Apply Darkness (4 seconds) to hit players |

```json
{
  "type": "sonic_boom",
  "cooldownTicks": 220,
  "params": {
    "damage": 28.0, "radius": 16.0, "coneAngle": 65.0,
    "chargeTime": 45, "knockback": 2.5, "darkness": true,
    "taunt": "&8&lBrace yourself."
  }
}
```

> The charge is clearly telegraphed with sculk particles and sound — players should retreat behind the boss's back or break line of sight. `coneAngle: 180` creates a full-area blast with no safe direction.

---

### `domain`

**The boss's ultimate ability.** Seals a multi-layered dark particle sphere around nearby players. The sphere is **anchored to the activation position** — it does not move. Neither the boss nor trapped players can leave the sphere. Outsiders are pushed away on contact. When the domain collapses a custom `domain_break` sound fires. If all trapped players die, the domain ends early.

The boss can run a completely separate set of attacks while the domain is active (`attacks` array). Its speed can also be overridden independently.

**Sphere visuals** (6 layers):
- Outer shell — 20 rotating latitude rings (PORTAL / WARPED_SPORE / REVERSE_PORTAL)
- Inner shell — 12 counter-rotating rings at 72% radius (SCULK_CHARGE_POP)
- Equatorial band — dense highlight ring at the equator (SOUL)
- Ground ring — flat circle at the sphere floor with inner concentric ring
- Polar caps — glow rings at top and bottom poles
- Ambient fill — floating particles drifting inside the dome

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 15.0 | Sphere radius in blocks |
| `duration` | 300 | Max duration in ticks (300 = 15 s) |
| `domainSpeed` | 0.36 | Boss movement speed inside the domain |
| `pushDamage` | 3.0 | Damage applied to outsiders trying to enter |
| `pullDamage` | 3.0 | Damage applied to insiders trying to escape |
| `darkness` | true | Apply Darkness to trapped players every second |
| `blindness` | false | Apply Blindness to trapped players every second |
| `cooldown` | `max(cooldownTicks, 1800)` | Domain-specific cooldown in ticks after the domain ends. Stored on the boss, so it survives phase/goal rebuilds |
| `taunt` | null | Message on activation |
| `attacks` | [] | Domain-specific abilities (same format as phase abilities). If empty, the boss uses its current phase goals |

```json
{
  "type": "domain",
  "cooldownTicks": 600,
  "params": {
    "radius": 18,
    "duration": 240,
    "domainSpeed": 0.38,
    "pushDamage": 4.0,
    "pullDamage": 4.0,
    "darkness": true,
    "blindness": false,
    "cooldown": 2400,
    "taunt": "&5&lDOMAIN EXPANSION",
    "attacks": [
      { "type": "sonic_boom",  "cooldown": 100, "params": { "damage": 20, "radius": 16, "coneAngle": 180, "chargeTime": 30 } },
      { "type": "slash_wave",  "cooldown": 80,  "params": { "damage": 12, "speed": 2.0, "range": 16 } },
      { "type": "shockwave",   "cooldown": 120, "params": { "damage": 9,  "waves": 3,   "maxRadius": 15 } }
    ]
  }
}
```

> **Sound file:** The domain collapse sound already ships in the mod. Turn it off or change its volume with `domainBreakSound` / `domainBreakVolume` in [settings.json](#global-settingsjson). Override it through a resource pack at `assets/fiw_bosses/sounds/domain_break.ogg` (Minecraft uses `.ogg` audio).

> Inside `attacks[]`, `cooldown` and its alias `cooldownTicks` both set the attack interval in ticks (default 40). If both are supplied, `cooldown` wins. This is separate from the domain’s post-collapse lockout below.

> The outer ability's `cooldownTicks` still exists, but `params.cooldown` controls the post-domain lockout. If `params.cooldown` is omitted, the lockout is at least 1800 ticks (90 seconds).

---

### `ice_crystal`

Summons a burst of giant ice crystals from the ground in a snowflake pattern. Enemies in the radius are slowed; enemies in the center are nearly frozen solid. Crystals persist for a short duration then shatter.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 10.0 | Full snowflake radius in blocks |
| `centerRadius` | 4.0 | Inner radius that applies the hard freeze |
| `damage` | 8.0 | Damage applied on activation |
| `slowDuration` | 60 | Ticks of Slowness IV for outer ring players |
| `freezeDuration` | 30 | Ticks of Slowness VIII + Mining Fatigue III for center players (near-freeze) |
| `windupTicks` | 15 | Ticks of windup before crystals erupt |
| `duration` | 100 | Ticks the crystal field persists |

```json
{ "type": "ice_crystal", "cooldownTicks": 220, "params": { "radius": 10, "centerRadius": 4, "damage": 9, "slowDuration": 65, "freezeDuration": 32 } }
```

---

### `fire_arrow`

Boss charges a blazing energy arrow for a short duration (tick sound at mid-charge), then fires it at high speed. The arrow explodes on player contact or when it reaches max range. No terrain damage.

| Param | Default | Description |
|-------|---------|-------------|
| `chargeTime` | 25 | Ticks to charge before firing |
| `damage` | 20.0 | Max explosion damage (falls off with distance) |
| `explosionRadius` | 4.0 | Blast radius |
| `speed` | 2.5 | Blocks per tick |
| `range` | 25.0 | Max travel distance before exploding |

```json
{ "type": "fire_arrow", "cooldownTicks": 160, "params": { "chargeTime": 25, "damage": 20, "explosionRadius": 4, "speed": 2.5, "range": 25 } }
```

---

### `crimson_slash`

Launches 3 consecutive energy claws along the ground toward the target. Each claw is larger than the last and leaves a glowing crimson trail. After all 3 claws converge, they explode in a rising dark-flame wave.

| Param | Default | Description |
|-------|---------|-------------|
| `damage` | 12.0 | Base claw damage (each successive claw deals +20%) |
| `range` | 16.0 | Distance each claw travels |
| `clawCount` | 3 | Number of consecutive claws |
| `clawSpeed` | 1.2 | Blocks per tick |
| `explosionRadius` | 5.0 | Final explosion radius |
| `delayBetweenClaws` | 12 | Ticks between consecutive claw launches |

```json
{ "type": "crimson_slash", "cooldownTicks": 140, "params": { "damage": 12, "range": 16, "clawCount": 3, "explosionRadius": 5 } }
```

---

### `singularity_cannon`

Boss channels a rotating plasma ring in front of itself that grows and spins for the charge duration, with a chromatic aberration ring of rainbow dust. Nearby players are slowed 30% during the charge. Fires a high-speed particle beam that drags caught players forward.

| Param | Default | Description |
|-------|---------|-------------|
| `chargeTime` | 30 | Ticks to charge the ring |
| `damage` | 25.0 | Beam damage per player hit |
| `range` | 20.0 | Beam max travel distance |
| `beamWidth` | 1.2 | Hit radius of the beam |
| `beamSpeed` | 3.0 | Blocks per tick |

```json
{ "type": "singularity_cannon", "cooldownTicks": 180, "params": { "chargeTime": 30, "damage": 25, "range": 20, "beamWidth": 1.2 } }
```

---

### `lightning_radial`

Boss leaps 3 blocks into the air (immune during ascent), channels electric energy in a growing spiral, then fires 16–24 energy blades simultaneously in all directions at ground level. Each blade travels 12 blocks, and impact points scatter ash shrapnel.

| Param | Default | Description |
|-------|---------|-------------|
| `bladeCount` | 20 | Number of blades fired in 360° |
| `bladeRange` | 12.0 | Distance each blade travels |
| `damage` | 16.0 | Damage per blade hit |
| `channelTime` | 16 | Ticks of channeling after landing |
| `bladeSpeed` | 1.5 | Blocks per tick per blade |

```json
{ "type": "lightning_radial", "cooldownTicks": 220, "params": { "bladeCount": 20, "bladeRange": 12, "damage": 16, "channelTime": 16 } }
```

---

### `orb_throw`

Summons a green mystic orb that orbits the boss with three spinning ring layers (END_ROD, ENCHANT, tilted yellow dust), then launches it at the target. On hit or reaching max range, it explodes with knockback.

| Param | Default | Description |
|-------|---------|-------------|
| `orbitTime` | 50 | Ticks spent orbiting before launch |
| `speed` | 1.5 | Orb travel speed (blocks/tick) |
| `range` | 22.0 | Max travel range before explosion |
| `damage` | 12.0 | Explosion damage at center |
| `knockback` | 3.5 | Knockback force |
| `explosionRadius` | 6.0 | Explosion area radius |

```json
{ "type": "orb_throw", "cooldownTicks": 140, "params": { "orbitTime": 50, "speed": 1.5, "range": 22, "damage": 12, "knockback": 3.5, "explosionRadius": 6 } }
```

---

### `tracking_orb`

A passive purple orb that follows the boss in a figure-8 pattern and periodically fires homing projectiles at nearby players. Runs alongside movement and other abilities.

| Param | Default | Description |
|-------|---------|-------------|
| `orbRadius` | 2.0 | Radius of the figure-8 orbit around the boss |
| `fireRate` | 35 | Ticks between projectile shots |
| `projectileSpeed` | 1.6 | Speed of each fired projectile |
| `projectileRange` | 22.0 | Max travel distance for each projectile |
| `damage` | 10.0 | Damage per projectile hit |
| `duration` | 220 | Total ticks the orb stays active |

```json
{ "type": "tracking_orb", "cooldownTicks": 200, "params": { "orbRadius": 2.5, "fireRate": 30, "projectileSpeed": 1.2, "projectileRange": 22, "damage": 8, "duration": 300 } }
```

---

### `moving_tornado`

A tornado appears in front of the boss and advances toward the target for a fixed duration. Players inside the radius are pulled toward the center and take damage while caught in the vortex.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 4.0 | Outer radius of the tornado |
| `height` | 8.0 | Visual height of the funnel |
| `speed` | 0.4 | Blocks/tick the tornado moves |
| `duration` | 180 | Total ticks the tornado remains active |
| `pullStrength` | 0.8 | Pull force toward vortex center |
| `damage` | 2.0 | Damage dealt while inside the tornado |
| `windupTicks` | 20 | Ticks of windup swirl before tornado moves |

```json
{ "type": "moving_tornado", "cooldownTicks": 160, "params": { "radius": 4, "height": 8, "speed": 0.4, "duration": 180, "pullStrength": 0.8, "damage": 2, "windupTicks": 20 } }
```

---

### `ground_spike`

Boss marks multiple positions with pulsing indicators, then FallingBlock columns erupt from the ground launching players upward. No permanent terrain modification.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 10.0 | Radius around target to distribute spikes |
| `spikeCount` | 8 | Number of spike columns |
| `damage` | 12.0 | Damage on spike eruption |
| `knockback` | 2.5 | Upward knockback force |
| `markTicks` | 40 | Duration of the warning phase |
| `spikeTicks` | 20 | Duration of the spike phase |

```json
{ "type": "ground_spike", "cooldownTicks": 180, "params": { "radius": 10, "spikeCount": 8, "damage": 12, "knockback": 2.5, "markTicks": 40, "spikeTicks": 20 } }
```

---

### `arrow_rain`

Boss marks a circular area with an orange warning ring, then rains actual `ArrowEntity` projectiles from above. Arrows are non-pickup and deal configurable damage.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 8.0 | Radius of the rain zone |
| `arrowCount` | 20 | Total arrows per volley |
| `height` | 20.0 | Height above ground from which arrows fall |
| `damage` | 8.0 | Arrow damage |
| `warnTicks` | 40 | Duration of the warning ring phase |
| `rainTicks` | 30 | Duration of the arrow rain phase |

```json
{ "type": "arrow_rain", "cooldownTicks": 150, "params": { "radius": 8, "arrowCount": 20, "height": 20, "damage": 8, "warnTicks": 40, "rainTicks": 30 } }
```

---

### `potion_field`

Boss throws a potion in an arc; on landing it creates a persistent ground field that applies a configurable status effect to players inside.

| Param | Default | Description |
|-------|---------|-------------|
| `effect` | `"minecraft:slowness"` | Status effect identifier (e.g. `"minecraft:poison"`, `"minecraft:weakness"`) |
| `amplifier` | 1 | Effect level (0 = level I) |
| `effectDuration` | 100 | Ticks of effect applied per interval |
| `applyInterval` | 20 | Ticks between effect applications |
| `fieldDuration` | 200 | Total ticks the field persists |
| `fieldRadius` | 5.0 | Radius of the effect zone |
| `damage` | 0.0 | Direct damage on landing (0 = none) |
| `throwSpeed` | 0.6 | Initial projectile speed |

```json
{ "type": "potion_field", "cooldownTicks": 120, "params": { "effect": "minecraft:poison", "amplifier": 0, "effectDuration": 80, "applyInterval": 20, "fieldDuration": 200, "fieldRadius": 6, "damage": 3 } }
```

---

### `detect_mark`

Marks the player with the most HP. The marked player receives Glowing and the boss deals bonus damage to them until the mark expires.

| Param | Default | Description |
|-------|---------|-------------|
| `markRadius` | 24.0 | Radius to find the highest-HP player |
| `markDuration` | 200 | Ticks the mark lasts |
| `markDamageBonus` | 8.0 | Extra damage the boss deals to the marked player |
| `castTime` | 20 | Ticks of cast animation before the mark applies |

```json
{ "type": "detect_mark", "cooldownTicks": 300, "params": { "markRadius": 24, "markDuration": 200, "markDamageBonus": 8, "castTime": 20 } }
```

---

### `phantom_dash`

3 rapid zigzag dashes toward the target. Each dash alternates left/right with a random angle variation for unpredictability. Yellow/white lightning particles trace the path. Dash endpoints clip against walls and snap to nearby safe ground; if no safe landing exists, that dash fizzles in place instead of placing the boss inside blocks.

| Param | Default | Description |
|-------|---------|-------------|
| `dashCount` | 3 | Number of dashes |
| `dashDistance` | 4.0 | Blocks traveled per dash |
| `damage` | 8.0 | Damage to players at the dash endpoint |
| `delayBetweenDashes` | 8 | Ticks pause between each dash |
| `dashHitRadius` | 1.5 | Hit detection radius at the endpoint |

```json
{ "type": "phantom_dash", "cooldownTicks": 120, "params": { "dashCount": 3, "dashDistance": 4, "damage": 8, "delayBetweenDashes": 8, "dashHitRadius": 1.5 } }
```

---

### `guardian_shield`

Passive reactive shield. Cyan particles orbit the boss at all times. Whenever the boss is hit, it instantly counterattacks the attacker with damage and knockback. Runs alongside other abilities — does not block movement.

| Param | Default | Description |
|-------|---------|-------------|
| `counterDamage` | 12.0 | Damage dealt to attacker |
| `counterKnockback` | 2.0 | Knockback force away from boss |
| `counterWindow` | 10 | Ticks after a hit during which counterattack fires |
| `shieldRadius` | 1.5 | Visual orbit radius |
| `duration` | 300 | Total active ticks before goal stops |

```json
{ "type": "guardian_shield", "cooldownTicks": 60, "params": { "counterDamage": 12, "counterKnockback": 2, "counterWindow": 10, "shieldRadius": 1.5, "duration": 300 } }
```

---

### `essence_absorption`

Slow vampiric soul projectile. Launches a SOUL particle orb at the target — on hit it steals HP from the player and applies Weakness II. If the initial shot misses, the projectile enters a homing phase and steers toward the nearest player.

| Param | Default | Description |
|-------|---------|-------------|
| `projectileSpeed` | 0.35 | Blocks/tick |
| `healAmount` | 6.0 | HP the boss gains on hit |
| `damage` | 8.0 | HP the player loses on hit |
| `weaknessDuration` | 120 | Ticks of Weakness II applied to the victim |
| `searchDuration` | 80 | Ticks the projectile homes before dissipating |
| `range` | 20.0 | Max straight travel distance before entering search mode |

```json
{ "type": "essence_absorption", "cooldownTicks": 200, "params": { "projectileSpeed": 0.35, "healAmount": 6, "damage": 8, "weaknessDuration": 120, "searchDuration": 80, "range": 20 } }
```

---

### `judgment_mark`

**Ultimate.** Marks all nearby players simultaneously with Glowing, then detonates after a delay dealing heavy damage. Players can dodge by running beyond `dodgeRange` or hiding behind blocks (line-of-sight check).

| Param | Default | Description |
|-------|---------|-------------|
| `castRadius` | 32.0 | Radius to find and mark players |
| `castTime` | 60 | Ticks of cast animation before the delay starts (3 s) |
| `detonationDelay` | 100 | Ticks after cast before detonation (5 s) |
| `damage` | 30.0 | Damage to players who fail to dodge |
| `dodgeRange` | 28.0 | Players beyond this distance auto-dodge |
| `preCastMessage` | `""` | Message sent to nearby players at cast start; empty = skip |
| `postHitMessage` | `""` | Message sent after detonation; empty = skip |

```json
{ "type": "judgment_mark", "cooldownTicks": 600, "params": { "castRadius": 32, "castTime": 60, "detonationDelay": 100, "damage": 30, "dodgeRange": 28, "preCastMessage": "&4&lJUDGMENT!", "postHitMessage": "&7The marks have detonated." } }
```

---

### `divine_execution`

Grabs one nearby player, lifts them 3 blocks above the boss, sends a configurable message, holds them for a duration, then hurls them away with heavy damage.

| Param | Default | Description |
|-------|---------|-------------|
| `grabRange` | 4.0 | Max distance to grab a player |
| `approachRange` | 6.0 | Boss moves toward player within this range |
| `liftDuration` | 60 | Ticks the player is held in the air (3 s) |
| `throwDamage` | 20.0 | Magic damage on throw |
| `throwPower` | 2.5 | Horizontal velocity magnitude |
| `liftMessage` | `""` | Message broadcast to nearby players when the player is lifted; empty = skip |

```json
{ "type": "divine_execution", "cooldownTicks": 400, "params": { "grabRange": 4, "approachRange": 6, "liftDuration": 80, "throwDamage": 20, "throwPower": 2.5, "liftMessage": "&c&lYou will face divine judgment." } }
```

---

### `rift_cleave`

Boss freezes, marks a straight rift line toward the target with soul/sculk particles, then tears it open. Entities caught in the line take magic damage and knockback. The rift lingers briefly as a visual aftershock.

| Param | Default | Description |
|-------|---------|-------------|
| `damage` | 16.0 | Magic damage dealt when the rift opens |
| `range` | 18.0 | Max length of the cleave line |
| `width` | 1.4 | Half-width of the line hitbox |
| `knockback` | 1.2 | Horizontal knockback strength |
| `windupTicks` | 28 | Warning time before the rift opens |
| `lingerTicks` | 12 | Ticks the rift remains visible after damage |
| `taunt` | null | Message sent when the windup begins |

```json
{ "type": "rift_cleave", "cooldownTicks": 160, "params": { "damage": 18, "range": 20, "width": 1.5, "windupTicks": 30, "taunt": "&5The ground splits beneath you." } }
```

---

### `fear_burst`

Warden-style fear pulse. The boss charges with soul and sculk particles, then releases a sonic burst that pushes nearby enemies away and applies Darkness, Weakness, and Slowness. Optional direct damage can be set to `0`.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | 10.0 | Burst radius |
| `damage` | 4.0 | Magic damage on burst (`0` = effects only) |
| `knockback` | 1.6 | Push force away from the boss |
| `windupTicks` | 24 | Charge ticks before the burst |
| `darknessDuration` | 100 | Ticks of Darkness applied |
| `weaknessDuration` | 120 | Ticks of Weakness applied |
| `slownessDuration` | 60 | Ticks of Slowness applied |
| `taunt` | null | Message sent when the windup begins |

```json
{ "type": "fear_burst", "cooldownTicks": 180, "params": { "radius": 12, "damage": 4, "knockback": 1.8, "darknessDuration": 120, "taunt": "&8Fear the dark." } }
```

---

### `mirror_image`

Creates particle mirror images around the boss. By default the boss turns invisible, decoys shimmer around the arena, and the boss swaps to a random image every `swapInterval` ticks. When the ability ends the boss reappears with a burst and optional damage.

| Param | Default | Description |
|-------|---------|-------------|
| `cloneCount` | 4 | Number of particle decoys |
| `radius` | 5.0 | Distance decoys form around the boss |
| `duration` | 100 | Total active ticks |
| `swapInterval` | 25 | Ticks between random swaps to a decoy (`0` disables swaps) |
| `invisibility` | true | Whether the boss becomes invisible while images are active |
| `reappearDamage` | 0.0 | Magic damage dealt when the boss reappears |
| `reappearRadius` | 3.0 | Radius for reappear damage |
| `taunt` | null | Message sent when images appear |

```json
{ "type": "mirror_image", "cooldownTicks": 220, "params": { "cloneCount": 5, "radius": 6, "duration": 120, "swapInterval": 24, "reappearDamage": 6, "taunt": "&dWhich one is real?" } }
```

---

### `sacrifice_minion`

Consumes nearby living minions owned by the boss. Each sacrificed minion sends soul particles back to the boss, heals the boss, disappears without dropping loot, and can damage players near the sacrificed minion.

| Param | Default | Description |
|-------|---------|-------------|
| `searchRadius` | 32.0 | Radius to find owned minions |
| `count` | 1 | Max minions consumed per cast |
| `healAmount` | 30.0 | HP restored per sacrificed minion |
| `damage` | 8.0 | Magic damage to players near each sacrificed minion |
| `explosionRadius` | 4.0 | Damage radius around each sacrificed minion |
| `belowPercent` | 1.0 | Only casts at or below this boss HP fraction |
| `taunt` | null | Message sent before sacrifices resolve |

```json
{ "type": "sacrifice_minion", "cooldownTicks": 300, "params": { "searchRadius": 32, "count": 2, "healAmount": 25, "damage": 8, "explosionRadius": 4, "belowPercent": 0.75, "taunt": "&5Your life returns to me." } }
```

---

### `last_breath`

Low-health ultimate. The boss freezes and channels a growing soul ring. If players deal at least `interruptDamage` before the channel ends, the cast fizzles. If they fail, the boss releases a large magic blast with knockback and Wither.

| Param | Default | Description |
|-------|---------|-------------|
| `belowPercent` | 0.25 | Only casts at or below this boss HP fraction |
| `channelTicks` | 80 | Interrupt window before the blast releases |
| `radius` | 18.0 | Blast radius |
| `damage` | 24.0 | Magic damage on release |
| `knockback` | 2.2 | Push force away from the boss |
| `interruptDamage` | 14.0 | Damage players must deal during the channel to cancel the cast (`0` = cannot interrupt) |
| `witherDuration` | 120 | Ticks of Wither II applied on release |
| `taunt` | null | Message sent when the channel begins |

```json
{ "type": "last_breath", "cooldownTicks": 600, "params": { "belowPercent": 0.25, "channelTicks": 90, "radius": 20, "damage": 26, "interruptDamage": 18, "taunt": "&8This world ends with my final breath." } }
```

---

### `wither_crown`

Summons a crown of smoky soul skulls above the boss. The skulls orbit during the windup, then fire one by one toward the current target as real wither skull projectiles.

| Param | Default | Description |
|-------|---------|-------------|
| `skulls` | 6 | Number of skulls in the crown |
| `orbitRadius` | 2.4 | Radius of the orbit around the boss |
| `windupTicks` | 30 | Ticks before skulls begin firing |
| `fireInterval` | 8 | Ticks between each fired skull |
| `speed` | 1.0 | Direction vector scale used by the wither skull |
| `range` | 36.0 | Max target distance to start the ability |
| `dangerousChance` | 0.15 | Chance each skull is dangerous/blue |
| `taunt` | null | Message sent when the crown appears |

```json
{ "type": "wither_crown", "cooldownTicks": 260, "params": { "skulls": 7, "orbitRadius": 2.6, "windupTicks": 35, "fireInterval": 7, "dangerousChance": 0.25, "taunt": "&8Kneel beneath the wither crown." } }
```

---

### `cleanse`

Strips every harmful status effect off the boss and, for a short window, makes it immune to new debuffs. A direct counter to potion/effect-heavy player strategies.

| Param | Default | Description |
|-------|---------|-------------|
| `resistTicks` | 60 | Ticks the boss is immune to **new** harmful effects after cleansing |
| `requireDebuff` | true | Only activate when the boss actually has a debuff to remove (saves the cooldown otherwise) |
| `taunt` | null | Message sent when the boss cleanses |

```json
{ "type": "cleanse", "cooldownTicks": 200, "params": { "resistTicks": 80, "taunt": "&fYour poisons mean nothing." } }
```

---

### `second_wind`

A one-shot auto-revive. While armed, the next blow that would kill the boss is **negated** — instead the boss is restored to a fraction of its max health and gains a short Regeneration + Resistance burst (with a Totem-style effect). It re-arms after `cooldownTicks`, so a long cooldown lets it save the boss again much later in a fight.

| Param | Default | Description |
|-------|---------|-------------|
| `revivePercent` | 0.5 | Fraction of max health the boss revives to (clamped 0.05–1.0) |
| `taunt` | null | Message sent when second wind is (re)armed |

> `cooldownTicks` here is the **re-arm delay**, counted from the moment the revive is spent. A short
> value makes the boss nearly unkillable (it re-arms seconds after every save) — use a large value,
> e.g. `6000` for roughly one save per fight. `/kill` and `/boss kill` always bypass it.

```json
{ "type": "second_wind", "cooldownTicks": 1200, "params": { "revivePercent": 0.4, "taunt": "&c...not yet." } }
```

---

### `adaptation`

Passive. The boss tracks which damage type has recently hurt it most — `melee`, `projectile`, `magic`, `fire`, or `explosion` — and periodically grows resistant to it. Rewards players who vary their damage sources instead of spamming one.

| Param | Default | Description |
|-------|---------|-------------|
| `resistPercent` | 0.4 | Damage reduction against the currently-adapted type (clamped 0.0–0.9) |
| `windowTicks` | 200 | How long each adaptation lasts before it must be refreshed |
| `updateInterval` | 100 | Ticks between re-evaluations (minimum 20) |
| `announce` | false | When `true`, sends `taunt` whenever the adapted type changes |
| `taunt` | null | Message on adaptation change; `{type}` is replaced with the damage type |

> `cooldownTicks` is unused — `adaptation` runs continuously while the boss is active.

```json
{ "type": "adaptation", "cooldownTicks": 0, "params": { "resistPercent": 0.5, "windowTicks": 240, "updateInterval": 100, "announce": true, "taunt": "&bI have learned your {type}." } }
```

---

### `rewind`

> ⚠️ **Extremely powerful — use it wisely.** Rewind can completely undo a burst of damage *and* reposition the boss to safety. Give it a long cooldown and treat it as a signature / desperation move, **not** a spammable ability — otherwise the fight can become unwinnable.

Continuously records the boss's position and health. When the boss drops to/below a health threshold (and is off cooldown), it snaps back to where it was a few seconds ago and restores the health it had at that moment.

| Param | Default | Description |
|-------|---------|-------------|
| `delaySeconds` | 4.0 | How far back in time the boss rewinds (minimum ~1s) |
| `triggerBelowPercent` | 0.5 | Rewinds only when current health is at/below this fraction of max |
| `healPercent` | 1.0 | Fraction of the past health actually restored (`1.0` = full restore to the older health) |
| `taunt` | null | Message sent when the rewind fires |

```json
{ "type": "rewind", "cooldownTicks": 900, "params": { "delaySeconds": 5, "triggerBelowPercent": 0.4, "healPercent": 1.0, "taunt": "&5That never happened." } }
```

---

### `gravity_well`

Sucks nearby players toward the well center and lifts them with Levitation for the
channel duration; when it ends, Levitation expires and players drop, taking optional
impact damage.

| Param | Default | Description |
|-------|---------|-------------|
| `radius` | `8` | Radius (blocks) of the gravity well. |
| `pullStrength` | `0.5` | Horizontal pull force applied per tick. |
| `levitationAmplifier` | `2` | Levitation amplifier (0 = I, 2 = III). |
| `duration` | `50` | Channel duration in ticks (20 = 1 second). |
| `impactDamage` | `0` | Damage dealt to players still inside when the well ends. |
| `taunt` | — | Optional taunt message sent to players in range on activation. |

```json
{ "type": "gravity_well", "cooldownTicks": 200, "params": { "radius": 8, "pullStrength": 0.5, "levitationAmplifier": 2, "duration": 50, "impactDamage": 0, "taunt": "&5Come closer!" } }
```

---

### `shadow_clone`

Spawns fake copies of the boss (real `MinionEntity` entities that mirror the boss's
disguise and skin). Clones follow the boss, have 1 HP and deal 1 damage by default.
When a clone dies it bursts into black smoke and can optionally apply a debuff to
its killer. Re-summons when all clones are dead and the cooldown has elapsed.

| Param | Default | Description |
|-------|---------|-------------|
| `count` | `3` | Number of clones per wave. Re-summons once all are dead. |
| `health` | `1` | Health per clone. |
| `damage` | `1` | Attack damage per clone. |
| `debuff` | — | Optional effect ID (e.g. `minecraft:wither`) applied to the killer on clone death. |
| `debuffSeconds` | `5` | Duration in seconds of the on-death debuff. |
| `debuffAmplifier` | `0` | Amplifier of the on-death debuff. |
| `taunt` | — | Optional taunt message sent to players in range on activation. |

```json
{ "type": "shadow_clone", "cooldownTicks": 300, "params": { "count": 3, "health": 1, "damage": 1, "debuff": "minecraft:wither", "debuffSeconds": 5, "debuffAmplifier": 0, "taunt": "&8Who is real?" } }
```

---

### `blink_strike`

Telegraphs a target with portal particles, then the boss blinks behind or near that target and performs a sweep strike. Good for bosses that should punish stationary ranged players.

| Param | Default | Description |
|-------|---------|-------------|
| `maxRange` | `18.0` | Max target distance to start the blink. |
| `backstepDistance` | `2.2` | Preferred landing distance behind/near the target. |
| `strikeRadius` | `2.8` | Radius around the marked target position that takes damage. |
| `damage` | `10.0` | Melee damage dealt by the sweep. |
| `knockback` | `0.9` | Horizontal knockback from the landing point. |
| `windupTicks` | `16` | Warning time before the blink lands. |

```json
{ "type": "blink_strike", "cooldownTicks": 120, "params": { "damage": 12, "maxRange": 20, "strikeRadius": 3, "windupTicks": 18 } }
```

---

### `curse_bomb`

Marks nearby players with glowing delayed soul bombs. When the timer ends, each marked player explodes in a configurable radius, encouraging players to spread out before the detonation.

| Param | Default | Description |
|-------|---------|-------------|
| `targetRadius` | `24.0` | Search radius for players to mark. |
| `blastRadius` | `4.0` | Explosion radius around each marked player. |
| `damage` | `9.0` | Magic damage dealt by each blast. |
| `knockback` | `0.8` | Horizontal knockback from each blast center. |
| `markTicks` | `60` | Warning time before detonation. |
| `maxTargets` | `2` | Maximum players marked per cast. |
| `hitMarkedPlayer` | `true` | Whether a marked player is damaged by their own bomb. |

```json
{ "type": "curse_bomb", "cooldownTicks": 180, "params": { "maxTargets": 3, "markTicks": 70, "blastRadius": 4.5, "damage": 10 } }
```

---

### `soul_tether`

Chains one or more players to the boss with visible soul tethers. Tethered players are pulled inward and take pulse damage; if they stretch the tether past `breakDistance`, it snaps for heavier damage and a hard pull.

| Param | Default | Description |
|-------|---------|-------------|
| `targetRadius` | `22.0` | Search radius for players to tether. |
| `breakDistance` | `16.0` | Distance where the tether snaps. |
| `pullStrength` | `0.16` | Pull force applied each tick. |
| `pulseDamage` | `2.0` | Magic damage dealt each pulse while tethered. |
| `snapDamage` | `8.0` | Magic damage when the tether snaps. |
| `durationTicks` | `90` | Max tether duration. |
| `damageInterval` | `20` | Ticks between pulse damage. |
| `maxTargets` | `2` | Maximum players tethered per cast. |

```json
{ "type": "soul_tether", "cooldownTicks": 200, "params": { "maxTargets": 2, "breakDistance": 15, "pullStrength": 0.18, "snapDamage": 9 } }
```

---

### `wind_charge`

Leaps toward the target and slams down on landing — no fall damage to the boss itself.
This is a **fully custom** ability: its damage/knockback are entirely config-defined and
never read from whatever is actually equipped in the boss's mainhand. That's the point —
you can equip a real `minecraft:mace` for looks and still set `damage: 1` here, or the
reverse (a bare-handed boss that hits like a real smash attack).

This is intentionally independent from *real* vanilla mace behavior: equipping
`"minecraft:mace"` in `equipment.mainHand` already gives the boss/minion the authentic,
unpredictable vanilla smash-attack mechanic for free (mobs holding a mace get this
automatically, same as players) — no config needed for that. Use `wind_charge` when you
want a tunable, safe-by-default jump-slam instead; use a real mace when you want the raw
vanilla mechanic. The two can be combined (equip a mace *and* use this ability) or used
independently.

| Param | Default | Description |
|-------|---------|-------------|
| `damage` | `8.0` | Flat damage dealt on landing, regardless of held item. |
| `fallDamagePerBlock` | `0.0` | Optional bonus damage per block fallen (peak height to landing), mimicking vanilla mace fall-scaling without needing the real item. `0` = disabled. |
| `maxFallBonus` | `20.0` | Cap on the fall-distance bonus above, so `fallDamagePerBlock` can't one-shot players by accident. |
| `radius` | `3.0` | AoE radius of the landing slam. |
| `knockback` | `1.1` | Horizontal "wind burst" push on hit entities. |
| `launchPower` | `0.7` | Vertical "wind burst" launch on hit entities. |
| `jumpPower` | `1.0` | Vertical velocity of the boss's own leap. |
| `horizontalSpeed` | `0.5` | Horizontal velocity toward the target while airborne. |
| `selfNoFallDamage` | `true` | Whether the boss takes no fall damage from its own leap. |
| `minRange` | `3.0` | Minimum distance to target before this can trigger. |
| `maxRange` | `12.0` | Maximum distance to target before this can trigger. |

```json
{
  "type": "wind_charge",
  "cooldownTicks": 140,
  "params": {
    "damage": 10.0,
    "fallDamagePerBlock": 1.5,
    "maxFallBonus": 18.0,
    "radius": 3.5,
    "knockback": 1.3,
    "launchPower": 0.8,
    "jumpPower": 1.1,
    "taunt": "&b&lBrace yourself!"
  }
}
```

> **1.20.1 note:** the mace item and its vanilla smash mechanic don't exist on 1.20.1 (added
> in 1.21). `wind_charge` itself works identically there — jump/slam/knockback are entirely
> our own code — only the particle/sound flavor differs (no Gust particles pre-1.21).

---

### `earthquake`

The boss stomps, then a crack runs along the ground toward its target and launches every player it passes under. The direction is locked when the stomp ends, so players can sidestep it. The crack climbs 1-block steps, follows drops of up to 4 blocks, and stops at taller walls, deeper drops or unloaded chunks. The boss does not move or attack until the crack ends (about 4 s at the defaults), and the cast fails if it is not standing near the ground. No blocks are changed.

Only survival and adventure players are hit, each at most once per cast. Creative and spectator players, and anyone the boss's friendly-fire settings protect, are ignored.

| Param | Default | Description |
|-------|---------|-------------|
| `range` | `20.0` | The target must be within this many blocks of the boss to start the cast. |
| `length` | `16.0` | How far the crack travels, in blocks. |
| `width` | `3.0` | Players within half this distance of the crack are hit. Must be above 0. |
| `speed` | `0.4` | Blocks the crack moves per tick (at least 0.05). |
| `windupTicks` | `40` | Stomp before the crack starts (at least 1). |
| `damage` | `8.0` | Damage per player as a normal mob attack, so armor applies. Ability multipliers apply. `0` = launch only. |
| `launchPower` | `0.9` | Upward launch speed. The player keeps their sideways speed. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the stomp starts. `&` colour codes work. |

```json
{ "type": "earthquake", "cooldownTicks": 160, "params": { "length": 20, "damage": 9, "taunt": "&6The ground splits!" } }
```

---

### `doom_mark`

Marks one player with a ring over their head and a ticking sound that speeds up. It marks the boss's target if that is a valid player in range, otherwise a random one, and needs no line of sight to start. When the countdown ends, the mark goes off only if the boss can see the player and the player is within `range` x 1.5. Only that final moment counts: getting out of sight or far enough away before it ends makes it fade, and stepping back into view just before the end still gets you hit. The boss keeps fighting during the countdown, and the cooldown starts once the mark resolves.

Only survival and adventure players can be marked, and the boss's friendly-fire settings apply. The mark is dropped silently (no damage, no message) if the player dies, respawns, logs out, changes dimension or switches to creative or spectator.

| Param | Default | Description |
|-------|---------|-------------|
| `range` | `24.0` | How far from the boss a player can be marked. |
| `delayTicks` | `60` | Countdown before the mark goes off (at least 1). |
| `damage` | `20.0` | Magic damage when it goes off, so armor does not reduce it (Resistance and Protection still do). Ability multipliers apply. |
| `warnMessage` | none | Optional chat message to the marked player, e.g. `"&4Break line of sight!"`. |
| `escapeMessage` | `&7The mark fades.` | Sent to the player when the mark fades. Empty = none. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the mark is placed. `&` colour codes work. |

```json
{ "type": "doom_mark", "cooldownTicks": 240, "params": { "delayTicks": 80, "damage": 24, "taunt": "&4You cannot hide." } }
```

---

### `bone_cage`

Traps players in a ring of bone particles around the spot where they stood when it was cast. The cage does not follow them. Caged players are slowed, and anyone who walks, sprints, pearls or is knocked past the wall is pushed back inside and hurt. The wall has no height limit, even though the particles stop about 3 blocks up, so jumping or flying does not get you out. The boss walks in and out freely and keeps fighting.

It casts as soon as a survival or adventure player is within `range`, even if the boss has no target, and the boss's friendly-fire settings apply. A cage breaks early if its player dies, logs out, changes dimension or switches to creative or spectator. All cages break when the boss dies or the time runs out.

| Param | Default | Description |
|-------|---------|-------------|
| `range` | `16.0` | Players within this many blocks of the boss can be caged. |
| `radius` | `2.5` | Cage radius (at least 1). |
| `durationTicks` | `80` | How long the cages last (at least 1). |
| `wallDamage` | `4.0` | Magic damage each time a player is pushed back in, at most once per 10 ticks per player. Ability multipliers apply. `0` = none. |
| `slowness` | `1` | Slowness amplifier (`0` = Slowness I, `1` = Slowness II, below `0` = off). |
| `maxTargets` | `1` | Players caged per cast (at least 1): the boss's target first, then the nearest. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when it casts. `&` colour codes work. |

```json
{ "type": "bone_cage", "cooldownTicks": 220, "params": { "maxTargets": 2, "radius": 3, "wallDamage": 5 } }
```

---

## Minion System

Minions are defined as `.json` files in `config/fiw_bosses/minions/`. They can have their own stats, skins, equipment, abilities, loot, and AI behavior. Bosses reference minions by `minionId` in their phase's `minions` array.

### Minion Definition Fields

```json
{
  "id": "shadow_guard",
  "displayName": "&8Shadow Guard",
  "baseEntity": "custom",
  "renderEntity": "minecraft:skeleton",
  "health": 40.0,
  "armor": 4.0,
  "speed": 0.28,
  "attackDamage": 6.0,
  "knockbackResistance": 0.0,
  "movement": "normal",
  "skin": { "type": "player", "value": "Herobrine" },
  "equipment": {
    "mainHand": { "item": "minecraft:stone_sword" },
    "chest": { "item": "minecraft:chainmail_chestplate" }
  },
  "abilities": [
    { "type": "melee_slash", "cooldownTicks": 60, "params": { "damage": 5, "range": 3 } }
  ],
  "loot": [
    { "item": "minecraft:iron_nugget", "count": 3, "chance": 0.5 }
  ]
}
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `id` | string | **required** | Unique ID — used in boss phase `minionId` and `/boss minion spawn <id>` |
| `displayName` | string | id | Name shown above the minion. Supports `&` color codes |
| `baseEntity` | string | `"custom"` | `"custom"` = FIW custom minion with abilities/smart movement. Any registry ID (e.g. `"minecraft:zombie"`) = true vanilla/modded mob minion with limited customization |
| `renderEntity` | string | null | Visual-only disguise for custom minions. Only used when `baseEntity` is `"custom"`. The hitbox follows the disguise |
| `scale` | float | 1.0 | Custom minions only. Size of model and hitbox (0.0625-16). See [Size and hitbox](#size-and-hitbox) |
| `reach` | float | 0.0 | Custom minions only. Extra melee reach in blocks (0-16) |
| `health` | float | 40.0 | Max HP |
| `armor` | float | 0.0 | Armor points |
| `speed` | float | 0.3 | Move speed |
| `attackDamage` | float | 6.0 | Base melee damage |
| `knockbackResistance` | float | 0.0 | `0.0` = full knockback · `1.0` = immune |
| `movement` | string | `"normal"` | AI mode. Custom minions support the boss movement modes plus `follow_boss` and `static`; vanilla-base minions keep native mob AI |
| `skin` | object | Steve | Player skin. Only used when `baseEntity` is `"custom"` |
| `equipment` | object | none | Slots: `mainHand`, `offHand`, `head`, `chest`, `legs`, `feet` |
| `abilities` | array | [] | Same ability format as boss phases. Only used when `baseEntity` is `"custom"` |
| `loot` | array | [] | Drops on death. Same format as boss loot (including `minCount`/`maxCount` ranges) |
| `protection` | object | null | Incoming damage multipliers — same format as boss [Damage Protection](#damage-protection). Custom minions only |
| `faction` | string | null | Faction id — see [Factions](#factions). Custom minions only |
| `damageFactionAllies` | bool | false | Whether this minion's attacks can damage same-faction allies |
| `targetFactionAllies` | bool | false | Whether this minion's AI may target same-faction allies |
| `damageOwnGroup` | bool | false | Whether this minion can damage its owner boss and sibling minions |
| `fluid` | object | null | Water/lava behavior — see [Water & Lava Behavior](#water--lava-behavior). Custom minions only |
| `pathfinding` | string | settings.json | `"vanilla"` or `"shared"` — see [Path finding](#path-finding) |
| `teleportWhenStuck` | bool | true | A custom minion that makes no progress toward its target for `stuckSeconds` (blocked, boxed in, running in circles) teleports next to it; with no target it teleports back to its boss when more than 32 blocks away. Not used for `static`, `guard_point` and `sniper` movement |
| `stuckSeconds` | int | 5 | See `teleportWhenStuck` |

### Movement Modes

| Mode | Behavior |
|------|----------|
| `"normal"` / `"side"` | Smart chase + advancing close-range strafing |
| `"vanilla"` | Normal Minecraft pathing with no smart movement overlay |
| `"hit_and_run"` | Rushes into melee range, then retreats before re-engaging |
| `"guard_point"` | Stays near its spawn/apply point and returns if pulled away |
| `"phase_walk"` | Occasionally teleports to safe nearby ground around the target |
| `"hover"` | Floats and maintains spacing |
| `"sniper"` | Keeps range and retreats from close targets |
| `"berserk"` | Normal movement until low HP, then direct high-speed chase |
| `"follow_boss"` | Escorts the boss, attacks if enemies get close |
| `"static"` | Stays in place — only uses abilities (good for turrets/sentries) |

### Referencing Minions in Boss Phases

In any boss phase, add a `minions` array with `minionId` references:

```json
"phases": [
  {
    "hpThresholdPercent": 0.5,
    "abilities": [
      { "type": "summon_minions", "cooldownTicks": 200, "params": { "taunt": "&5Come, my guards!" } }
    ],
    "minions": [
      { "minionId": "shadow_guard", "count": 3, "maxAlive": 3, "spawnRadius": 5.0 }
    ]
  }
]
```

**Vanilla base minion** — uses a real mob (zombie, skeleton, etc.) but overrides stats, name, equipment, and loot:

```json
{
  "id": "armored_zombie",
  "displayName": "&2Armored Zombie",
  "baseEntity": "minecraft:zombie",
  "health": 60,
  "armor": 10,
  "attackDamage": 8,
  "equipment": {
    "mainHand": { "item": "minecraft:iron_axe" },
    "head": { "item": "minecraft:iron_helmet" }
  },
  "loot": [
    { "item": "minecraft:iron_ingot", "count": 1, "chance": 0.3 }
  ]
}
```

**Custom minion with vanilla look** — recommended when you want full FIW behavior but a vanilla mob model:

```json
{
  "id": "skeleton_duelist",
  "displayName": "&7Skeleton Duelist",
  "baseEntity": "custom",
  "renderEntity": "minecraft:skeleton",
  "health": 55,
  "movement": "hit_and_run",
  "equipment": {
    "mainHand": { "item": "minecraft:iron_sword" }
  },
  "abilities": [
    { "type": "dodge", "cooldownTicks": 80, "params": { "taunt": "&7Too slow." } }
  ]
}
```

> **Note:** True vanilla base minions keep their native AI (zombies still break doors, skeletons still shoot arrows). They are useful, but they are kinda not customizable compared with `baseEntity: "custom"`. Smart movement modes, skins, and custom abilities only work with custom minions.

### Minion Behavior

- Minions **never attack their owner boss** or sibling minions from the same boss (unless the attacker sets `damageOwnGroup: true`)
- Minions with a `faction` also **never hurt same-faction allies** (see [Factions](#factions))
- Minions **don't have a boss bar**
- Minions **don't auto-despawn** but can be killed with `/boss minion kill`
- Minions **drop their own loot** (not the boss's loot table)
- Minions **persist across server restarts** via NBT

---

## Idle System

Bosses are persistent by default — they never despawn on their own unless configured, and do not regenerate HP automatically. The idle system lets you override this when no players are nearby.

**Trigger condition:** no alive, non-spectator, non-creative player within 64 blocks for `idleTimeout` ticks.

Idle timer is reset when:
- A player comes within 64 blocks
- The boss takes any damage

```json
{
  "idleTimeout": 6000,
  "idleAction": "despawn"
}
```

```json
{
  "idleTimeout": 3600,
  "idleAction": "heal",
  "idleHealAmount": 3.0,
  "idleHealInterval": 40
}
```

| Field | Default | Description |
|-------|---------|-------------|
| `idleTimeout` | -1 | Ticks before idle action triggers. `-1` = disabled (default — no idle behavior) |
| `idleAction` | `"despawn"` | `"despawn"` removes the entity; `"heal"` gradually restores HP |
| `idleHealAmount` | 2.0 | HP healed per interval |
| `idleHealInterval` | 40 | Ticks between each heal tick (40 = 2 s) |

> Ticks reference: 20 ticks = 1 second · 600 ticks = 30 s · 1200 ticks = 1 min · 6000 ticks = 5 min

---

## Arena Leash

A boss pulled too far from where it spawned resets: it teleports home, heals to full,
goes back to phase 1, ends any rage, and the fight ledger is cleared — nobody earns loot
for the abandoned attempt.

```json
"arena": { "radius": 32, "minionsOnReset": "despawn" }
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `radius` | number | 0 | Blocks from the spawn point. `0` = no leash |
| `resetMessage` | string | `&7{boss}&7 retreats to its lair and recovers.` | Sent to players within 64 blocks. Empty = silent |
| `minionsOnReset` | string | `"despawn"` | The boss's own minions on reset: `"despawn"` (no loot) or `"teleport"` (brought to the boss) |

The spawn point is saved with the boss. Bosses spawned before 1.3.0 use the spot where they
were when the server first ran 1.3.0.

## Anti-Cheese

Bosses and minions **never break blocks**, and players may build during fights — protect
spawn points and altars with a claim mod. These options handle the classic cheeses:

```json
"antiCheese": {
  "stuck": {
    "seconds": 8,
    "escalation": [["teleport_to_target"], ["teleport_attack"], ["teleport_to_target", "rage:trapped"]]
  },
  "destroyVehicles": true,
  "vehicleRage": "boated",
  "ignoreSlowBlocks": { "blocks": { "minecraft:powder_snow": false } }
}
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `stuck` | object | off | Stuck detection (opt-in — add the block to enable it). See below |
| `destroyVehicles` | bool | true | A boss or custom minion put in a boat or minecart dismounts and destroys it at once |
| `vehicleRage` | string | null | Rage to start when that happens (see [Rages](#rages--enrage-timer)) |
| `ignoreSlowBlocks` | object | off | Opt-in: cobwebs, powder snow, sweet berry bushes, honey, soul sand and other slowing blocks don't slow the boss. `blocks` maps a block id to `false` to keep that block's slowdown |

`ignoreSlowBlocks` only removes the slowdown. Damage from berry bushes or freezing still
applies — use [Damage Protection](#damage-protection) (`"minecraft:sweet_berry_bush": 0`,
`"freezing": 0`) if you want the boss immune.

### Stuck detection

The boss is stuck when it has a target more than 3 blocks away but stayed within `radius`
blocks for `seconds`. Never checked for `guard_point`/`static` movement, before the fight
starts or during pre-death dialogue.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `enabled` | bool | true | Turn it off without deleting the block |
| `seconds` | int | 8 | How long the boss must stay in place |
| `radius` | number | 1.5 | How far it may move and still count as stuck |
| `actions` | array | `["teleport_to_target"]` | Run every time the boss gets stuck |
| `escalation` | array of arrays | null | Actions per occurrence (1st, 2nd, 3rd...; the last entry repeats). Overrides `actions` |
| `teleportAttackMultiplier` | float | 1.0 | Damage of `teleport_attack`'s strike, as a multiple of the boss's melee damage |
| `despawnMessage` | string | `&c{boss}&c was stuck and vanished.` | Sent when `despawn` runs |

Actions: `teleport_to_target` (to free ground next to the target, or onto it when boxed in),
`teleport_attack` (teleport + an immediate melee strike), `teleport_home`, `heal` (full),
`reset` (same as the arena leash), `despawn` (removed with no loot), `rage:<name>`. To have a
stuck boss use specific abilities, combine `teleport_to_target` with a rage that lists them.

## Rages & Enrage Timer

A rage is a phase triggered by behavior instead of HP: stuck detection (`rage:<name>`),
`antiCheese.vehicleRage`, or the enrage timer (`afterSeconds`). While a rage is active, every
phase field it sets — `abilities`, `speedMultiplier`, the three damage multipliers,
`equipment`, `protection`, `transitionMessage`/`Sound`/`Particle` — overrides the current HP
phase. HP phases keep advancing underneath. A new rage replaces the active one;
re-triggering the same rage refreshes its timer.

```json
"rages": {
  "trapped": { "durationSeconds": 30, "extraHealthPercent": 25, "bossBarColor": "RED",
               "transitionMessage": "&4You can't hide!",
               "abilities": [ { "type": "blink_strike", "cooldownTicks": 60, "params": { "damage": 8 } } ] },
  "timer":   { "afterSeconds": 300, "damageMultiplier": 1.5, "bossBarColor": "WHITE" }
}
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `durationSeconds` | int | 0 | How long it lasts. `0` = until the fight ends or the boss resets |
| `afterSeconds` | int | 0 | Enrage timer: start this rage automatically this long after the fight started (first damage dealt). Restarts when the fight is reset or the boss heals back to full |
| `extraHealthPercent` | float | 0 | Raises max health by this percent while active |
| `healPercent` | float | 0 | Heals this percent of max health when it starts |
| `bossBarColor` | string | null | Boss bar color while active |
| *any phase field* | | | Overrides the current HP phase while active |

`/boss rage <targets> start <name>` and `/boss rage <targets> end` let admins test rages.
Active rages survive restarts.

Full example: [`examples/anticheese/rift_sentinel.json`](examples/anticheese/rift_sentinel.json).

## Summoning & Altars

Players can start a boss themselves by right-clicking with a summon item. Each `summon`
entry is one way to do it; a boss can have several (e.g. a normal key and a hard key).

```json
"summon": [
  {
    "item": "minecraft:blaze_rod",
    "name": "&6Ember Key",
    "altar": "minecraft:lodestone",
    "cooldownSeconds": 300,
    "message": "&e{player}&7 lit the altar. {boss}&7 awakens!"
  },
  { "toolId": "storm_core", "variant": "hard" }
]
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `item` | string | — | Vanilla item id that summons the boss. Ignored when `toolId` is set |
| `toolId` | string | — | Fiw Custom Items item id (needs Fiw Custom Items; not available on 1.20.1) |
| `name` | string | — | Optional exact item name (color codes ignored). Use it so only a renamed item works, not every copy of that item |
| `altar` | string | — | Optional block id. The item then only works when used on that block, and the boss appears on top of it |
| `consume` | bool | true | Use up one item on a successful summon (never in creative) |
| `cooldownSeconds` | int | 0 | Per-player wait before the same player can summon with this entry again |
| `variant` | string | — | Difficulty variant to spawn (see [Difficulty Variants](#difficulty-variants)) |
| `message` | string | — | Server-wide announcement. Placeholders: `{player}`, `{boss}` |

Where the boss appears: on top of the altar; without an altar, on the block the player
clicked; when used in the air, on the ground about 5 blocks in front of the player.

> Protect your altars with a claim mod (FTB Chunks or similar). FIW Bosses adds no
> build-protection zones.

## Spawn Limits

Limits for **player summons** (summon items and altars). Admin `/boss spawn`, command
blocks and Fiw Custom Items `run_command` items are never limited.

```json
"spawnLimits": { "maxAlive": 1, "cooldownSeconds": 1800 }
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `maxAlive` | int | 0 | Refuse a summon while this many of this boss are alive (counts bosses in unloaded chunks too). `0` = unlimited |
| `cooldownSeconds` | int | 0 | Server-wide wait between summons of this boss, by anyone |
| `aliveMessage` | string | `&c{boss}&c is already awake.` | Shown when `maxAlive` is reached |
| `cooldownMessage` | string | `&c{boss}&c can be summoned again in {time}.` | Shown during the global cooldown |
| `playerCooldownMessage` | string | `&cYou can summon {boss}&c again in {time}.` | Shown during a summon entry's per-player cooldown |

Placeholders: `{boss}`, `{alive}`, `{max}`, `{time}`. Cooldowns and living bosses are saved
in `config/fiw_bosses/data/spawns.json`, so they survive restarts.

`/boss limits <bossId>` shows the alive count and remaining cooldown; `/boss limits <bossId>
reset` clears the cooldowns and re-counts the bosses that are loaded right now (use it if
a boss was deleted by a world edit).

## Difficulty Variants

Named variants of a boss. The summon item (or `/boss spawn <id> variant <name>`) picks one;
the boss keeps its variant through restarts.

```json
"variants": {
  "hard": {
    "displayName": "&4&lEmber Warden &c[Hard]",
    "healthMultiplier": 2.0,
    "damageMultiplier": 1.5,
    "lootMultiplier": 2.0
  }
}
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `displayName` | string | — | Name override for the nameplate and boss bar |
| `healthMultiplier` | float | 1.0 | Scales max health |
| `damageMultiplier` | float | 1.0 | Scales all damage the boss deals |
| `meleeDamageMultiplier` | float | 1.0 | Scales melee hits only |
| `abilityDamageMultiplier` | float | 1.0 | Scales ability hits only |
| `lootMultiplier` | float | 1.0 | Scales loot counts (`count`, `minCount`, `maxCount`; at least 1). `unique` drops stay single |
| `loot` | array | — | Loot table that replaces the boss's own loot for this variant |

Variant multipliers stack with phase multipliers. Raid rewards use the variant's health
for `minDamagePercent`.

Full example: [`examples/summon/ember_warden.json`](examples/summon/ember_warden.json).

## Spawn Affixes

Every time the boss spawns it rolls random affixes from a pool: a word in front of its name
and a stat change, so the same boss plays a little differently each time. They roll on every
spawn route (`/boss spawn`, summon items, schedules) and the boss keeps them through restarts
and `/boss reload`.

```json
"affixes": {
  "chance": 0.75,
  "count": 1,
  "pool": [
    { "id": "swift", "weight": 3 },
    { "id": "armored", "weight": 2 },
    { "id": "thundering", "name": "&eThundering", "abilityDamageMultiplier": 1.25,
      "abilities": [ { "type": "chain_lightning", "cooldownTicks": 160, "params": { "damage": 6.0 } } ] }
  ]
}
```

A spawned boss with the `armored` affix is called **Armored Storm Sentinel**.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `chance` | float | 1.0 | Chance (0-1) that a spawn gets any affixes at all |
| `count` | int | 1 | How many different affixes one spawn rolls (at most the pool size; never the same affix twice) |
| `pool` | array | — | The affixes to pick from, by `weight` |
| `nameFormat` | string | `{affixes} {name}` | Name with affixes: `{affixes}` = the rolled names, `{name}` = the boss's own name. For example `{name} the {affixes}` |

Each affix in the pool:

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `id` | string | — | Required. Must not contain `,` |
| `name` | string | — | Shown before the boss name (color codes work) |
| `weight` | float | 1.0 | Relative chance to be picked; `0` never picks it |
| `healthMultiplier` | float | 1.0 | Scales max health |
| `damageMultiplier` | float | 1.0 | Scales all damage the boss deals |
| `meleeDamageMultiplier` | float | 1.0 | Scales melee hits only |
| `abilityDamageMultiplier` | float | 1.0 | Scales ability hits only |
| `speedMultiplier` | float | 1.0 | Scales movement speed |
| `armorBonus` | float | 0 | Added to the boss's `armor` |
| `lootMultiplier` | float | 1.0 | Scales loot counts like a variant's. `unique` drops stay single |
| `abilities` | array | — | Extra abilities the boss uses in every phase (and every rage that lists its own abilities) |

**Shared affixes.** Define an affix once in `settings.json` under `"affixes"` (keyed by id) and
list just its `id` (and maybe a `weight`) in each boss's pool. Anything the pool entry sets
itself wins over the shared definition:

```json
"affixes": {
  "swift": { "name": "&bSwift", "speedMultiplier": 1.35 },
  "armored": { "name": "&7Armored", "armorBonus": 8, "healthMultiplier": 1.25, "lootMultiplier": 1.5 }
}
```

How affixes combine:

- Affix multipliers stack with variant and phase multipliers. A **Hard** variant with the
  **Armored** affix gets both health multipliers.
- With a `variant`, the variant's name comes first and the affix words go in front of it.
- Raid rewards use the boss's final health, after affixes, for `minDamagePercent`.
- Kill records, lockouts and limits still count by boss id, so an **Armored Storm Sentinel**
  and a plain one share them.
- A boss already alive keeps the affixes it rolled. If an affix is later removed from both the
  pool and `settings.json`, that boss loses it on the next restart and the log says so.
- Admins can read what a boss rolled with `/data get entity <boss> BossAffixes`.

Full example: [`examples/affixes/storm_sentinel.json`](examples/affixes/storm_sentinel.json)
with the shared affixes in [`examples/settings.json`](examples/settings.json).

## Scheduled Spawns

Copy `examples/schedules/clockwork_guardian.json` into `config/fiw_bosses/bosses/` for a working interval schedule. It is a boss definition with its own `schedule` block; there is no separate schedules config folder.

World events: a boss spawns on its own at a set location, with server-wide countdown
broadcasts. At most one boss from a schedule is alive at a time — while the last one lives
(even in an unloaded chunk) the schedule skips its turn.

Put schedules in `settings.json` (`"schedules": [ ... ]`, each needs `id` and `boss`) or in
a boss file as `"schedule": { ... }` (id and boss default to that boss). If the same boss is
scheduled in both places, the boss file wins and the settings.json entry is ignored.
`/boss reload` and the console list every problem found.

```json
"schedules": [
  {
    "id": "nether_warden",
    "boss": "ember_warden",
    "variant": "hard",
    "times": ["18:00", "21:30"],
    "locations": [
      { "dimension": "minecraft:the_nether", "x": 120, "y": 70, "z": -40 },
      { "dimension": "minecraft:the_nether", "x": -300, "z": 210 }
    ],
    "announceSeconds": [600, 60, 10]
  }
]
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `id` | string | boss id in a boss file | Unique schedule name (used by `/boss schedule trigger`) |
| `boss` | string | — | Boss id (settings.json only) |
| `variant` | string | — | Difficulty variant to spawn |
| `enabled` | bool | true | Turn the schedule off without deleting it |
| `intervalMinutes` | int | 0 | Spawn every N minutes. Counted across restarts |
| `times` | array | — | Or spawn at these daily times (`"HH:mm"`, server timezone). Use **exactly one** of `intervalMinutes` / `times` — a schedule with both (or neither) is disabled |
| `locations` | array | — | `dimension` (default overworld), `x`, `z`, optional `y` (absent = top block). One is picked at random per spawn |
| `announceSeconds` | array | `[600, 60, 10]` | Countdown broadcasts, seconds before the spawn |
| `announceMessage` | string | `&e{boss}&e awakens in {time} at {x}, {y}, {z}!` | Placeholders: `{boss}` `{time}` `{x}` `{y}` `{z}` `{dimension}` |
| `spawnMessage` | string | `&6{boss}&6 has awakened at {x}, {y}, {z}!` | Same placeholders |

`/boss schedule list` shows every schedule and when it runs next; `/boss schedule trigger
<id>` spawns it now (unless its last boss is still alive). State is kept in
`config/fiw_bosses/data/schedules.json`.

> With `pause-when-empty-seconds` in `server.properties` (Minecraft 1.21.2+), an empty
> server stops ticking, so schedules wait too; a missed spawn happens as soon as someone joins.

## Loot

```json
"loot": [
  {
    "item": "minecraft:diamond_sword",
    "nbt": "{display:{Name:'{\"text\":\"Bone Cleaver\",\"color\":\"gold\",\"bold\":true,\"italic\":false}'},Enchantments:[{id:\"minecraft:sharpness\",lvl:5}]}",
    "count": 1,
    "chance": 0.15
  },
  { "item": "minecraft:diamond", "minCount": 10, "maxCount": 120, "chance": 0.5 },
  { "item": "minecraft:nether_star", "count": 1, "chance": 0.05 }
]
```

| Field | Default | Description |
|-------|---------|-------------|
| `item` | **required** | Registry ID (`"minecraft:diamond"`, `"mymod:item"`) |
| `nbt` | null | SNBT string for enchantments, custom names, etc. |
| `count` | 1 | Fixed drop count (ignored when a range is set) |
| `minCount` | null | Lower bound of a random drop count range |
| `maxCount` | null | Upper bound of a random drop count range |
| `chance` | 1.0 | Drop chance (`1.0` = always, `0.05` = 5%) |

**Count ranges:** set `minCount`/`maxCount` to roll a random amount each kill —
`"minCount": 10, "maxCount": 120` drops anywhere from 10 to 120 items. If only one bound is
given the other defaults to it. A `minCount` of `0` means the roll can drop nothing at all.
Amounts above a stack size are split into multiple stacks automatically (120 diamonds
drop as 64 + 56).

Extra fields used only in per-player mode (see [Raid Rewards](#raid-rewards-per-player-loot)):

| Field | Default | Description |
|-------|---------|-------------|
| `toolId` | null | A Fiw Custom Items item id instead of `item` (needs Fiw Custom Items) |
| `unique` | false | Rolled once for the whole raid and given to **exactly one** player — never duplicated |
| `damageLuck` | rewards value | Overrides `rewards.damageLuck` for this entry |
| `topRanks` | 0 | Only the top N damage dealers may get this entry. `0` = every eligible player |

---

## Raid Rewards (per-player loot)

Turns a boss into an MMO-style raid: everyone who really fought gets their **own** loot roll,
straight into their inventory — no scramble for a ground pile, no one player vacuuming it all.

```json
"rewards": {
  "lootMode": "per_player",
  "minDamagePercent": 2.0,
  "damageLuck": 0.5,
  "maxChance": 0.9,
  "commands": ["say {killer} slew the boss with {participants} raiders!"],
  "participantCommands": ["xp add {player} 30 levels"],
  "mvpCommands": ["give {player} minecraft:nether_star 1"]
},
"loot": [
  { "item": "minecraft:diamond", "minCount": 4, "maxCount": 12, "chance": 1.0 },
  { "item": "minecraft:enchanted_golden_apple", "chance": 0.5, "topRanks": 3, "damageLuck": 1.0 },
  { "toolId": "void_reaver", "unique": true, "chance": 1.0, "damageLuck": 0.7 }
]
```

| Field | Default | Description |
|-------|---------|-------------|
| `lootMode` | `"shared"` | `"shared"` = classic single ground drop. `"per_player"` = every eligible player rolls the loot table on their own |
| `minDamagePercent` | 5.0 | Damage (as % of the boss's max health) a player must deal to be eligible. Stops one-hit leeching |
| `damageLuck` | 0.0 | `0` = equal odds for everyone. `1` = chances scale with contribution (twice the average damage = twice the chance) |
| `maxChance` | 1.0 | Cap for luck-boosted chances (never lowers an entry's own `chance`) |
| `commands` | [] | Run once on death. Placeholders: `{boss}` `{killer}` `{mvp}` `{x}` `{y}` `{z}` `{participants}` |
| `participantCommands` | [] | Run once per eligible player. Placeholders: `{player}` `{damage}` `{percent}` `{rank}` + the above |
| `mvpCommands` | [] | Run once for the top damage dealer. Same placeholders as `participantCommands` |
| `lockoutHours` | 0 | Loot lockout: after earning rewards from this boss, a player gets no per-player loot and no participant/MVP commands from it for this many hours. They still appear in the fight summary and are told how long is left. `0` = off. Saved in `config/fiw_bosses/data/lockouts.json` |
| `lockoutPerVariant` | false | `false` = one lockout for the boss, shared by all its variants. `true` = each variant has its own |
| `lockoutMessage` | `&7You looted {boss}&7 recently. No rewards for another {time}.` | Sent to a locked-out participant |

> The lockout can't stop the classic `"shared"` ground drop (anyone can pick it up). Use
> `"per_player"` loot with `lockoutHours`.

**How the rolls work**
- Normal entries roll **independently for each eligible player** — two players can both get diamonds.
- `unique` entries roll their `chance` **once**; on success exactly one eligible player receives it
  (weighted by damage when luck is on). There is never a second copy — ideal for one-of-a-kind
  Fiw Custom Items weapons.
- `topRanks` restricts an entry to the top N damage dealers.
- Items go into the inventory; anything that doesn't fit drops at that player's feet and only
  they can pick it up. Each player gets a chat line listing their loot.

**Anti-abuse**
- Eligibility needs real damage dealt to the boss (`minDamagePercent`); standing nearby earns nothing.
- Players offline at the moment of death forfeit their roll.
- Rewards pay out exactly once per boss.
- `/boss kill` grants no raid rewards, commands or summary (in `shared` mode the classic ground
  drop still happens, as before).
- If the boss idle-heals back to full HP, the fight record resets — an abandoned attempt earns nothing.
- A command whose placeholder can't be filled (e.g. `{killer}` when the boss died to lava) is skipped.

The fight record (damage per player) is saved with the boss, so rewards survive a restart mid-fight.

---

## Fight Summary

An optional chat recap when a boss dies: killing blow, top damage (with share %), most damage
taken, who fell, unique drops, and fight time. Only real participants appear — a player who
never engaged the boss is never listed as "0 damage".

**Who counts as a participant:** anyone who damaged the boss, or anyone the boss targeted, while
within `combatTrackingRange` blocks of it. Damage taken and deaths are only recorded for those players.

**Who sees it:** every participant (wherever they are) plus players within `broadcastRange` of the boss.

Change it live (saved to `settings.json`, op level 2):

```text
/boss summary                         show current settings
/boss summary on | off
/boss summary top <1-10>
/boss summary show <damage|taken|deaths|drops|killer|duration> <true|false>
```

### Per-boss override

Any field in a boss's own `fightSummary` block wins over the global value; missing fields fall back
to it. Example — always on for this boss, damage ranking only:

```json
"fightSummary": {
  "enabled": true,
  "showDamageTaken": false,
  "showDeaths": false,
  "topCount": 5
}
```


---

## Global settings.json

Created on first start at `config/fiw_bosses/settings.json`. Applies to every boss; per-boss or per-minion values override global defaults where supported. A complete default example is in `examples/settings.json`.

```json
{
  "fightSummary": {
    "enabled": false,
    "showDamageDealt": true,
    "showDamageTaken": true,
    "showDeaths": true,
    "showUniqueDrops": true,
    "showKillingBlow": true,
    "showDuration": true,
    "topCount": 3,
    "broadcastRange": 64
  },
  "combatTrackingRange": 48,
  "showBossBarHealth": false,
  "webhooks": { "discord": "" },
  "pathfinding": "vanilla",
  "domainBreakSound": true,
  "domainBreakVolume": 50,
  "schedules": [],
  "affixes": {}
}
```

`affixes` is a shared affix library: bosses can list these by id in their own affix pool (see
[Spawn Affixes](#spawn-affixes)).

`showBossBarHealth` is the default for every boss's `bossBar.showHealth` (see [Boss Bar](#boss-bar)).

`domainBreakSound` turns the domain collapse sound on or off for every boss. `domainBreakVolume` sets its volume from `0` to `100` percent (default `50`); values outside that range are clamped. The sound carries 48 blocks. Both apply on `/boss reload`.

## Discord Webhooks

`webhooks.discord` is a Discord webhook URL that gets an embed on every rewarded boss kill:
boss name, killing blow, fight time, variant, top damage with share %, unique drops, and a
"New fastest kill!" footer when a record falls. It is sent in the background and never slows
the server. A boss can use its own channel or opt out:

```json
"webhook": { "discord": "https://discord.com/api/webhooks/..." }
"webhook": { "enabled": false }
```

> Never post a webhook URL in an issue or a log — anyone with it can post to your channel.

## Path finding

`pathfinding` (settings.json default, overridable per boss and per minion) picks how bosses
and custom minions find their way:

| Mode | Behavior |
|------|----------|
| `vanilla` | Default. Plain Minecraft path finding, unchanged |
| `shared` | For big minion swarms: re-plans less often when the target is far (every ¼ s within 16 blocks, 1 s within 32, 2 s beyond), and entities chasing the same target with the same hitbox and water handling reuse a path a squad-mate found in the last second, joining it at the nearest node. Entities too far from that path search on their own |

## Kill Records

Every rewarded kill updates `config/fiw_bosses/data/records.json`: total kills, fastest kill
(and who was in that fight), the most damage one player dealt in a single fight, and kills
per player. `/boss stats` lists every boss; `/boss stats <bossId>` shows one boss's records
and its top 5 players. Variants share their boss's records.


---

## Pre-Fight Activation & Dialogue

Bosses can start **passive and immortal** — they do nothing until a player right-clicks them. Once triggered, the boss delivers a configurable pre-fight dialogue, then enters combat. A separate **pre-death dialogue** can hold the boss at 1 HP to deliver final words before dying. Both systems are optional.

### Pre-fight dialogue

```json
{
  "preFightDialogue": [
    "&6You dare challenge me?",
    "&ePrepare yourself, mortal.",
    "&cDIE!"
  ],
  "dialogueLineDelay": 60
}
```

| Field | Default | Description |
|-------|---------|-------------|
| `preFightDialogue` | `[]` | Lines sent to all nearby players in order. Empty = boss activates instantly on spawn (no right-click needed) |
| `dialogueLineDelay` | 60 | Ticks between each line (60 = 3 s) |

- While dialogue is playing the boss is **immortal and passive** (no attacks, no damage)
- Combat starts automatically after the last line plays
- If the list is empty the boss activates at spawn — no right-click required

### Pre-death dialogue

```json
{
  "preDeathDialogue": [
    "&7...impossible.",
    "&8I will... return..."
  ],
  "preDeathDialogueDelay": 40
}
```

| Field | Default | Description |
|-------|---------|-------------|
| `preDeathDialogue` | `[]` | Lines sent when the boss would die. Empty = no pre-death sequence |
| `preDeathDialogueDelay` | 40 | Ticks between each line (40 = 2 s) |

- On what would be a lethal hit the boss is held at **1 HP**, becomes invulnerable, and stops attacking
- Lines play in order; the boss actually dies after the last one
- If the list is empty the boss dies normally with no interruption

---

## Behavior Notes

**Aggro**
- Targets the nearest player on spawn
- Every 5–15 seconds: 40% chance to switch to a random nearby player
- When hit by a non-targeted player: 35% chance to switch to them (revenge)

**Movement**
- Bosses default to `movement: "side"`, which circles sideways at 2–7 blocks from target
- `movement: "vanilla"` disables the smart movement overlay
- Smart movement is automatically suppressed while any ability that locks movement is running (beam, slam, arc_slash, charge, etc.)
- `phase_walk` uses collision-checked landings and fizzles the reposition if no safe space exists

**Goal Priority**
- Ability goals fire before basic melee — they are never interrupted mid-cast
- Multiple abilities share priority slots 1–5; basic melee is at priority 6

**Persistence**
- Bosses never despawn on their own unless configured. Idle and anti-cheese `despawn` actions can remove them; arena leash resets return them home and reset the fight. Removing a config and reloading removes its bosses.
- Phase index is saved to NBT and restored on world reload
- Deleting a boss config and running `/boss reload` removes the entity from the world
