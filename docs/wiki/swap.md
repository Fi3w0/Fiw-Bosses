<!-- role: Mobility | summary: Instantly trades places with the target. -->
![role: Mobility](https://img.shields.io/badge/role-Mobility-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss and its current target **swap positions** in a burst of portal particles. Use it to drag a player into the middle of the boss's area abilities, or to break up players who stay at range.

<!-- diagram: dash count=1 label="swap" -->
![Hit area](images/swap-area.svg)

> [!TIP]
> **How players beat it:** do not stand near an area attack's windup. The swap does no damage by itself, but you land where the boss was and the boss lands where you were.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `minDistance` | `3.0` | 2 to 6 | Does not swap if the target is closer than this (3D distance). `0` allows it at any close range. |
| `maxDistance` | `20.0` | 12 to 30 | Does not swap if the target is farther than this. Raise it to catch players who snipe from range. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when a swap happens. `&` colour codes work. |

## Examples

**Default, with a taunt.** Swaps with targets 3 to 20 blocks away.

```json
{"type": "swap", "cooldownTicks": 90, "params": {"taunt": "&5&lSurprise!"}}
```

**Early phase:** rare, and only at medium range.

```json
{
  "type": "swap",
  "cooldownTicks": 200,
  "params": {
    "minDistance": 5.0,
    "maxDistance": 14.0
  }
}
```

**Last phase:** frequent and long reach.

```json
{"type": "swap", "cooldownTicks": 60, "params": {"minDistance": 4.0, "maxDistance": 28.0}}
```

## Details

- Hits its current target (usually a player) by moving it. No damage. It is instant and the boss keeps moving and fighting afterwards. Starts when the target is between `minDistance` and `maxDistance` blocks away.
- The swap is exact: the boss takes the target's position and the target takes the boss's old position. Nothing checks whether the boss's old spot is safe for the target.
- If the boss would not fit at the target's spot (a large boss in a small gap), nothing happens, no taunt is sent, and the cooldown still starts.
- Both spots get portal and smoke bursts and an Enderman sound at a lower and a higher pitch.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `90` is about 9 s.
- It holds no locks, so it runs alongside other abilities and pairs well with a quick area attack.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [teleport](teleport) · [pull](pull) · [aoe_smash](aoe_smash)
