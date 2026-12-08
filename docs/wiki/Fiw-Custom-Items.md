Fiw Custom Items is a separate, optional mod that adds items you design in JSON. FIW Bosses can use those items through a `toolId`: as boss and minion gear, as loot, and as summon keys. FIW Bosses does not need the mod to run. It looks for it while starting and quietly turns the `toolId` features off when it is missing.

> [!WARNING]
> `toolId` does not work on Minecraft 1.20.1. Fiw Custom Items has no 1.20.1 build, so there `toolId` entries give nothing and summon entries with a `toolId` never match. Use plain `item` entries on 1.20.1.

> [!TIP]
> Quickest start: install Fiw Custom Items next to FIW Bosses, make an item with an id such as `void_reaver`, then write `{ "toolId": "void_reaver" }` where you would write `{ "item": "..." }`.

Your item files, recipes and triggers belong to Fiw Custom Items and are not described here. This page lists every place `toolId` works in a FIW Bosses file and what happens when it cannot be used. Boss files with `toolId` examples are in [`examples/fiw_tools_integration/`](https://github.com/Fi3w0/Fiw-Bosses/tree/main/examples/fiw_tools_integration).

## Where `toolId` works

| Place | Field | What it does |
|-------|-------|--------------|
| Boss equipment | `equipment.<slot>.toolId` | The boss wears or holds that item. Slots: `mainHand`, `offHand`, `head`, `chest`, `legs`, `feet`. |
| Phase and rage equipment | `phases[].equipment.<slot>.toolId`, `rages.<name>.equipment.<slot>.toolId` | Same, applied when the phase or rage starts. |
| Minion equipment | `equipment.<slot>.toolId` in a minion file | Works for custom and vanilla-base minions. |
| Boss and minion loot | `loot[].toolId` | The item drops, or is handed to a player in [Raid Rewards](Raid-Rewards). `unique` and `topRanks` work with it. |
| Variant loot | `variants.<name>.loot[].toolId` | Same, for that variant's loot list. |
| Summon items | `summon[].toolId` | A player summons the boss by right-clicking with that item. See [Summoning and Altars](Summoning-and-Altars). |

## Quick example

A boss that holds a custom weapon, can be summoned with a custom key on an obsidian altar, and drops the weapon as a one-of-a-kind reward.

```json
{
  "id": "void_reaver_boss",
  "displayName": "&5&lVoid Reaver",
  "equipment": {
    "mainHand": { "toolId": "void_reaver" },
    "chest": { "item": "minecraft:netherite_chestplate" }
  },
  "summon": [ { "toolId": "rift_apple", "altar": "minecraft:obsidian" } ],
  "loot": [
    { "toolId": "void_reaver", "unique": true, "chance": 1.0 }
  ],
  "phases": [
    { "hpThresholdPercent": 1.0, "abilities": [] }
  ]
}
```

In the other direction, FIW Bosses tells Fiw Custom Items when a boss changes phase, so an item can use an `on_boss_phase` trigger. The phase numbers it sends start at 1.

## Examples

**Armed boss.** The boss holds a custom item and wears vanilla armor. The simplest use.

```json
{
  "equipment": {
    "mainHand": { "toolId": "void_reaver" },
    "head": { "item": "minecraft:netherite_helmet" }
  }
}
```

**Key item and altar.** A custom item is the only thing that summons the boss, and only on an altar block. Players cannot craft a copy by renaming a vanilla item.

```json
{ "summon": [ { "toolId": "rift_apple", "altar": "minecraft:obsidian", "cooldownSeconds": 600 } ] }
```

**Phase gear.** The boss changes weapon in phase 2. The rest of the phase list stays the same.

```json
{
  "hpThresholdPercent": 0.5,
  "equipment": { "mainHand": { "toolId": "void_reaver_enraged" } },
  "abilities": []
}
```

**Raid prize.** A unique custom weapon for one fighter, weighted by damage. Needs a per-player `rewards` block, see [Raid Rewards](Raid-Rewards).

```json
{
  "rewards": { "lootMode": "per_player", "damageLuck": 0.7 },
  "loot": [ { "toolId": "void_reaver", "unique": true, "chance": 0.5 } ]
}
```

## `toolId` and `item`

When `toolId` is set, the item comes only from Fiw Custom Items. `item` and `nbt` in the same entry are ignored, with no fallback. If the `toolId` cannot be resolved, the entry gives nothing, even if `item` is also written.

## When the mod is missing or the id is wrong

| Where | Result |
|-------|--------|
| Equipment | The slot is left alone. It stays empty, or keeps the item it already had, for example from an earlier phase. |
| Loot (shared mode) | That entry drops nothing. |
| Loot (per-player, ordinary entry) | That player gets nothing from it. |
| Loot (per-player, `unique`) | The entry still rolls and takes its win, but no item is created. Nobody gets it. |
| Summon entry | It never matches, so nothing happens when the item is used. The check looks for the id stored on the held item, so only a real Fiw Custom Items item with that id works. |

Nothing crashes and the file still loads. With the mod missing there is no message. With the mod present but an id it does not know, a warning is logged when the item is needed (`Unknown Fiw Tools item id ...`). `/boss reload` also logs one warning listing every unknown id found in boss equipment (including phase equipment), boss loot and minion equipment and loot. It does not check rages, variant loot or summon entries.

On startup the log says `Fiw Tools detected (N item id(s) registered); toolId JSON entries are enabled.` when the mod was found. Older builds of the mod without an id list skip the unknown id warning.

## Versions

The link is made by reflection, so FIW Bosses has no hard dependency and the same code runs on every FIW Bosses version and loader. Fiw Custom Items runs on Minecraft 1.21.1 and newer. It has no 1.20.1 build, so on 1.20.1 `toolId` entries give nothing and summon entries with a `toolId` never match.

> [!NOTE]
> If a `toolId` entry does nothing, check the server log for `Unknown Fiw Tools item id`, and look at the startup line `Fiw Tools detected`. If it is missing, the mod was not found.

---

**Works on:** Minecraft 1.21.1 and newer, on Fabric and NeoForge. Not on 1.20.1 (Fiw Custom Items has no 1.20.1 build). **See also:** [Loot](Loot) · [Raid Rewards](Raid-Rewards) · [Summoning and Altars](Summoning-and-Altars) · [Equipment](Equipment)
