A minion is a small mob a boss calls in to help during the fight. You define each one in its own file in `config/fiw_bosses/minions/`, then list it in a boss phase and give that boss the `summon_minions` ability.

<!-- diagram: circle radius=6.5 label="summon spread" -->
![Spawn spread](images/Minions-area.svg)

> [!TIP]
> Quickest start: copy the Quick example below into `config/fiw_bosses/minions/`, run `/boss reload`, then test it alone with `/boss minion spawn shadow_guard 3` before you wire it into a boss.

There are two kinds. A **custom minion** (`baseEntity` `"custom"`, the default) uses the FIW body, so it can have abilities, a skin or disguise, smart movement, protection and factions. A **vanilla-base minion** is a real mob such as a zombie with new stats, name and gear, but it keeps its normal AI and few of the other settings work on it.

## Quick example

A skeleton-looking guard with a sword, armor and a slash. It drops iron nuggets half the time. One JSON object per file. Files must sit directly in `minions/` (subfolders are ignored) and end in `.json`. `/boss reload` re-reads them.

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

## Fields

"Custom only" means the field is ignored for a vanilla-base minion. The sections after the table explain the settings that need more than a cell.

| Field | Default | What it does |
|-------|---------|--------------|
| `id` | none, required | Unique id. A file without one is skipped. Letters, digits and `_ . + -` only, because commands read it as one word. If two files share an id only one is loaded. |
| `displayName` | the id | Name above the minion. `&` colour codes work. A vanilla-base minion keeps the mob's own name when this is left out. |
| `baseEntity` | `"custom"` | `"custom"` or a registry id such as `"minecraft:zombie"`. An id that does not exist spawns nothing, without a message in game. |
| `renderEntity` | none | Custom only. A mob id the minion looks like. The hitbox follows that mob. |
| `scale` | `1.0` | Custom only. Size of model and hitbox, from `0.0625` to `16`. Values outside are clamped (a warning is logged). |
| `reach` | `0.0` | Custom only. Extra melee reach in blocks, `0` to `16`. Negative means `0`. |
| `health` | `40.0` | Max HP. `20` dies fast to a diamond sword, `100` is a mini-boss. A value of `0` or less logs a warning and the minion may die at once. |
| `armor` | `0.0` | Armor points. |
| `speed` | `0.3` | Movement speed. A walking player is about `0.1`, sprinting about `0.13`. Higher values catch players and make kiting impossible, lower values (`0.2`) make slow brutes. |
| `attackDamage` | `6.0` | Base melee damage per hit, reduced by player armor. Phase and variant multipliers of the owner boss do not apply to minions. |
| `knockbackResistance` | `0.0` | `0.0` takes full knockback, `1.0` takes none. Use `1.0` for tanks that must not be pushed off a choke point. |
| `movement` | `"normal"` | Custom only. See Movement below. An unknown value logs a warning and uses `"normal"`. |
| `skin` | Steve | Custom only. `{ "type": "player" or "file", "value": name or file, "slim": false }`. Same as a boss skin, see [Looks](Looks). |
| `equipment` | none | Slots `mainHand`, `offHand`, `head`, `chest`, `legs`, `feet`, each `{ "item", "nbt", "toolId" }`. Works for both kinds. `toolId` is described in [Fiw Custom Items](Fiw-Custom-Items). |
| `abilities` | `[]` | Custom only. Same format as boss abilities. See [Abilities](Abilities). `cooldownTicks` defaults to `60`, about 6 s. |
| `loot` | `[]` | Custom only. What it drops on death. See [Loot](Loot). |
| `protection` | none | Custom only. Damage multipliers, see [Damage Protection](Damage-Protection). |
| `faction` | none | Custom only. See [Factions](Factions). |
| `damageFactionAllies` | `false` | Custom only. Its attacks may hurt same-faction allies. |
| `targetFactionAllies` | `false` | Custom only. Its AI may target same-faction allies. |
| `damageOwnGroup` | `false` | Custom only. Its attacks may hurt its owner boss and sibling minions. |
| `fluid` | none | Custom only. Water and lava behaviour, see [Water and Lava](Water-and-Lava). |
| `pathfinding` | from `settings.json` | `"vanilla"` or `"shared"`. See [Path Finding](Path-Finding). Custom only. |
| `teleportWhenStuck` | `true` | Custom only. See Stuck minions below. |
| `stuckSeconds` | `5` | Custom only. Seconds without progress before a stuck minion teleports. Minimum `1`. |

### Custom or vanilla-base

Pick custom when you want abilities, loot, factions or a skin. Pick vanilla-base when you only want a tougher zombie with a name and gear, and the normal mob AI is fine.

#### What a vanilla-base minion uses

