Variants are named versions of one boss, such as a "hard" mode with more health, more damage and better loot. A summon item, a schedule or `/boss spawn <id> variant <name>` picks the variant. The boss keeps its variant through restarts.

> [!TIP]
> Quickest start: add one variant with a bigger `healthMultiplier`, then run `/boss spawn <id> variant hard` to try it.

## Quick example

A "hard" mode with double health, 50 percent more damage and double loot.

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
| `healthMultiplier` | `1.0` | Multiplies max health. `1.5` is a mild step up, `2.0` doubles the length of the fight, `3.0` suits a big raid. Zero or negative counts as `1.0`. |
| `damageMultiplier` | `1.0` | Multiplies all damage the boss deals, melee and abilities. `1.25` to `1.5` is enough, because armor still reduces it. Zero or negative counts as `1.0`. |
| `meleeDamageMultiplier` | `1.0` | Multiplies melee hits only, on top of `damageMultiplier`. Zero or negative counts as `1.0`. |
| `abilityDamageMultiplier` | `1.0` | Multiplies ability hits only, on top of `damageMultiplier`. Zero or negative counts as `1.0`. |
| `lootMultiplier` | `1.0` | Multiplies loot counts, see below. Reward harder variants with `1.5` to `2.0`. |
| `loot` | none | A loot list that replaces the boss's own `loot` for this variant. |

## Examples

**Hard mode.** More health and damage, same loot table, bigger counts.

```json
{
  "variants": {
    "hard": { "healthMultiplier": 2.0, "damageMultiplier": 1.4, "lootMultiplier": 2.0 }
  }
}
```

**Glass cannon.** Squishy but hits hard with abilities, with melee untouched. Good for a boss that should feel dangerous but short.

```json
{
  "variants": {
    "frenzied": {
      "displayName": "&cFrenzied Ember Warden",
      "healthMultiplier": 0.6,
      "abilityDamageMultiplier": 2.0
    }
  }
}
```

**Hard variant with better loot.** The hard variant replaces the loot list with a better one, and the multiplier doubles it. The normal boss keeps its own list.

```json
{
  "loot": [ { "item": "minecraft:iron_ingot", "minCount": 4, "maxCount": 8 } ],
  "variants": {
    "hard": {
      "healthMultiplier": 2.0,
      "lootMultiplier": 2.0,
      "loot": [
        { "item": "minecraft:diamond", "minCount": 3, "maxCount": 6 },
        { "item": "minecraft:netherite_scrap", "chance": 0.35 }
      ]
    }
  }
}
```

**Nightly event.** A scheduled hard spawn at 20:00 every day, see [Schedules](Schedules). Schedules have no day-of-week setting.

```json
{ "id": "weekend_hard", "boss": "ember_warden", "variant": "hard", "times": ["20:00"], "locations": [ { "x": 0, "z": 0 } ] }
```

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

> [!WARNING]
> Variant names are case sensitive and a wrong name quietly spawns the normal boss from a schedule. Check the spelling in every `summon` entry and schedule, since `/boss validate` does not check schedules.

---

**Works on:** every version and loader. **See also:** [Affixes](Affixes) · [Summoning and Altars](Summoning-and-Altars) · [Schedules](Schedules) · [Loot](Loot)
