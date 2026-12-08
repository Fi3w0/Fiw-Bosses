This page builds one boss from scratch: first the smallest file that works, then the same boss with a phase tuned and one ability. Follow it once and you know the shape of every boss file.

## Where the file goes

Boss files live in the server's config folder:

```text
config/fiw_bosses/bosses/first_boss.json
```

The file name does not matter, only the `id` inside it does. Put the file directly in `bosses/`: subfolders are ignored. The file must end in `.json`. If `bosses/` does not exist yet, the mod creates it with an `example_boss.json` the first time it starts.

## The smallest working boss

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "phases": [ {} ]
}
```

Run `/boss reload`, then `/boss spawn first_boss`. You get a 200 HP boss that looks like a player (Steve), chases the nearest player and hits for 10 with its normal melee.

| Line | What it does |
|------|--------------|
| `"id": "first_boss"` | The name you type in commands. Letters, digits and `_ . + -` only, no spaces. Required: a file without an `id` is skipped. If two files use the same `id`, only one is loaded. |
| `"displayName": "&6&lFirst Boss"` | The name above its head and on the boss bar. `&6` is gold and `&l` is bold, see [Text and Boss Bar](Text-and-Boss-Bar). Not required, but without it the name is blank. |
| `"phases": [ {} ]` | One empty phase. A boss gets its chasing and attacking behavior from its current phase, so a boss with no phase at all just stands there (`/boss validate` warns about it). An empty phase `{}` uses every default: it starts at 100% HP, changes nothing and has no abilities. |

Everything else uses a default: 200 HP, speed `0.3`, 10 melee damage, no armor, no loot. All defaults are in [Boss Fields](Boss-Fields).

## The same boss with a phase and an ability

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "health": 300,
  "attackDamage": 8,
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
  ],
  "loot": [
    { "item": "minecraft:diamond", "count": 3 }
  ]
}
```

| Line | What it does |
|------|--------------|
| `"health": 300` | Maximum HP. Any value works. |
| `"attackDamage": 8` | Damage of the boss's plain melee hit. |
| `"hpThresholdPercent": 1.0` | This phase is active from 100% HP down. A second phase with `0.5` would take over at 50% HP, see [Phases](Phases). |
| `"abilities": [ ... ]` | The list of abilities the boss may use in this phase. |
| `"type": "melee_slash"` | Which ability. A misspelled type is skipped and `/boss validate` suggests the right name. All types are on the [Abilities](Abilities) page. |
| `"cooldownTicks": 40` | Rest time after the ability ends before it can start again. `40` is about 4 s. If you leave it out it is `60`, about 6 s. |
| `"params": { ... }` | The ability's own settings. Each ability page lists them. Here: [melee_slash](melee_slash). Every setting has a default, so `"params": {}` is valid. |
| `"taunt"` | A chat line sent to players near the boss. `&c` colours it red. |
| `"loot"` | What drops when the boss dies. See [Loot](Loot). |

## Test it

1. `/boss reload` (needs permission level 3, see [Commands](Commands)).
2. `/boss validate`. You want `No config problems found.`
3. `/boss spawn first_boss` and fight it. Use survival mode: creative players are not targeted.
4. Change a value, reload, then spawn a new boss. Bosses that were already alive keep their old values, see [Config Files](Config-Files#what-reload-changes).

If something does not work, see [Troubleshooting](Troubleshooting).

**Works on:** every version and loader.

**See also:** [Boss Fields](Boss-Fields), [Phases](Phases), [Config Files](Config-Files), [Abilities](Abilities)
