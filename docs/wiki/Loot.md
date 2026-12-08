The `loot` list says what a boss (or a minion) drops when it dies. Each entry is rolled on its own, so you can mix sure drops with rare ones. By default everything falls on the ground in one pile. For a raid where every player gets their own roll, add a `rewards` block, see [Raid Rewards](Raid-Rewards).

`loot` is a root field of a boss file and of a minion file. A [variant](Variants) can carry its own `loot` list that replaces the boss's list.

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

| Field | Default | What it does |
|-------|---------|--------------|
| `item` | none | Item id such as `minecraft:diamond` or `mymod:item`. An entry needs `item` or `toolId`, otherwise it is skipped and `/boss validate` says so. |
| `toolId` | none | A [Fiw Custom Items](Fiw-Custom-Items) item id. When set it replaces `item` and `nbt` completely. |
| `nbt` | none | Item data as an SNBT string, for enchantments, names and so on. See NBT below. |
| `count` | `1` | Fixed amount. Ignored when `minCount` or `maxCount` is set. A value below `1` counts as `1`. |
| `minCount` | none | Low end of a random amount. |
| `maxCount` | none | High end of a random amount. |
| `chance` | `1.0` | Chance to drop, from `0` to `1`. `1.0` always drops, `0.05` is 5 percent. |

Fields used only in per-player mode (they are ignored in the default shared mode):

| Field | Default | What it does |
|-------|---------|--------------|
| `unique` | `false` | Rolled once for the whole raid and given to exactly one player. |
| `damageLuck` | the `rewards` value | Overrides `rewards.damageLuck` for this entry. `0` to `1`, values outside are clamped. |
| `topRanks` | `0` | Only the top N damage dealers can get this entry. `0` means every eligible player. |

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

## NBT

`nbt` is a legacy NBT text. Write it as one JSON string, with inner quotes escaped.

- On 1.20.1 the text is applied as real item NBT.
- On newer versions the mod turns these keys into item components: `Enchantments`, `display` (`Name` and `Lore` as JSON text), `CustomModelData`, `AttributeModifiers`, `Damage`, `Unbreakable` and `RepairCost`. Any other key is stored in the item's custom data.
- If the text cannot be parsed, a warning is logged and the item drops without it.

**Works on:** every version and loader. `nbt` is read as components on 1.20.5 and newer, as plain NBT on 1.20.1.

**See also:** [Raid Rewards](Raid-Rewards), [Variants](Variants), [Fiw Custom Items](Fiw-Custom-Items), [Minions](Minions)
