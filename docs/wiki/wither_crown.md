<!-- role: Ranged | summary: Circles smoke and soul particles above its head, then fires wither skulls at the target one by one. -->
A crown of smoke and soul particles circles above the boss's head. After a short wait the boss fires the skulls at its target one at a time. Each one is a real wither skull, and a few of them are the blue, more dangerous kind.

**How players beat it:** Keep moving. Each skull aims at where you stand when it is fired, and they come one at a time. Use blocks for cover.

| | |
|---|---|
| Hits | Whatever the skull flies into. It is a normal vanilla wither skull owned by the boss. |
| Damage | Vanilla wither skull damage and effects. This ability has no damage setting. |
| Boss while casting | Keeps moving and fighting, and looks at the target |
| Starts when | Target within `range` blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `skulls` | `6` | Number of skulls to fire. Minimum 1. |
| `orbitRadius` | `2.4` | Size of the particle crown and the spot each skull starts from, in blocks. |
| `windupTicks` | `30` | Time before the first skull, about 3 s. `0` fires on the first step. |
| `fireInterval` | `8` | Time between skulls, about 0.8 s. Minimum 1. |
| `speed` | `1.0` | Skull launch speed. Higher is faster. |
| `range` | `36.0` | The target must be within this many blocks for the ability to start. |
| `dangerousChance` | `0.15` | Chance that each skull is the blue kind. `0` = never, `1` or more = always. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "wither_crown", "cooldownTicks": 240, "params": { "skulls": 8, "fireInterval": 6, "dangerousChance": 0.25, "taunt": "&8The crown is lit." } }
```

## Details

- **Timing at the defaults:** about 3 s of windup, then 6 skulls about 0.8 s apart (the last at about 7 s), and the ability ends at about 8.7 s. The cooldown starts then.
- **The crown:** the particles show the skulls still to fire. They are not real until fired.
- **Aim:** each skull is aimed at the target's body at the moment it is fired, with no lead. If the target is gone, it flies outward from the crown.
- **Blue skulls:** the vanilla blue skull. Like any wither skull, its explosion can break blocks when the game's mob griefing rule is on.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases)
