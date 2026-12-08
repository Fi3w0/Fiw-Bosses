<!-- role: Defense | summary: Below 60% health, the boss takes much less damage for a few seconds. -->
![role: Defense](https://img.shields.io/badge/role-Defense-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

A glowing ring of end-rod sparks appears around the boss and **most incoming damage is cut** for a while. It only works once the boss is below 60% health, so it is a defence for the second half of a fight.

<!-- diagram: self label="shield" -->
![Hit area](images/shield-area.svg)

> [!TIP]
> **How players beat it:** wait it out or switch to something else (minions, positioning) while the sparks are up, then spend your burst damage when the ring breaks.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `durationTicks` | `60` | 40 to 100 | How long the shield lasts: `60`, about 6 s. Longer means a longer wait for players. `0` or less ends it right away. |
| `damageReduction` | `0.8` | 0.4 to 0.9 | Share of damage removed, from `0` to `1` (values outside are clamped). `0.8` means players deal 20% of normal damage, `1` makes the boss take no damage. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the shield goes up. `&` colour codes work. |

## Examples

**Default, with a taunt.** Raises a shield below 60% health.

```json
{"type": "shield", "cooldownTicks": 200, "params": {"taunt": "&bYour blows are nothing!"}}
```

**Early phase:** short and weak, with a long gap.

```json
{
  "type": "shield",
  "cooldownTicks": 300,
  "params": {
    "durationTicks": 40,
    "damageReduction": 0.5
  }
}
```

**Last phase:** long and strong, back quickly.

```json
{
  "type": "shield",
  "cooldownTicks": 160,
  "params": {
    "durationTicks": 100,
    "damageReduction": 0.9
  }
}
```

## Timeline

<!-- timeline: Shield 6 | cooldown=20 -->
![Timeline](images/shield-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 200`. After the shield ends the full cooldown counts before the next one.

## Details

- Hits nothing and does no damage, it only protects the boss. Starts when the boss is below 60% of its maximum health (fixed, not configurable) and the cooldown is over.
- The first shield is not instant: the cooldown starts at half of `cooldownTicks`. With `200` that is about 10 s into the fight (or after a phase change, which rebuilds the abilities).
- After the shield ends, the full `cooldownTicks` counts before the next one (`200` is about 20 s). It only comes back if health is still under 60%.
- The reduction is applied after damage protection and adaptation rules (see [Damage Protection](Damage-Protection)) as one more multiplier, and applies to every damage source.
- It is separate from the [Phases](Phases) shield phase with pylons.
- It holds no locks, so it runs alongside other abilities.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [heal](heal) · [Damage Protection](Damage-Protection) · [Phases](Phases#shield-phase-pylons)
