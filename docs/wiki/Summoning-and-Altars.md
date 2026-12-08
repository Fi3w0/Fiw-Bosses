Players can start a boss themselves by right-clicking with a summon item, optionally on a specific block (an altar). Each entry in the boss's `summon` list is one way to do it. A boss can have several, for example a normal key and a hard key.

```json
{
  "summon": [
    {
      "item": "minecraft:blaze_rod",
      "name": "&6Ember Key",
      "altar": "minecraft:lodestone",
      "cooldownSeconds": 300,
      "message": "&e{player}&7 lit the altar. {boss}&7 awakens!"
    },
    { "toolId": "storm_core", "variant": "hard" }
  ]
}
```

A full boss is in [`examples/summon/ember_warden.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/summon/ember_warden.json).

## Settings

Each entry of `summon`:

| Setting | Default | What it does |
|---------|---------|--------------|
| `item` | none | Item id that summons the boss, such as `minecraft:blaze_rod`. `minecraft:` is added when the namespace is missing. Ignored when `toolId` is set. |
| `toolId` | none | A [Fiw Custom Items](Fiw-Custom-Items) item id. Matches an item carrying that id. |
| `name` | none | Exact item name the stack must have. Colour codes are ignored, so `&6Ember Key` matches an item named Ember Key. Use it so only a renamed item works and not every copy of that item. |
| `altar` | none | A block id. The item then only works when used on that block, and the boss appears on top of it. |
| `consume` | `true` | Use up one item on a successful summon. Never used up in creative. |
| `cooldownSeconds` | `0` | Wait in real seconds before the same player can summon with this entry again. `0` means none. |
| `variant` | none | A [variant](Variants) name to spawn. An unknown name logs a warning and the normal boss spawns. |
| `message` | none | Server-wide announcement when it works. Placeholders: `{player}`, `{boss}` (the boss's display name, with the variant's name when one is used). |

An entry with neither `item` nor `toolId` never matches anything.

## How it works

- Works from either hand, on the server side only. A click that matches an entry always counts as used, even when the summon is refused, so a summon item does not also open the chest or door you clicked.
- An entry with an `altar` fires only when you right-click that block. An entry without one fires when you right-click any block, and also when you right-click in the air. If both kinds match the clicked block, the altar entry wins.
- The first matching entry wins. Inside one boss the order of its `summon` list is used. Between different bosses the order is not defined, so give each summon item to only one boss.
- The boss is checked against [Spawn Limits](Spawn-Limits) first: `maxAlive`, the global cooldown, then this entry's per-player `cooldownSeconds`. A refused summon sends the matching message to the player and keeps the item.
- If there is no room, the player gets "There is not enough room ... It needs about W x H blocks of open space." and the item is kept. The boss may be placed up to 3 blocks higher than the click spot to find space.
- The per-player cooldown is tracked per entry position in the list. If you reorder or delete entries, the saved cooldowns shift to the new positions.

### Where the boss appears

| How you used the item | Where the boss appears |
|-----------------------|------------------------|
| On a block, entry has an `altar` | On top of the altar block. |
| On the top face of a block | On top of that block. |
| On a side or bottom face of a block | In the space next to that face. |
| In the air | On the ground about 5 blocks in front of you (flat direction, up to 3 blocks higher or 6 lower), or at your own position when there is no standable spot. Altar entries never fire in the air. |

### Protect your altars

FIW Bosses adds no build protection. Bosses never break blocks, but players can build around an altar during the fight. Use a claim mod (FTB Chunks or similar) to protect altars and spawn points.

**Works on:** every version and loader.

**See also:** [Spawn Limits](Spawn-Limits), [Variants](Variants), [Fiw Custom Items](Fiw-Custom-Items), [Schedules](Schedules)
