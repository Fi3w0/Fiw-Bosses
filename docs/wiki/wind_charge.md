<!-- role: Mobility | summary: Leaps at the target and slams down with a mace-style shockwave. -->
![role: Mobility](https://img.shields.io/badge/role-Mobility-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: 1.20.1 differs](https://img.shields.io/badge/works%20on-1.20.1%20differs-d4a72c?style=flat-square)

The boss **jumps high toward its target** and, when it lands, smashes the ground with a burst of wind. Everything close to the landing spot takes damage and is thrown up and away. The damage is set by this ability, not by the item the boss holds, so a boss can wield a mace for looks and hit for any amount.

<!-- diagram: circle radius=3 label="slam" -->
![Hit area](images/wind_charge-area.svg)

> [!TIP]
> **How players beat it:** watch where the boss will come down and be more than `radius` blocks from that spot when it lands. The leap is short, so you can usually simply back away.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `damage` | `8.0` | 4 to 16 | Base damage on landing, reduced by armor. Ability multipliers apply. |
| `fallDamagePerBlock` | `0.0` | 0 to 2 | Extra damage for each block the boss fell from the top of its leap to the landing. `0` means no bonus. |
| `maxFallBonus` | `20.0` | 4 to 20 | Most extra damage the fall bonus can add. |
| `radius` | `3.0` | 2.5 to 6 | Slam radius in blocks, measured from the boss. Bigger is harder to avoid. |
| `knockback` | `1.1` | 0.6 to 1.8 | Horizontal push away from the boss. |
| `launchPower` | `0.7` | 0.4 to 1.2 | Upward push on everything hit. Big values mean fall damage for players. |
| `jumpPower` | `1.0` | 0.8 to 1.3 | Upward speed of the leap. Vanilla jump is about 0.42. Higher gives a longer hang time, so more warning. |
| `horizontalSpeed` | `0.5` | 0.3 to 0.8 | Forward speed of the leap, in blocks per game tick at takeoff. It fades quickly in the air. |
| `selfNoFallDamage` | `true` | | The boss takes no fall damage from the landing. |
| `minRange` | `3.0` | 2 to 6 | The target must be at least this far for the ability to start. |
| `maxRange` | `12.0` | 6 to 12 | The target must be no farther than this. Above about 8 the slam can land short, see Details. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the leap starts. `&` colour codes work. |

## Examples

**Default, with a taunt.**

```json
{ "type": "wind_charge", "cooldownTicks": 200, "params": { "taunt": "&bFeel the wind!" } }
```

**Hop** for an early phase: small slam, low damage.

```json
{
  "type": "wind_charge",
  "cooldownTicks": 260,
  "params": { "damage": 5, "radius": 2.5, "knockback": 0.8, "launchPower": 0.5 }
}
```

**Meteor leap** for the last phase: wide slam that grows with the fall.

```json
{
  "type": "wind_charge",
  "cooldownTicks": 140,
  "params": {
    "damage": 12, "fallDamagePerBlock": 1.0, "maxFallBonus": 8, "radius": 5,
    "knockback": 1.5, "jumpPower": 1.2
  }
}
```

## Timeline

<!-- timeline: Leap 1.25 | cooldown=20 -->
![Timeline](images/wind_charge-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 200`. It starts when the boss lands.

## Details

- **Who is hit:** any mob the boss may hit, including creative players (they take no damage). Friendly-fire settings apply.
- **Starts when:** the boss is standing on the ground and the target is between `minRange` and `maxRange` blocks away. While leaping it cannot walk, turn or jump on its own until it lands.
- **The leap:** at the defaults it lasts about 1.25 s, rises about 6 blocks and carries the boss about 5 blocks forward. Targets farther than that are not reached, so `maxRange` above about 8 makes the slam land short.
- **The slam:** triggers on the first landing after the boss has been airborne for a moment. If the boss never lands, the ability gives up after about 10 s.
- **Fall bonus:** `fallDamagePerBlock` x the blocks fallen from the highest point, capped at `maxFallBonus`.
- **Hit shape:** every allowed entity whose position is within `radius` of the boss. Hit entities are pushed away with `knockback` and up with `launchPower`.
- **Holding a real mace:** a mace in the boss's hand gets the normal vanilla smash on its own. The two are independent.

> [!NOTE]
> On 1.20.1 the wind particles and sound are different, because Minecraft 1.20.1 has no wind charge effects.

---

**Works on:** every version and loader, with the 1.20.1 effect difference above. **See also:** [Abilities](Abilities) · [Equipment](Equipment) · [Factions](Factions)
