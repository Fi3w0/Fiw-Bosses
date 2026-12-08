Spawn affixes make the same boss play a little differently each time. Every time the boss spawns it rolls random affixes from a pool. Each affix puts a word in front of the boss's name and changes some stats. A boss with the `armored` affix is called "Armored Storm Sentinel".

Affixes are rolled on every spawn route (`/boss spawn`, summon items, schedules). The boss keeps what it rolled through restarts and `/boss reload`.

> [!TIP]
> Quickest start: define `swift` and `armored` once in `settings.json` (see Shared affixes), then give a boss `"affixes": { "pool": [ { "id": "swift" }, { "id": "armored" } ] }`.

## Quick example

Each spawn has a 75 percent chance to roll one affix from the pool. `swift` is picked more often than `armored`, and `thundering` is defined right in the pool.

```json
{
  "affixes": {
    "chance": 0.75,
    "count": 1,
    "nameFormat": "{affixes} {name}",
    "pool": [
      { "id": "swift", "weight": 3 },
      { "id": "armored", "weight": 2 },
      {
        "id": "thundering",
        "name": "&eThundering",
        "abilityDamageMultiplier": 1.25,
        "abilities": [
          { "type": "chain_lightning", "cooldownTicks": 160, "params": { "damage": 6.0 } }
        ]
      }
    ]
  }
}
```

A full boss is in [`examples/affixes/storm_sentinel.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/affixes/storm_sentinel.json). It uses `swift` and `armored` from the shared library in [`examples/settings.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/settings.json).

## Boss settings

The `affixes` block in a boss file:

| Setting | Default | What it does |
|---------|---------|--------------|
| `chance` | `1.0` | Chance (`0` to `1`) that a spawn rolls any affixes at all. `1.0` means every boss is modified, `0.3` makes a modified boss a pleasant surprise. |
| `count` | `1` | How many different affixes one spawn rolls. At most the number of usable entries in the pool, never the same one twice. `0` or less rolls none. |
| `pool` | `[]` | The affixes to pick from. An empty pool rolls nothing. |
| `nameFormat` | `{affixes} {name}` | The new name. `{affixes}` is the rolled names joined by spaces, `{name}` is the boss's own name (or its variant name). For example `{name} the {affixes}`. A format without `{name}` drops the boss's name, and `/boss validate` warns about it. |

## Affix settings

Each entry in the pool, or each entry in the shared library:

| Setting | Default | What it does |
|---------|---------|--------------|
| `id` | none, required | Name of the affix. It must not contain a comma, or it never rolls. A duplicate id in one pool uses the first only. |
| `name` | none | Shown before the boss name. `&` colour codes work. |
| `weight` | `1.0` | Relative chance to be picked, compared with the other entries. Weights `3` and `1` give 75 and 25 percent. `0` or less never picks it. |
| `healthMultiplier` | `1.0` | Multiplies max health. Zero or negative counts as `1.0`. |
| `damageMultiplier` | `1.0` | Multiplies all damage the boss deals. Zero or negative counts as `1.0`. |
| `meleeDamageMultiplier` | `1.0` | Multiplies melee hits only. Zero or negative counts as `1.0`. |
| `abilityDamageMultiplier` | `1.0` | Multiplies ability hits only. Zero or negative counts as `1.0`. |
| `speedMultiplier` | `1.0` | Multiplies the boss's movement speed. `1.2` is noticeable, `1.5` is hard to outrun. Zero or negative counts as `1.0`. |
| `armorBonus` | `0` | Added to the boss's `armor`. The result never goes below `0`. |
| `lootMultiplier` | `1.0` | Multiplies loot counts, like a variant's. Never takes a count below `1`, and `unique` drops stay single. |
| `abilities` | none | Extra abilities the boss uses in every phase, and in every rage that lists its own `abilities`. They are added after the phase's own abilities. |

An affix that has no `name` and changes nothing never rolls. In a boss pool, an entry that sets only `id` (and maybe `weight`) takes everything from the shared library.

## Examples

**One affix for flavour.** Only a lone shared affix, always rolled. Needs `armored` in the shared library.

```json
{ "affixes": { "pool": [ { "id": "armored" } ] } }
```

**Occasional modifier.** A third of spawns roll one of three affixes, `swift` three times as often as the others.

```json
{
  "affixes": {
    "chance": 0.35,
    "pool": [
      { "id": "swift", "weight": 3 },
      { "id": "armored", "weight": 1 },
      { "id": "vampiric", "weight": 1 }
    ]
  }
}
```

**Two affixes, custom name.** Always rolls two, shown as "Storm Sentinel the Swift Armored".

```json
{
  "affixes": {
    "count": 2,
    "nameFormat": "{name} the {affixes}",
    "pool": [ { "id": "swift" }, { "id": "armored" }, { "id": "vampiric" } ]
  }
}
```

**Affix with a new ability and better loot.** Half of the spawns, hard variant or not, add lightning and 1.5 times the loot.

```json
{
  "variants": { "hard": { "healthMultiplier": 2.0, "lootMultiplier": 1.5 } },
  "affixes": {
    "chance": 0.5,
    "pool": [
      {
        "id": "stormcalled",
        "name": "&eStormcalled",
        "lootMultiplier": 1.5,
        "abilities": [ { "type": "chain_lightning", "cooldownTicks": 140, "params": { "damage": 6.0 } } ]
      }
    ]
  }
}
```

## Shared affixes

Define an affix once in [Settings File](Settings-File) under `"affixes"`, keyed by id, and list just its `id` in each boss's pool. Anything the pool entry sets itself wins over the library entry.

```json
{
  "affixes": {
    "swift": { "name": "&bSwift", "speedMultiplier": 1.35 },
    "armored": { "name": "&7Armored", "armorBonus": 8, "healthMultiplier": 1.25, "lootMultiplier": 1.5 }
  }
}
```

A pool entry that names an id the library does not have, and sets nothing else, never rolls. `/boss validate` reports it.

## How affixes combine

- Multipliers stack with [variant](Variants) and phase multipliers, and with each other when several affixes roll.
- With a variant, the variant's name is used as `{name}`, and the affix words go in front of it.
- [Raid Rewards](Raid-Rewards) use the boss's final health, after affixes, for `minDamagePercent`.
- [Kill Records](Kill-Records), lockouts and [Spawn Limits](Spawn-Limits) count by boss id, so an Armored Storm Sentinel and a plain one share them.
- A boss that is already alive keeps the affixes it rolled. If an affix is later removed from both the pool and `settings.json`, that boss loses it on its next load and the log says so.
- Admins can read what a boss rolled with `/data get entity <boss> BossAffixes`.

> [!WARNING]
> An affix id with a comma never rolls, and an affix with no `name` that changes nothing never rolls either. If a boss never gets its affix, run `/boss validate`.

> [!NOTE]
> The name appears everywhere the boss name does: the nameplate, boss bar, messages and the [Discord webhook](Discord-Webhooks).

---

**Works on:** every version and loader. **See also:** [Variants](Variants) · [Settings File](Settings-File) · [Phases](Phases) · [Loot](Loot)
