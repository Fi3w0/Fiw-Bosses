Every field you can put at the top level of a boss file, with its default and a link to the page that explains it. Only `id` is required to be loaded, but a boss with no `phases` stands still, so see [Your First Boss](Your-First-Boss).

Times written in "ticks" in this table are real game ticks: `20` is 1 second. Ability timings follow a different rule, explained on [Abilities](Abilities). Unknown keys do not break anything, they are ignored, and `/boss validate` points them out with a "did you mean" hint.

> [!TIP]
> You do not need to learn every field. Start from [Your First Boss](Your-First-Boss), then come back here when you want to change one thing and need to know what it is called.

## Quick example

A boss that sets one field from each group below, and leaves the rest at their defaults:

```json
{
  "id": "stone_warden",
  "displayName": "&8&lStone Warden",
  "health": 500,
  "armor": 10,
  "scale": 1.5,
  "renderEntity": "minecraft:iron_golem",
  "movement": "guard_point",
  "phases": [ { "hpThresholdPercent": 1.0 } ],
  "loot": [ { "item": "minecraft:iron_ingot", "count": 16 } ],
  "idleTimeout": 6000
}
```

It is a 500 HP iron golem look-alike, one and a half times normal size, that guards the spot where it found you, drops iron, and despawns after 5 minutes with nobody near.

## Identity and body