Only these fields: `baseEntity`, `displayName`, `health`, `armor`, `speed`, `attackDamage`, `knockbackResistance` and `equipment`. Everything else is ignored, including `loot`. A vanilla-base minion drops the normal loot of that mob, not the `loot` list. It also keeps its native AI (zombies break doors, skeletons shoot arrows) and is not part of the boss's own group, so `damageOwnGroup` and arena resets do not apply to it.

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
  }
}
```

When you want the full FIW behaviour with a vanilla look, use a custom minion with `renderEntity` instead:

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

## Movement

Custom minions accept every boss movement mode (`normal`, `side`, `vanilla`, `hit_and_run`, `guard_point`, `phase_walk`, `hover`, `sniper`, `berserk`, see [Movement](Movement)) plus two that only minions have:

| Mode | What it does |
|------|--------------|
| `follow_boss` | When the minion has no living target and is more than 3 blocks from its owner boss, it walks back until it is within 2 blocks. It re-plans the walk every 0.5 s. This only works for minions a boss summoned, since `/boss minion spawn` gives them no owner. |
| `static` | No smart movement and no random wandering. Use it for sentries that rely on abilities. The basic melee goal is still there, so a static minion may still walk toward a target it can path to. |

## Using minions in a boss

A minion only appears when its boss uses the `summon_minions` ability ([summon_minions](summon_minions)). List the minions in the phase next to the ability:

```json
{
  "hpThresholdPercent": 0.5,
  "abilities": [
    { "type": "summon_minions", "cooldownTicks": 200, "params": { "taunt": "&5Come, my guards!" } }
  ],
  "minions": [
    { "minionId": "shadow_guard", "count": 3, "maxAlive": 3, "spawnRadius": 5.0 }
  ]
}
```

| Field | Default | What it does |
|-------|---------|--------------|
| `minionId` | none | Id of a minion file. Takes priority over `entityType`. An id with no file is reported by `/boss validate` and spawns nothing. |
| `entityType` | none | Older form: a plain mob id such as `minecraft:skeleton`, spawned with no changes. Used only when there is no `minionId`. |
| `count` | `1` | How many to spawn per summon. |
| `maxAlive` | `4` | Cap on living minions, shared by every entry of the phase list. See [summon_minions](summon_minions). |
| `spawnRadius` | `5.0` | Minions appear 1.5 blocks away plus a random extra up to this many blocks. |

An entry with neither `minionId` nor `entityType` is reported by `/boss validate`.

## Examples

**Plain reinforcement.** A named vanilla zombie, no abilities. The easiest minion you can make: it is the `armored_zombie` file above, summoned like this.

```json
{
  "hpThresholdPercent": 0.7,
  "abilities": [ { "type": "summon_minions", "cooldownTicks": 300 } ],
  "minions": [ { "minionId": "armored_zombie", "count": 2, "maxAlive": 4 } ]
}
```

**Bodyguards that stay close.** `follow_boss` walks them back to the boss when no target is alive, and `knockbackResistance` keeps them in place. They hit hard but have to be killed first.

```json
{
  "id": "royal_guard",
  "displayName": "&6Royal Guard",
  "baseEntity": "custom",
  "renderEntity": "minecraft:wither_skeleton",
  "health": 70,
  "armor": 8,
  "speed": 0.26,
  "knockbackResistance": 0.8,
  "movement": "follow_boss",
  "equipment": { "mainHand": { "item": "minecraft:iron_sword" } },
  "abilities": [
    { "type": "melee_slash", "cooldownTicks": 50, "params": { "damage": 7, "range": 3 } }
  ],
  "loot": [ { "item": "minecraft:gold_nugget", "minCount": 2, "maxCount": 6 } ]
}
```

**Static sentry.** It never wanders and only attacks with its ability, so players learn to kill it from cover.

```json
{
  "id": "storm_turret",
  "displayName": "&bStorm Turret",
  "baseEntity": "custom",
  "renderEntity": "minecraft:iron_golem",
  "health": 30,
  "movement": "static",
  "abilities": [
    { "type": "chain_lightning", "cooldownTicks": 120, "params": { "damage": 5 } }
  ]
}
```

**Swarm in the last phase.** Many cheap minions with `"pathfinding": "shared"` set in their file so the server does not plan a route for each one. `count` of `4` and `maxAlive` of `10` refill the swarm as players kill it.

```json
{
  "hpThresholdPercent": 0.3,
  "abilities": [ { "type": "summon_minions", "cooldownTicks": 160, "params": { "taunt": "&2Swarm!" } } ],
  "minions": [ { "minionId": "swarm_bug", "count": 4, "maxAlive": 10, "spawnRadius": 7.0 } ]
}
```

## Rules while they live

- A custom minion never attacks its owner boss or sibling minions from the same boss, unless that minion sets `damageOwnGroup`.
- A minion with a `faction` never hurts same-faction allies unless `damageFactionAllies` is set.
- Minions have no boss bar and no phases, dialogue or idle timer.
- A minion never despawns by itself, and it stays after its boss dies. Remove them with `/boss minion kill`.
- A custom minion drops its own `loot` on the ground when it dies, never the boss's loot, and it never takes part in raid rewards, fight summaries or kill records.
- Custom minions are saved with the world. If a minion's file is gone when it loads, the minion is removed.
- An [arena leash](Arena-Leash) reset removes or recalls the boss's custom minions within 128 blocks of the boss.

### Stuck minions

With `teleportWhenStuck` on, a custom minion that has a target more than 3 blocks away and has not got at least 1.5 blocks closer for `stuckSeconds` seconds (blocked, boxed in or running in circles) teleports to free ground near the target. With no target, a minion more than 32 blocks from its owner boss teleports to it. The check runs once a second. It is skipped for `static`, `guard_point` and `sniper` movement.

## Commands

All need permission level 2.

```text
/boss minion list
/boss minion spawn <id> [count]
/boss minion kill <id>
/boss minion kill all
```

`spawn` places the minion at the command source's position. A minion made by command has no owner boss. `kill` still lets a custom minion drop its `loot`.

> [!WARNING]
> A `baseEntity` id that does not exist spawns nothing and says nothing in game. Run `/boss validate` after every new minion file, and check that the file sits directly in `minions/` (subfolders are ignored).

> [!NOTE]
> Minions stay after their boss dies. Players can farm a minion's `loot`, so keep it modest and put the good drops on the boss.

---

**Works on:** every version and loader. **See also:** [summon_minions](summon_minions) · [Phases](Phases) · [Factions](Factions) · [Loot](Loot)
