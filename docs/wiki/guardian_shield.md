<!-- role: Defense | summary: Cyan particles circle the boss, and any player who hits it gets zapped straight back. -->
![role: Defense](https://img.shields.io/badge/role-Defense-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

For a long stretch the boss is ringed by cyan particles. Whenever a player damages it, the boss **answers at once with a magic bolt** that hurts that player and knocks them back. The shield does not reduce the damage the boss takes.

<!-- diagram: self label="counter shield" -->
![Hit area](images/guardian_shield-area.svg)

> [!TIP]
> **How players beat it:** hit it less often with bigger blows, or let the shield run out. The counter fires per hit and from any distance, so ranged attackers are countered too. Creative players are ignored.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `counterDamage` | `12.0` | 4 to 16 | Damage dealt to the attacker per counter. It ignores armor. Multiplied by the boss's ability damage scale. Every hit pays this, so keep it modest. |
| `counterKnockback` | `2.0` | 1 to 3 | Sideways push away from the boss. The player is also lifted by 0.4. |
| `counterWindow` | `10` | 4 to 20 | How recent the hit must be for a counter, in real ticks. `10` is 0.5 s. The ability checks every second tick, so values below `2` can miss hits. |
| `shieldRadius` | `1.5` | 1 to 3 | Radius of the particle ring, in blocks. Visual only. |
| `duration` | `300` | 100 to 400 | How long the shield stays up, in steps. `300` is about 30 s. A short shield is a window, a long one is a whole fight rule. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "guardian_shield", "cooldownTicks": 300 }
```

**Light thorns** for an early phase: short and gentle.

```json
{
  "type": "guardian_shield",
  "cooldownTicks": 400,
  "params": { "counterDamage": 5, "counterKnockback": 1.0, "duration": 120 }
}
```

**Punishing aura** for the last phase: long, heavy and a big push.

```json
{
  "type": "guardian_shield",
  "cooldownTicks": 200,
  "params": { "counterDamage": 15, "counterKnockback": 2.8, "duration": 380 }
}
```

## Timeline

<!-- timeline: Shield 30 | cooldown=30 -->
![Timeline](images/guardian_shield-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 300`. It counts every 2nd tick, so `300` is about 30 s, and it starts after the shield ends.

## Details

- Hits the player who last hit the boss (survival or adventure), at any distance.
- Starts when the boss has a target. The boss keeps moving and fighting.
- A hit counts if it reached the boss's health after the shield phase and damage protection checked it. Hits those systems fully block do not trigger a counter.
- The attacker is the player who caused the damage, so arrows and other projectiles count.
- The boss answers each hit once. Two hits in the same game tick count as one.
- A line of enchant particles shows the counter. The ability holds no movement or look locks, so it runs alongside other abilities.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the shield ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [shield](shield) · [Damage Protection](Damage-Protection)
