Looks cover what the boss looks like and how big it is: a player skin, a disguise as another mob, its size and its hitbox. Every boss is the same FIW boss entity underneath, which is what gives it phases, abilities, a boss bar and saved state. The look is only the outside.

> [!TIP]
> Quickest start: set `"renderEntity": "minecraft:zombie"` (or any mob id) to look like that mob, or `"skin": { "type": "player", "value": "SomeName" }` for a player look. You do not need a skin file to start.

## Quick example

A boss that looks like a skeleton, is half as big again and has a longer reach:

```json
{
  "id": "bone_giant",
  "displayName": "&fBone Giant",
  "renderEntity": "minecraft:skeleton",
  "scale": 1.5,
  "reach": 1.0,
  "phases": [ {} ]
}
```

Each part is explained below: the disguise in [renderEntity and baseEntity](#renderentity-and-baseentity), the size in [Size and hitbox](#size-and-hitbox).

## Skin

By default a boss has the Steve skin. The `skin` block sets another one.

```json
{
  "id": "skin_boss",
  "displayName": "&6Skin Boss",
  "skin": { "type": "player", "value": "Notch" },
  "phases": [ {} ]
}
```

| Setting | Default | What it does |
|---------|---------|--------------|
| `type` | `"player"` | `"player"` takes the skin of a real account. `"file"` uses a `.png` from your server. Any other value is treated as `"player"` and `/boss validate` warns. |
| `value` | `"Steve"` | For `player`: an account name. For `file`: the file name, with or without `.png`. |
| `slim` | `false` | Only for `"type": "file"`. `true` uses the slim 3 pixel arm model (Alex). Player skins detect this by themselves, so `slim` is ignored for them. |

### Player skins

The server asks Mojang for the skin of that account when the server starts and on every `/boss reload`. It needs internet access, and the name must exist. If the lookup fails the log says `Could not find UUID for player` and the boss keeps the default skin.

### Skin files

1. Export your skin as a standard 64x64 Minecraft skin PNG.
2. Put it in `config/fiw_bosses/skins/`, for example `my_boss_skin.png`.
3. Point the boss at it. Add `"slim": true` if the skin has the thin Alex arms.

```json
{
  "id": "file_skin_boss",
  "displayName": "&5File Skin Boss",
  "skin": { "type": "file", "value": "my_boss_skin.png", "slim": true },
  "phases": [ {} ]
}
```

The file is read at server start and on `/boss reload`. If it is missing, the log says `Skin file not found: ...` and the boss keeps the default skin.

A `renderEntity` or `baseEntity` disguise (below) replaces the skin completely.

## Settings at a glance

| Field | Default | Use it to |
|-------|---------|-----------|
| `skin` | player `Steve` | Give the boss a player look. |
| `renderEntity` | none | Disguise it as another mob. Wins over `baseEntity` and over `skin`. |
| `baseEntity` | `"custom"` | Same disguise, older style. Leave as `"custom"` for bosses. |
| `scale` | `1.0` | Make it bigger or smaller, hitbox included. |
| `reach` | `0.0` | Give it extra melee reach. |

## renderEntity and baseEntity

To make a boss look like a vanilla or modded mob, give it a mob id.

```json
{
  "id": "warden_cultist",
  "displayName": "&3Warden Cultist",
  "baseEntity": "custom",
  "renderEntity": "minecraft:warden",
  "movement": "phase_walk",
  "phases": [ {} ]
}
```

| Setting | Default | What it does |
|---------|---------|--------------|
| `baseEntity` | `"custom"` | `"custom"` is the FIW body. A mob id here makes the boss look like that mob. |
| `renderEntity` | none | Same effect as a mob id in `baseEntity`, and it wins when both are set. |

The boss keeps all its FIW behavior: abilities, phases, smart movement, loot, dialogue. Only the model, and with it the hitbox, changes. Its `equipment` is still put on the disguised mob. The `skin` field is ignored.

Setting `"baseEntity": "minecraft:zombie"` on its own gives the same look. Prefer `renderEntity` with `baseEntity` left as `"custom"`: it says plainly that the mob id is only a disguise.

The id must be lowercase, like `minecraft:zombie` or `somemod:some_mob`. `/boss validate` only checks that the format is right, not that the mob exists in your pack.

For **minions** the choice matters more: `"baseEntity": "custom"` makes a full FIW minion with abilities, smart movement and skins, while a vanilla `baseEntity` makes a real vanilla mob with its own native AI and far fewer options. See [Minions](Minions).

## Size and hitbox

The hitbox follows the look. A boss with a `renderEntity` gets that mob's hitbox (an iron golem is 1.4 wide and 2.7 tall). Without one it has the player size, 0.6 wide and 1.95 tall. `scale` multiplies the model and the hitbox together.

```json
{
  "id": "colossus",
  "displayName": "&8Colossus",
  "renderEntity": "minecraft:iron_golem",
  "scale": 2.0,
  "reach": 1.5,
  "phases": [ {} ]
}
```

### Scale and reach

| Setting | Default | Range | What it does |
|---------|---------|-------|--------------|
| `scale` | `1.0` | `0.0625` to `16` | Size of model and hitbox. `2.0` is twice as big, `0.5` half. A value outside the range is clamped and validate warns. |
| `reach` | `0.0` | `0` to `16` | Extra melee reach in blocks on top of normal reach. Negative values mean none. |

- Melee reach already grows with the hitbox, so a big boss hits you without having to walk into you. A boss smaller than 1x gets a proportionally shorter reach, so a tiny boss cannot hit you from further away than you can hit it. `reach` adds blocks on top, for long weapons or small bosses.
- Ability `radius` and `range` values are **not** scaled. Set them for the boss's size.
- Spawning (`/boss spawn`, summon items, schedules) checks for room. The boss is lifted up to 3 blocks if needed. If there is still no room the spawn is refused, with the size it needs. Teleport, swap and slam skip any landing spot the boss would not fit in.
- `scale` and `reach` also work on custom minions (`"baseEntity": "custom"`). Shadow clones copy them. Difficulty [variants](Variants) keep the boss's size.
- Both the server and the clients must run the same mod version for sizes to show correctly.

## Examples

**Player skin from a name.** The simplest look change.

```json
{ "id": "notch_double", "displayName": "&bNotch Double", "skin": { "type": "player", "value": "Notch" }, "phases": [ {} ] }
```

**Custom skin file.** Put `ghoul.png` in `config/fiw_bosses/skins/` first.

```json
{
  "id": "ghoul",
  "displayName": "&2Ghoul",
  "skin": { "type": "file", "value": "ghoul", "slim": false },
  "phases": [ {} ]
}
```

**Mob disguise that keeps FIW abilities.** A warden look with teleporting movement and its own size.

```json
{
  "id": "warden_cultist",
  "displayName": "&3Warden Cultist",
  "renderEntity": "minecraft:warden",
  "movement": "phase_walk",
  "phases": [ {} ]
}
```

**Tiny, quick boss.** Half size, so it hits from closer and is harder to hit.

```json
{ "id": "imp", "displayName": "&cImp", "scale": 0.5, "speed": 0.38, "reach": 0.5, "phases": [ {} ] }
```

**Colossus.** Twice the size, with its abilities tuned for it. Remember that ability `radius` and `range` do not grow with `scale`.

```json
{
  "id": "colossus",
  "displayName": "&8Colossus",
  "renderEntity": "minecraft:iron_golem",
  "scale": 2.0,
  "phases": [
    { "abilities": [ { "type": "aoe_smash", "cooldownTicks": 80, "params": { "radius": 8 } } ] }
  ]
}
```

> [!WARNING]
> A boss with a `renderEntity` ignores `skin` completely. If your skin never shows, check that no `renderEntity` or mob id in `baseEntity` is set.

---

**Works on:** every version and loader. On 1.20.1, which has no scale attribute, the size is synced by the mod itself, with the same result. **See also:** [Boss Fields](Boss-Fields) · [Equipment](Equipment) · [Minions](Minions) · [Troubleshooting](Troubleshooting#the-skin-is-steve-or-the-wrong-size)