| Field | Type | Default | What it does |
|-------|------|---------|--------------|
| `id` | string | none, required | Unique name used in commands. Letters, digits and `_ . + -` only. A file without it is skipped. |
| `displayName` | string | none | Name above the head and on the boss bar. `&` colour codes work, see [Text and Boss Bar](Text-and-Boss-Bar). Blank if missing. |
| `health` | number | `200.0` | Maximum HP. Above 1024 works too, see [Phases](Phases#health-above-1024). Zero or less is warned about and the boss may die at once. |
| `armor` | number | `0.0` | Armor points. An iron chestplate is about 8. Vanilla caps it at 30. |
| `attackDamage` | number | `10.0` | Damage of the plain melee hit, before phase multipliers. `0` makes a harmless melee. Abilities have their own `damage`. |
| `knockbackResistance` | number | `0.5` | `0` takes full knockback, `1` takes none. |
| `speed` | number | `0.3` | Walking speed. A player walks at about `0.1` and sprints at `0.13`. See [Movement](Movement). |
| `movement` | string | `"side"` | Movement style. See [Movement](Movement). |
| `pathfinding` | string | settings value | `"vanilla"` or `"shared"`. Empty uses the server wide default. See [Path Finding](Path-Finding). |
| `reach` | number | `0.0` | Extra melee reach in blocks, 0 to 16. See [Looks](Looks#scale-and-reach). |
| `scale` | number | `1.0` | Size of model and hitbox, `0.0625` to `16`. See [Looks](Looks#scale-and-reach). |

## Looks

| Field | Type | Default | What it does |
|-------|------|---------|--------------|
| `baseEntity` | string | `"custom"` | `"custom"` for the FIW body, or a mob id such as `minecraft:zombie` to look and size like that mob. See [Looks](Looks#renderentity-and-baseentity). |
| `renderEntity` | string | none | Same as above but wins over `baseEntity`. |
| `skin` | object | player `Steve` | Player skin, from a player name or a `.png` file. See [Looks](Looks#skin). |
| `bossBar` | object | red, `PROGRESS` | Boss bar colour and style. See [Text and Boss Bar](Text-and-Boss-Bar#boss-bar). |
| `equipment` | object | none | Held items and armor. See [Equipment](Equipment). |

## Fight

| Field | Type | Default | What it does |
|-------|------|---------|--------------|
| `phases` | list | empty | The fight stages and their abilities. See [Phases](Phases). A boss with no phase has no behavior. |
| `protection` | object | none | Incoming damage multipliers by weapon or damage type. See [Damage Protection](Damage-Protection). |
| `faction` | string | none | Boss and minions sharing a faction are allies. See [Factions](Factions). |
| `damageFactionAllies` | true/false | `false` | May this boss's attacks hurt allies of its faction. See [Factions](Factions). |
| `targetFactionAllies` | true/false | `false` | May this boss target or retaliate against allies of its faction. See [Factions](Factions). |
| `damageOwnGroup` | true/false | `false` | May this boss's attacks hurt its own minions. See [Factions](Factions). |
| `fluid` | object | none (vanilla) | Water and lava behavior. See [Water and Lava](Water-and-Lava). |
| `rages` | object | none | Named phase overrides. See [Rages and Enrage](Rages-and-Enrage). |
| `antiCheese` | object | defaults | Stuck detection, boats, slow blocks. See [Anti-Cheese](Anti-Cheese). |
| `arena` | object | none | Reset the boss if it is pulled too far away. See [Arena Leash](Arena-Leash). |

## Rewards

| Field | Type | Default | What it does |
|-------|------|---------|--------------|
| `loot` | list | empty | Items dropped on death. See [Loot](Loot). |
| `rewards` | object | none | Per player loot, unique drops, reward commands. See [Raid Rewards](Raid-Rewards). |
| `fightSummary` | object | none | Per boss override of the chat summary after a kill. See [Fight Summary](Fight-Summary). |
| `webhook` | object | none | Discord message for this boss. See [Discord Webhooks](Discord-Webhooks). |

## Starting the boss

| Field | Type | Default | What it does |
|-------|------|---------|--------------|
| `summon` | list | none | Items and altars players use to start the boss. See [Summoning and Altars](Summoning-and-Altars). |
| `spawnLimits` | object | none | Maximum alive and cooldown for player summons. See [Spawn Limits](Spawn-Limits). |
| `schedule` | object | none | Spawn this boss on a timer. See [Schedules](Schedules). |
| `variants` | object | none | Named difficulty versions. See [Variants](Variants). |
| `affixes` | object | none | Random extras rolled at each spawn. See [Affixes](Affixes). |
| `preFightDialogue` | list of text | empty | Lines spoken before the fight. Non-empty means the boss waits for a right-click. See [Dialogue](Dialogue). |
| `dialogueLineDelay` | whole number | `60` | Ticks between those lines, `60` is 3 s. |
| `preDeathDialogue` | list of text | empty | Lines spoken when the boss would die. See [Dialogue](Dialogue#pre-death-dialogue). |
| `preDeathDialogueDelay` | whole number | `40` | Ticks between those lines, `40` is 2 s. |

## Idle

| Field | Type | Default | What it does |
|-------|------|---------|--------------|
| `idleTimeout` | whole number | `-1` | Ticks with no player nearby before the idle action. `0` or less turns it off. See [Idle](Idle). |
| `idleAction` | string | `"despawn"` | `"despawn"` or `"heal"`. |
| `idleHealAmount` | number | `2.0` | HP per heal step when healing. |
| `idleHealInterval` | whole number | `40` | Ticks between heal steps, `40` is 2 s. |

## Field notes

A few fields work in ways the table cannot say in one line.

- **`health` and `armor`** are separate dials. Health is how long the fight lasts, armor is how much each hit is worth. Raise `health` first, then add `armor` or [Damage Protection](Damage-Protection) for specific weapons.
- **`attackDamage` and `speed`** set the pressure of the plain melee. Abilities add on top. A boss that is mostly abilities can use a low `attackDamage` (or `0`) so its basic hit never feels like the real attack.
- **`knockbackResistance`** at `1` means a boss that cannot be pushed, which also takes away the "knock it into a corner" counterplay. `0.5` (the default) is a good middle.
- **`pathfinding`** is how the boss finds a route to its target. Leave it empty to use the server wide default, see [Path Finding](Path-Finding).
- **The `damage...` and `target...` flags** are only read from the attacker, see [Factions](Factions).
- **Fields in other groups** (`summon`, `schedule`, `variants`, `affixes`, `rewards`) are covered on their own pages and are all optional.

## Examples

**Tank.** Huge HP, hard to push, slow, hits hard but rarely.

```json
{
  "id": "tank",
  "displayName": "&7Tank",
  "health": 1200,
  "armor": 12,
  "attackDamage": 16,
  "knockbackResistance": 1.0,
  "speed": 0.2,
  "phases": [ {} ]
}
```

**Glass cannon.** Low HP, fast, deadly. Pair it with a long phase list so it stays interesting.

```json
{
  "id": "glass_cannon",
  "displayName": "&bGlass Cannon",
  "health": 150,
  "armor": 0,
  "attackDamage": 14,
  "knockbackResistance": 0.0,
  "speed": 0.36,
  "movement": "hit_and_run",
  "phases": [ {} ]
}
```

**Disguised boss with its own bar.** Looks like a zombie, twice the size, with a green notched bar.

```json
{
  "id": "giant_zombie",
  "displayName": "&2Giant Zombie",
  "renderEntity": "minecraft:zombie",
  "scale": 2.0,
  "bossBar": { "color": "GREEN", "overlay": "NOTCHED_12" },
  "phases": [ {} ]
}
```

**Talkative boss that heals when ignored.** Speaks first, and heals if players leave.

```json
{
  "id": "old_wizard",
  "displayName": "&dOld Wizard",
  "preFightDialogue": [ "&d[Old Wizard] &fYou should not have come." ],
  "idleTimeout": 1200,
  "idleAction": "heal",
  "idleHealAmount": 5.0,
  "idleHealInterval": 20,
  "phases": [ {} ]
}
```

> [!WARNING]
> A key that is not in this page is ignored without breaking the boss. If a setting does nothing, check its spelling: `/boss validate` points out unknown keys with a "did you mean" hint.

## Minimal template

```json
{
  "id": "template_boss",
  "displayName": "&cTemplate",
  "health": 200,
  "armor": 0,
  "attackDamage": 10,
  "knockbackResistance": 0.5,
  "speed": 0.3,
  "movement": "side",
  "scale": 1.0,
  "bossBar": { "color": "RED", "overlay": "PROGRESS" },
  "skin": { "type": "player", "value": "Steve" },
  "phases": [ { "hpThresholdPercent": 1.0, "abilities": [] } ],
  "loot": []
}
```

Minion files use many of the same fields, see [Minions](Minions).

---

**Works on:** every version and loader. `scale` is built on a synced value on 1.20.1 and a vanilla attribute on newer versions, with the same result. **See also:** [Your First Boss](Your-First-Boss) · [Phases](Phases) · [Config Files](Config-Files) · [Troubleshooting](Troubleshooting)
