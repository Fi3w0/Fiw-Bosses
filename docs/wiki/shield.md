<!-- role: Defense | summary: Below 60% health, the boss takes much less damage for a few seconds. -->
A glowing ring of end-rod sparks appears around the boss and most incoming damage is cut for a while. It only works once the boss is below 60% health, so it is a defence for the second half of a fight.

**How players beat it:** Wait it out or switch to something else (minions, positioning) while the sparks are up, then spend your burst damage when the ring breaks.

| | |
|---|---|
| Hits | Nothing, it only protects the boss |
| Damage | None |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss is below 60% of its maximum health (fixed, not configurable) and the cooldown is over |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `durationTicks` | `60` | How long the shield lasts: `60`, about 6 s. `0` or less ends it right away. |
| `damageReduction` | `0.8` | Share of damage removed, from `0` to `1` (values outside are clamped). `0.8` means players deal 20% of normal damage, `1` makes the boss take no damage. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the shield goes up. `&` colour codes work. |

## Example

```json
{ "type": "shield", "cooldownTicks": 200, "params": { "durationTicks": 80, "damageReduction": 0.7, "taunt": "&bYour blows are nothing!" } }
```

## Details

- The first shield is not instant: the cooldown starts at half of `cooldownTicks`. With `200` that is about 10 s into the fight (or after a phase change, which rebuilds the abilities).
- After the shield ends, the full `cooldownTicks` counts before the next one (`200` is about 20 s). It only comes back if health is still under 60%.
- The reduction is applied after damage protection and adaptation rules (see [Damage Protection](Damage-Protection)) as one more multiplier, and applies to every damage source.
- It is separate from the [Phases](Phases) shield phase with pylons.
- It holds no locks, so it runs alongside other abilities.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [heal](heal), [Damage Protection](Damage-Protection), [Phases](Phases#shield-phase-pylons)
