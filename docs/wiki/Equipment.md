Equipment is what the boss holds and wears: weapon, shield and armor. It shows on the boss and lets you give it enchanted or custom items. You can also swap the gear when a new phase starts.

> [!TIP]
> Start with `item` only: `{ "item": "minecraft:diamond_sword" }` in `mainHand`. Add `nbt` for enchants and names later, and `equipment` in a phase to swap gear mid fight.

## Quick example

```json
{
  "id": "guard_captain",
  "displayName": "&7Guard Captain",
  "equipment": {
    "mainHand": { "item": "minecraft:iron_sword" },
    "chest": { "item": "minecraft:iron_chestplate" }
  },
  "phases": [ {} ]
}
```

An iron sword in hand and an iron chestplate on. Every other slot stays empty.

## Slots

Every slot is optional. Leave a slot out, or set it to `null`, and the boss wears nothing there.

```json
{
  "id": "knight",
  "displayName": "&7Black Knight",
  "equipment": {
    "mainHand": { "item": "minecraft:diamond_sword" },
    "offHand":  { "item": "minecraft:shield" },
    "head":     { "item": "minecraft:diamond_helmet" },
    "chest":    { "item": "minecraft:diamond_chestplate" },
    "legs":     { "item": "minecraft:diamond_leggings" },
    "feet":     { "item": "minecraft:diamond_boots" }
  },
  "phases": [ {} ]
}
```

The slots are `mainHand`, `offHand`, `head`, `chest`, `legs` and `feet`. Each holds one entry:

| Setting | Default | What it does |
|---------|---------|--------------|
| `item` | none | The item id, such as `minecraft:diamond_sword`. Must be lowercase with a namespace. An unknown or invalid id leaves the slot empty and writes a warning to the log. |
| `nbt` | none | Extra item data written as text, such as enchantments and a name. See below. |
| `toolId` | none | An item from [Fiw Custom Items](Fiw-Custom-Items). When set, it replaces `item` and `nbt`. |

The mod does not change how worn items behave. As on any mob, armor and weapons can add their usual bonuses on top of the boss's own `armor` and `attackDamage`, so check the real numbers in a test fight. A boss holding `minecraft:mace` also gets the vanilla mace smash attack, the same as any mob that holds one. To tame it, use `"minecraft:mace"` in [Damage Protection](Damage-Protection).

A boss with a `renderEntity` disguise still gets its equipment, shown on the disguised mob where the model supports it.

## Examples

**Armed and armored.** A full diamond set for a knight. The first snippet in [Slots](#slots) shows it.

**Bow archer.** A boss that visibly holds a bow, with a ranged ability to match.

```json
{
  "id": "forest_archer",
  "displayName": "&2Forest Archer",
  "equipment": { "mainHand": { "item": "minecraft:bow" }, "head": { "item": "minecraft:leather_helmet" } },
  "movement": "sniper",
  "phases": [
    { "abilities": [ { "type": "ranged_projectile", "cooldownTicks": 30 } ] }
  ]
}
```

**Named weapon.** A sharpness V sword. The NBT section below explains each part and how to add a name.

```json
{
  "id": "blademaster",
  "displayName": "&cBlademaster",
  "equipment": {
    "mainHand": {
      "item": "minecraft:diamond_sword",
      "nbt": "{Enchantments:[{id:\"minecraft:sharpness\",lvl:5}]}"
    }
  },
  "phases": [ {} ]
}
```

**Gear that changes per phase.** Starts with iron and finishes in netherite, see [Equipment per phase](#equipment-per-phase).

## NBT and custom items

`nbt` is the item data in Minecraft's text format. It is a string, so inside JSON the inner quotes need a backslash.

```json
{
  "id": "enchanted_knight",
  "displayName": "&cEnchanted Knight",
  "equipment": {
    "mainHand": {
      "item": "minecraft:diamond_sword",
      "nbt": "{Enchantments:[{id:\"minecraft:sharpness\",lvl:5}],display:{Name:'{\"text\":\"Doom Blade\",\"color\":\"red\"}'}}"
    }
  },
  "phases": [ {} ]
}
```

On Minecraft 1.20.5 and newer, items use components instead of NBT, so the mod converts this older style. Only these keys are converted:

| Key | Becomes |
|-----|---------|
| `Enchantments` | Enchantments. Unknown ids or a level of 0 are skipped and logged. |
| `display` | The custom name (`Name`) and lore (`Lore`), written as JSON text. |
| `CustomModelData` | Custom model data. |
| `AttributeModifiers` | Attribute modifiers. |
| `Damage` | Item damage. |
| `Unbreakable` | Unbreakable. |
| `RepairCost` | Repair cost. |

Any other key is stored as custom data on the item. It does nothing visible by itself, but other mods can read it. If the text cannot be parsed, the item is still created without the extra data, and the log says `Failed to parse NBT`.

On 1.20.1 the text is applied directly as the item's NBT, so anything valid in that version works.

### Fiw Custom Items

```json
{
  "id": "tool_boss",
  "displayName": "&cTool Boss",
  "equipment": { "mainHand": { "toolId": "doom_blade" } },
  "phases": [ {} ]
}
```

`toolId` takes precedence over `item` and `nbt`. It needs the Fiw Custom Items mod. Without it the slot stays empty. With it installed, an unknown id is logged as `Unknown Fiw Tools item id`. See [Fiw Custom Items](Fiw-Custom-Items).

## Equipment per phase

A phase can have its own `equipment` block. When that phase starts, the slots it lists are replaced. Slots it does not list keep what the boss already wears, so you only write what changes.

```json
{
  "id": "gear_swap_boss",
  "displayName": "&6Gear Swap Boss",
  "equipment": { "mainHand": { "item": "minecraft:iron_sword" } },
  "phases": [
    { "hpThresholdPercent": 1.0 },
    {
      "hpThresholdPercent": 0.5,
      "equipment": {
        "mainHand": { "item": "minecraft:netherite_sword" },
        "head": { "item": "minecraft:netherite_helmet" }
      }
    }
  ]
}
```

A slot cannot be cleared by a phase: leaving it out keeps the old item. To show a bare hand again you would have to name a different item for it.

Minions have the same `equipment` block, see [Minions](Minions).

> [!WARNING]
> Equipment is only a look and a hand item. It does not make the boss stronger by itself: a boss with a diamond sword still hits for its own `attackDamage` plus whatever the item adds, so test the real numbers. A boss holding `minecraft:mace` also uses the vanilla mace smash.

---

**Works on:** every version and loader. Only the `nbt` format differs on 1.20.1, see above. **See also:** [Boss Fields](Boss-Fields) · [Phases](Phases) · [Looks](Looks) · [Fiw Custom Items](Fiw-Custom-Items)
