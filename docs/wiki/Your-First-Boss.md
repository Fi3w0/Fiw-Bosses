This page builds one boss from scratch, in six steps. You start with the smallest file that works and finish with a full fight: two phases, abilities, a skin, loot and a short speech. Every step shows the **whole file**, so you can copy it and test it before moving on.

> [!TIP]
> After each step, run `/boss reload`, then `/boss validate`, then `/boss kill first_boss` and `/boss spawn first_boss`. Killing the old one matters: a boss that is alive keeps the settings it spawned with.

## Where the file goes

Boss files live in the server's config folder:

```text
config/fiw_bosses/bosses/first_boss.json
```

The file name does not matter, only the `id` inside it does. Put the file directly in `bosses/`: subfolders are ignored. The file must end in `.json`. If `bosses/` does not exist yet, the mod creates it with an `example_boss.json` the first time it starts.

## Quick example

This is the whole boss for step 1. It is five lines and it already works:

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "phases": [ {} ]
}
```

## Step 1: the smallest working boss

Run `/boss reload`, then `/boss spawn first_boss`. You get a 200 HP boss that looks like a player (Steve), chases the nearest player and hits for 10 with its normal melee.

| Line | What it does |
|------|--------------|
| `"id": "first_boss"` | The name you type in commands. Letters, digits and `_ . + -` only, no spaces. Required: a file without an `id` is skipped. If two files use the same `id`, only one is loaded. |
| `"displayName": "&6&lFirst Boss"` | The name above its head and on the boss bar. `&6` is gold and `&l` is bold, see [Text and Boss Bar](Text-and-Boss-Bar). Not required, but without it the name is blank. |
| `"phases": [ {} ]` | One empty phase. A boss gets its chasing and attacking behavior from its current phase, so a boss with no phase at all just stands there (`/boss validate` warns about it). An empty phase `{}` uses every default: it starts at 100% HP, changes nothing and has no abilities. |

Everything else uses a default: 200 HP, speed `0.3`, 10 melee damage, no armor, no loot. All defaults are in [Boss Fields](Boss-Fields).

## Step 2: give it a body

Now set the numbers that make it feel like a boss and not a zombie with a name tag.

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "health": 300,
  "armor": 6,
  "attackDamage": 8,
  "knockbackResistance": 0.8,
  "speed": 0.28,
  "bossBar": { "color": "PURPLE", "overlay": "NOTCHED_10" },
  "phases": [ {} ]
}
```

| Line | What it does |
|------|--------------|
| `"health": 300` | Maximum HP. Any value works. |
| `"armor": 6` | Armor points. An iron chestplate is about 8, so `6` is light but noticeable. |
| `"attackDamage": 8` | Damage of the plain melee hit. |
| `"knockbackResistance": 0.8` | `0` takes full knockback, `1` takes none. At `0.8` players cannot easily push the boss around. |
| `"speed": 0.28` | Walking pace. A sprinting player is about `0.13`, so the boss is much faster than a player on foot. See [Movement](Movement). |
| `"bossBar"` | Purple bar with 10 notches. See [Text and Boss Bar](Text-and-Boss-Bar#boss-bar). |

## Step 3: add an ability

An ability is an attack or trick the boss uses on its own. Add one to the phase.

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "health": 300,
  "armor": 6,
  "attackDamage": 8,
  "knockbackResistance": 0.8,
  "speed": 0.28,
  "bossBar": { "color": "PURPLE", "overlay": "NOTCHED_10" },
  "phases": [
    {
      "hpThresholdPercent": 1.0,
      "abilities": [
        {
          "type": "melee_slash",
          "cooldownTicks": 40,
          "params": { "range": 4, "arc": 90, "damage": 8, "taunt": "&cFeel my blade!" }
        }
      ]
    }
  ]
}
```

| Line | What it does |
|------|--------------|
| `"hpThresholdPercent": 1.0` | This phase is active from 100% HP down. A second phase with `0.5` would take over at 50% HP, see step 4. |
| `"abilities": [ ... ]` | The list of abilities the boss may use in this phase. |
| `"type": "melee_slash"` | Which ability. A misspelled type is skipped and `/boss validate` suggests the right name. All types are on the [Abilities](Abilities) page. |
| `"cooldownTicks": 40` | Rest time after the ability ends before it can start again. `40` is about 4 s. If you leave it out it is `60`, about 6 s. |
| `"params": { ... }` | The ability's own settings. Each ability page lists them. Here: [melee_slash](melee_slash). Every setting has a default, so `"params": {}` is valid. |
| `"taunt"` | A chat line sent to players near the boss. `&c` colours it red. |

## Step 4: a second phase

Phases make a fight change as the boss gets hurt. Add a second phase that starts at 50% HP: faster, harder, with a new attack and a warning message.

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "health": 300,
  "armor": 6,
  "attackDamage": 8,
  "knockbackResistance": 0.8,
  "speed": 0.28,
  "bossBar": { "color": "PURPLE", "overlay": "NOTCHED_10" },
  "phases": [
    {
      "hpThresholdPercent": 1.0,
      "abilities": [
        {
          "type": "melee_slash",
          "cooldownTicks": 40,
          "params": { "range": 4, "arc": 90, "damage": 8, "taunt": "&cFeel my blade!" }
        }
      ]
    },
    {
      "hpThresholdPercent": 0.5,
      "speedMultiplier": 1.2,
      "damageMultiplier": 1.3,
      "transitionMessage": "&c&lThe First Boss roars!",
      "transitionSound": "minecraft:entity.wither.spawn",
      "abilities": [
        { "type": "melee_slash", "cooldownTicks": 30, "params": { "range": 4, "damage": 8 } },
        { "type": "aoe_smash", "cooldownTicks": 100, "params": { "radius": 5, "damage": 14 } }
      ]
    }
  ]
}
```

