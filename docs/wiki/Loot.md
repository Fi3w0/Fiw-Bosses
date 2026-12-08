The `loot` list says what a boss (or a minion) drops when it dies. Each entry is rolled on its own, so you can mix sure drops with rare ones. By default everything falls on the ground in one pile. For a raid where every player gets their own roll, add a `rewards` block, see [Raid Rewards](Raid-Rewards).

`loot` is a root field of a boss file and of a minion file. A [variant](Variants) can carry its own `loot` list that replaces the boss's list.

> [!TIP]
> Start with one sure drop (`chance` `1.0`) so players always feel rewarded, then add one or two rare entries. Run `/boss validate` after editing, it catches entries with no `item` or `toolId`.

## Quick example

A boss that drops 10 to 120 diamonds half of the time, a named sword 15 percent of the time and a nether star 5 percent of the time. The sword's `nbt` is one JSON string, so its inner quotes are escaped.

```json
{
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
}
```

## Entry fields

Each entry is one drop. Entries are rolled one after another, and one entry failing its `chance` never affects the others.

| Field | Default | What it does |
|-------|---------|--------------|
| `item` | none | Item id such as `minecraft:diamond` or `mymod:item`. An entry needs `item` or `toolId`, otherwise it is skipped and `/boss validate` says so. |
| `toolId` | none | A [Fiw Custom Items](Fiw-Custom-Items) item id. When set it replaces `item` and `nbt` completely. |
| `nbt` | none | Item data as an SNBT string, for enchantments, names and so on. See NBT below. |
| `count` | `1` | Fixed amount. Ignored when `minCount` or `maxCount` is set. A value below `1` counts as `1`. |
| `minCount` | none | Low end of a random amount. |
| `maxCount` | none | High end of a random amount. |
| `chance` | `1.0` | Chance to drop, from `0` to `1`. `1.0` always drops, `0.5` is a coin flip, `0.05` is 5 percent. In per-player mode this is the base chance before damage luck. |

Fields used only in per-player mode (they are ignored in the default shared mode):

| Field | Default | What it does |
|-------|---------|--------------|
| `unique` | `false` | Rolled once for the whole raid and given to exactly one player. |
| `damageLuck` | the `rewards` value | Overrides `rewards.damageLuck` for this entry. `0` to `1`, values outside are clamped. |
| `topRanks` | `0` | Only the top N damage dealers can get this entry. `0` means every eligible player. |

## Examples

**Starter drop.** One guaranteed item and a rare bonus. Good for a first boss.

```json
{
  "loot": [
    { "item": "minecraft:iron_ingot", "minCount": 3, "maxCount": 8 },
    { "item": "minecraft:diamond", "chance": 0.1 }
  ]
}
```

**Named, enchanted trophy.** A single item with a custom name and enchantment, rare enough to feel special.

```json
{
  "item": "minecraft:netherite_axe",
  "nbt": "{display:{Name:'{\"text\":\"Wardens Edge\",\"color\":\"red\",\"italic\":false}'},Enchantments:[{id:\"minecraft:sharpness\",lvl:5}]}",
  "chance": 0.08
}
```

**Hard variant, better loot.** The normal boss drops common items. The `hard` variant replaces the whole list, and its `lootMultiplier` doubles the counts.

```json
{
  "loot": [ { "item": "minecraft:emerald", "minCount": 2, "maxCount": 5 } ],
  "variants": {
    "hard": {
      "lootMultiplier": 2.0,
      "loot": [
        { "item": "minecraft:emerald", "minCount": 5, "maxCount": 10 },
        { "item": "minecraft:netherite_scrap", "minCount": 1, "maxCount": 3, "chance": 0.4 }
      ]
    }
  }
}
```

**Raid drop.** A one-of-a-kind weapon that favours the best fighters, plus a drop only the top 3 can win. This needs a `rewards` block with `"lootMode": "per_player"`, see [Raid Rewards](Raid-Rewards).

```json
{
  "loot": [
    { "toolId": "void_reaver", "unique": true, "chance": 0.3, "damageLuck": 0.8 },
    { "item": "minecraft:enchanted_golden_apple", "chance": 0.5, "topRanks": 3 }
  ]
}
```

## Amounts

- With only `count`, that many items drop every time the entry hits.
- With `minCount` and/or `maxCount`, a whole number is picked at random between them, both included. If you give only one bound, the other copies it. If `maxCount` is lower than `minCount` they are swapped. Negative bounds count as `0`.
- A rolled amount of `0` drops nothing. So `"minCount": 0` can drop nothing at all.
- An amount above one stack is split into full stacks automatically: 120 diamonds drop as 64 plus 56.

Variant and affix `lootMultiplier` values multiply `count`, `minCount` and `maxCount`, rounded, and never take a count below `1`. That also means a multiplier changes a `minCount` of `0` to at least `1`. `unique` entries are never multiplied.

## Where it drops

- **Shared mode (default):** each entry that passes its `chance` drops at the boss's position when it dies. Anyone can pick it up. This also happens when an admin uses `/boss kill`.
- **Per-player mode:** nothing drops on the ground. Items go to the players who earned them. If nobody qualified, the loot is lost. See [Raid Rewards](Raid-Rewards).
- **Custom minions** always use the ground drop for their own `loot`. Vanilla-base minions ignore `loot`, see [Minions](Minions).
- A boss that is removed without dying (stuck `despawn` action, idle despawn) drops nothing.

An item id that does not exist is skipped and a warning is written to the server log when the drop happens. `/boss validate` only checks that the id is written correctly (lowercase, optional namespace).

> [!WARNING]
> A misspelled item id is not noticed until the boss dies, and then it only shows up in the server log. Kill a test boss on a throwaway world after you change a table and read the log.

## NBT

`nbt` is a legacy NBT text. Write it as one JSON string, with inner quotes escaped.

- On 1.20.1 the text is applied as real item NBT.
- On newer versions the mod turns these keys into item components: `Enchantments`, `display` (`Name` and `Lore` as JSON text), `CustomModelData`, `AttributeModifiers`, `Damage`, `Unbreakable` and `RepairCost`. Any other key is stored in the item's custom data.
- If the text cannot be parsed, a warning is logged and the item drops without it.

> [!NOTE]
> `toolId` items need the optional Fiw Custom Items mod and do not work on 1.20.1, see [Fiw Custom Items](Fiw-Custom-Items).

---

**Works on:** every version and loader. `nbt` is read as components on 1.20.5 and newer, as plain NBT on 1.20.1. **See also:** [Raid Rewards](Raid-Rewards) · [Variants](Variants) · [Fiw Custom Items](Fiw-Custom-Items) · [Minions](Minions)
