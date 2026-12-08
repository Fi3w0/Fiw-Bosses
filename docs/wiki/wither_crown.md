<!-- role: Ranged | summary: Circles smoke and soul particles above its head, then fires wither skulls at the target one by one. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: vanilla](https://img.shields.io/badge/damage-vanilla%20projectile-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

A crown of smoke and soul particles circles above the boss's head. After a short wait the boss **fires the skulls at its target one at a time**. Each one is a real wither skull, and a few of them are the blue, more dangerous kind.

<!-- diagram: projectile range=36 blast=1 label="skulls" -->
![Hit area](images/wither_crown-area.svg)

> [!TIP]
> **How players beat it:** keep moving. Each skull aims at where you stand when it is fired, and they come one at a time. Use blocks for cover.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `skulls` | `6` | 3 to 12 | Number of skulls to fire. More skulls means a longer barrage. At least 1. |
| `orbitRadius` | `2.4` | 1.5 to 3.5 | Size of the particle crown and the spot each skull starts from, in blocks. |
| `windupTicks` | `30` | 20 to 40 | Time before the first skull, about 3 s. The players' warning. `0` fires on the first step. |
| `fireInterval` | `8` | 4 to 12 | Time between skulls, about 0.8 s. Lower means a denser stream. At least 1. |
| `speed` | `1.0` | 0.6 to 1.6 | Skull launch speed. Higher is faster and harder to dodge. |
| `range` | `36.0` | 24 to 48 | The target must be within this many blocks for the ability to start. |
| `dangerousChance` | `0.15` | 0.05 to 0.4 | Chance that each skull is the blue kind. `0` never, `1` or more always. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.**

```json
{ "type": "wither_crown", "cooldownTicks": 240, "params": { "taunt": "&8The crown is lit." } }
```

**Slow volley** for an early phase: few skulls, rarely blue.

```json
{
  "type": "wither_crown",
  "cooldownTicks": 300,
  "params": { "skulls": 4, "fireInterval": 10, "speed": 0.8, "dangerousChance": 0.05 }
}
```

**Storm** for the last phase: many skulls, fast, often blue.

```json
{
  "type": "wither_crown",
  "cooldownTicks": 200,
  "params": { "skulls": 10, "windupTicks": 22, "fireInterval": 5, "speed": 1.4, "dangerousChance": 0.3 }
}
```

## Timeline

<!-- timeline: Windup 3 | Skulls 5.7 | cooldown=24 -->
![Timeline](images/wither_crown-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 240`. At the defaults the last skull flies at about 7 s and the ability ends at about 8.7 s. The cooldown starts then.

## Details

- **Who is hit:** whatever the skull flies into. It is a normal vanilla wither skull owned by the boss. This ability has no damage setting.
- **Starts when:** the target is within `range` blocks. The boss keeps moving and fighting, and looks at the target.
- **The crown:** the particles show the skulls still to fire. They are not real until fired.
- **Aim:** each skull is aimed at the target's body at the moment it is fired, with no lead. If the target is gone, it flies outward from the crown.
- **Blue skulls:** the vanilla blue skull. Like any wither skull, its explosion can break blocks when the game's mob griefing rule is on.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [singularity_cannon](singularity_cannon)