Abilities do not carry over between phases, which is why `melee_slash` is listed again. The full rules are on [Phases](Phases).

## Step 5: skin and loot

Give the boss a face and something to drop.

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "health": 300,
  "armor": 6,
  "attackDamage": 8,
  "knockbackResistance": 0.8,
  "speed": 0.28,
  "bossBar": { "color": "PURPLE", "overlay": "NOTCHED_10" },
  "skin": { "type": "player", "value": "Notch" },
  "phases": [
    {
      "hpThresholdPercent": 1.0,
      "abilities": [
        {
          "type": "melee_slash",
          "cooldownTicks": 40,
          "params": { "range": 4, "arc": 90, "damage": 8, "taunt": "&cFeel my blade!" }
        }
      ]
    },
    {
      "hpThresholdPercent": 0.5,
      "speedMultiplier": 1.2,
      "damageMultiplier": 1.3,
      "transitionMessage": "&c&lThe First Boss roars!",
      "transitionSound": "minecraft:entity.wither.spawn",
      "abilities": [
        { "type": "melee_slash", "cooldownTicks": 30, "params": { "range": 4, "damage": 8 } },
        { "type": "aoe_smash", "cooldownTicks": 100, "params": { "radius": 5, "damage": 14 } }
      ]
    }
  ],
  "loot": [
    { "item": "minecraft:diamond", "count": 3 }
  ]
}
```

`"skin"` asks Mojang for that account's skin when the server loads (see [Looks](Looks#skin)). `"loot"` is what drops on death, see [Loot](Loot).

## Step 6: a speech before the fight

Last, make the boss wait for the player. With `preFightDialogue` it spawns passive and starts the fight only after a right-click and a short speech. This is the full fight.

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "health": 300,
  "armor": 6,
  "attackDamage": 8,
  "knockbackResistance": 0.8,
  "speed": 0.28,
  "bossBar": { "color": "PURPLE", "overlay": "NOTCHED_10" },
  "skin": { "type": "player", "value": "Notch" },
  "preFightDialogue": [
    "&6[First Boss] &fSo you came to fight me.",
    "&6[First Boss] &cThen draw your sword!"
  ],
  "dialogueLineDelay": 60,
  "phases": [
    {
      "hpThresholdPercent": 1.0,
      "abilities": [
        {
          "type": "melee_slash",
          "cooldownTicks": 40,
          "params": { "range": 4, "arc": 90, "damage": 8, "taunt": "&cFeel my blade!" }
        }
      ]
    },
    {
      "hpThresholdPercent": 0.5,
      "speedMultiplier": 1.2,
      "damageMultiplier": 1.3,
      "transitionMessage": "&c&lThe First Boss roars!",
      "transitionSound": "minecraft:entity.wither.spawn",
      "abilities": [
        { "type": "melee_slash", "cooldownTicks": 30, "params": { "range": 4, "damage": 8 } },
        { "type": "aoe_smash", "cooldownTicks": 100, "params": { "radius": 5, "damage": 14 } }
      ]
    }
  ],
  "loot": [
    { "item": "minecraft:diamond", "count": 3 }
  ]
}
```

Spawn it, walk up and right-click. The lines play 3 s apart, then the boss bar appears and the fight begins. Details on [Dialogue](Dialogue).

## Test it

1. `/boss reload` (needs permission level 3, see [Commands](Commands)).
2. `/boss validate`. You want `No config problems found.`
3. `/boss spawn first_boss` and fight it. Use survival mode: creative players are not targeted.
4. To see phase 2 without wearing the boss down, run `/boss phase @e[type=fiw_bosses:boss,limit=1,sort=nearest] set 2`.
5. Change a value, reload, then spawn a new boss. Bosses that were already alive keep their old values, see [Config Files](Config-Files#what-reload-changes).

> [!NOTE]
> The pre-fight speech makes the boss immortal until it ends, so you cannot test damage while it waits. Remove `preFightDialogue` while you tune, and add it back last.

If something does not work, see [Troubleshooting](Troubleshooting).

---

**Works on:** every version and loader. **See also:** [Boss Fields](Boss-Fields) · [Phases](Phases) · [Config Files](Config-Files) · [Abilities](Abilities)
