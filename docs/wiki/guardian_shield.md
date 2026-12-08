<!-- role: Defense | summary: Cyan particles circle the boss, and any player who hits it gets zapped straight back. -->
For a long stretch the boss is ringed by cyan particles. Whenever a player damages it, the boss answers at once with a magic bolt that hurts that player and knocks them back. The shield does not reduce the damage the boss takes.

**How players beat it:** Hit it less often with bigger blows, or let the shield run out. The counter fires per hit and from any distance, so ranged attackers are countered too. Creative players are ignored.

| | |
|---|---|
| Hits | The player who last hit the boss (survival or adventure), at any distance |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a target |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `counterDamage` | `12.0` | Damage dealt to the attacker per counter. Multiplied by the boss's ability damage scale. |
| `counterKnockback` | `2.0` | Sideways push away from the boss. The player is also lifted by 0.4. |
| `counterWindow` | `10` | How recent the hit must be for a counter, in real ticks. `10` is 0.5 s. The ability checks every second tick, so values below `2` can miss hits. |
| `shieldRadius` | `1.5` | Radius of the particle ring, in blocks. Visual only. |
| `duration` | `300` | How long the shield stays up, in steps. `300` is about 30 s. |

## Example

```json
{ "type": "guardian_shield", "cooldownTicks": 60, "params": { "counterDamage": 12, "counterKnockback": 2, "counterWindow": 10, "shieldRadius": 1.5, "duration": 300 } }
```

## Details

- A hit counts if it reached the boss's health after the shield phase and damage protection checked it. Hits those systems fully block do not trigger a counter.
- The attacker is the player who caused the damage, so arrows and other projectiles count.
- The boss answers each hit once. Two hits in the same game tick count as one.
- A line of enchant particles shows the counter. The ability holds no movement or look locks, so it runs alongside other abilities.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the shield ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [shield](shield), [Damage Protection](Damage-Protection)
