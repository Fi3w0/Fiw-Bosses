<!-- role: Mobility | summary: Marks the target's spot, then teleports behind them and slashes. -->
![role: Mobility](https://img.shields.io/badge/role-Mobility-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss stops and a warning ring closes in on its target. After the windup it **teleports just behind the target** and slashes the spot where they stand.

<!-- diagram: dash count=1 label="blink" -->
![Hit area](images/blink_strike-area.svg)

> [!TIP]
> **How players beat it:** the ring follows the target until the strike, so you cannot walk out of it. Armor reduces the hit, so plan to absorb it. Other players can avoid it by staying out of the ring.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `maxRange` | `18.0` | 10 to 28 | The target must be within this many blocks for the ability to start. |
| `backstepDistance` | `2.2` | 1.5 to 4 | How far behind the target (the opposite way they are facing) the boss lands. |
| `strikeRadius` | `2.8` | 2 to 4.5 | Radius of the strike around the target's position, in blocks. Raising it also catches nearby teammates. |
| `damage` | `10.0` | 5 to 20 | Damage to each player hit, reduced by armor. Ability multipliers apply. |
| `knockback` | `0.9` | 0.4 to 1.6 | Horizontal push away from where the boss lands. A 0.35 upward push is always added. |
| `windupTicks` | `16` | 10 to 28 | Warning time before the strike, about 1.6 s. Lower gives the group less time to spread out. `0` strikes on the first step. |

This ability has no `taunt` setting.

## Examples

**Default.** The simplest useful entry.

```json
{ "type": "blink_strike", "cooldownTicks": 160 }
```

**Slow blink** for an early phase: long warning, light hit.

```json
{
  "type": "blink_strike",
  "cooldownTicks": 220,
  "params": { "windupTicks": 24, "damage": 6, "strikeRadius": 2.2 }
}
```

**Assassin** for the last phase: quick, wide and heavy.

```json
{
  "type": "blink_strike",
  "cooldownTicks": 110,
  "params": { "windupTicks": 11, "damage": 16, "strikeRadius": 3.6, "knockback": 1.3, "maxRange": 24 }
}
```

## Timeline

<!-- timeline: Ring 1.6 | Recover 0.8 | cooldown=16 -->
![Timeline](images/blink_strike-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 160`. It starts when the cast ends, about 2.4 s after it began.

## Details

- **Who is hit:** survival and adventure players near the target's position. Friendly-fire settings do not apply.
- **While casting:** the boss stands still until it teleports.
- **Aim follows the target:** during the whole windup the strike centre is the target's current position, and the boss lands behind them at the end. The strike hits the target (and anyone within `strikeRadius`, from 0.5 blocks below to 2.5 above) wherever they stand at that moment.
- **Landing spot:** the boss looks for a safe, standable spot `backstepDistance` behind the target, up to 4 blocks up or down. If none, it tries 8 spots in a circle, and if all fail it stays where it is and the strike still happens.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [rift_cleave](rift_cleave)
