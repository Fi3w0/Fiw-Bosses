Variants are named versions of one boss, such as a "hard" mode with more health, more damage and better loot. A summon item, a schedule or `/boss spawn <id> variant <name>` picks the variant. The boss keeps its variant through restarts.

```json
{
  "variants": {
    "hard": {
      "displayName": "&4&lEmber Warden &c[Hard]",
      "healthMultiplier": 2.0,
      "damageMultiplier": 1.5,
      "lootMultiplier": 2.0
    }
  }
}
```

A full boss is in [`examples/summon/ember_warden.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/summon/ember_warden.json).

## Settings

`variants` is a map from the variant name to its settings. Names are case sensitive. Every field is optional.

| Setting | Default | What it does |
|---------|---------|--------------|
| `displayName` | none | Replaces the boss's name on the nameplate, boss bar and messages. An empty value keeps the normal name. |
| `healthMultiplier` | `1.0` | Multiplies max health. Zero or negative counts as `1.0`. |
| `damageMultiplier` | `1.0` | Multiplies all damage the boss deals. Zero or negative counts as `1.0`. |
| `meleeDamageMultiplier` | `1.0` | Multiplies melee hits only, on top of `damageMultiplier`. Zero or negative counts as `1.0`. |
| `abilityDamageMultiplier` | `1.0` | Multiplies ability hits only, on top of `damageMultiplier`. Zero or negative counts as `1.0`. |
| `lootMultiplier` | `1.0` | Multiplies loot counts, see below. |
| `loot` | none | A loot list that replaces the boss's own `loot` for this variant. |

## How a variant is picked

| Way | How |
|-----|-----|
| Summon item | `"variant": "hard"` in the `summon` entry, see [Summoning and Altars](Summoning-and-Altars). |
| Schedule | `"variant": "hard"` in the schedule, see [Schedules](Schedules). |
| Command | `/boss spawn <id> variant <name>`, optionally followed by a position. |

An unknown variant name is refused by the command ("has no variant"). From a summon item it logs a warning and the normal boss spawns. From a schedule the normal boss spawns without any message. `/boss validate` reports unknown names in `summon` entries but not in schedules.

## How the numbers combine

- Health is `health` times `healthMultiplier`.
- Variant multipliers stack with the multipliers of the current [phase](Phases) and with any [affix](Affixes). A Hard variant with an Armored affix gets both health multipliers.
- Melee damage scale is `damageMultiplier` times `meleeDamageMultiplier`. Ability damage scale is `damageMultiplier` times `abilityDamageMultiplier`.
- `lootMultiplier` multiplies `count`, `minCount` and `maxCount` of every loot entry, rounded, and never takes a count below `1`. `unique` entries stay single. A multiplier of `0` or less does not remove loot: counts become `1`. If the variant has its own `loot` list, the multiplier is applied to that list.
- [Raid Rewards](Raid-Rewards) use the variant's health for `minDamagePercent`.
- With `lockoutPerVariant` on, each variant has its own loot lockout.
- [Kill Records](Kill-Records), spawn limits and the alive count count by boss id, so all variants share them.
- The [Discord webhook](Discord-Webhooks) shows the variant name.

**Works on:** every version and loader.

**See also:** [Affixes](Affixes), [Summoning and Altars](Summoning-and-Altars), [Schedules](Schedules), [Loot](Loot)
