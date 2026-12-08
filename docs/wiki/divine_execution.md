<!-- role: Special | summary: Walks up to a player, holds them in the air for seconds, then throws them with heavy damage. -->
![role: Special](https://img.shields.io/badge/role-Special-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

When a player gets close, the boss **rushes them, lifts them 3 blocks above itself** and holds them pinned in the air. A message can warn everyone nearby. After the hold the boss throws the player away and deals heavy damage.

<!-- diagram: dash count=1 label="rush and grab" -->
![Hit area](images/divine_execution-area.svg)

> [!TIP]
> **How players beat it:** keep more than `approachRange` blocks from the boss, or stay out of reach for the 4 seconds it chases. Once you are lifted you are pinned in place and cannot walk away. You can still use items and attack, so heal up for the throw or have teammates stop the boss.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `grabRange` | `4.0` | 2.5 to 5 | The boss grabs the player once it is this close, in blocks. Smaller than `approachRange` means the boss must walk up. |
| `approachRange` | `6.0` | 4 to 10 | The ability can only start if the target is within this distance. Bigger means it triggers from farther away. |
| `liftDuration` | `60` | 40 to 100 | How long the player is held, in steps. `60` is about 6 s. A longer hold gives teammates more time to react. `0` or less throws right after the grab. |
| `throwDamage` | `20.0` | 10 to 30 | Damage dealt at the throw. It ignores armor. Multiplied by the boss's ability damage scale. |
| `throwPower` | `2.5` | 1.5 to 3.5 | Horizontal speed given to the player when thrown, in the direction the boss is facing. Negative values throw them behind the boss. |
| `liftMessage` | none | | Chat line sent to players within 64 blocks when the player is lifted. Empty or missing sends nothing. `&` colour codes work. |

## Examples

**Default, with a message.** A good first version to test in your arena. There is no `taunt` setting, use `liftMessage`.

```json
{
  "type": "divine_execution",
  "cooldownTicks": 400,
  "params": { "liftMessage": "&c&lYou will face divine judgment." }
}
```

**Short grab** for an early phase: brief hold, light damage.

```json
{
  "type": "divine_execution",
  "cooldownTicks": 600,
  "params": { "liftDuration": 40, "throwDamage": 12 }
}
```

**Executioner** for the last phase: long hold, wide trigger, heavy throw.

```json
{
  "type": "divine_execution",
  "cooldownTicks": 300,
  "params": {
    "approachRange": 9, "liftDuration": 90, "throwDamage": 26, "throwPower": 3.0,
    "liftMessage": "&4&lKneel."
  }
}
```

## Timeline

<!-- timeline: Chase up to 4 | Hold 6 | cooldown=40 -->
![Timeline](images/divine_execution-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 400`. It counts every 2nd tick, so `400` is about 40 s, and it starts after the throw. The chase ends as soon as the boss is within `grabRange`, so it is often shorter than 4 s.

## Details

- Hits one player: the boss's target, only if it is a player (survival or adventure). The damage is magic and lands once, at the throw.
- Starts when the boss's target is a player within `approachRange` blocks. The boss stands still while holding the player, and walks toward them first, up to 4 s.
- Phase one is the approach. The boss walks at the player (speed 1.4) and faces them. If it has not come within `grabRange` after 40 steps (about 4 s), the ability ends without anything happening, and the cooldown starts.
- Phase two is the hold. Every step the player is teleported to a point 3.2 blocks above the boss and their speed is set to zero. They cannot move away, but they can still use items, attack and be hurt by other things.
- Phase three is one step: the player gets the throw speed in the boss's facing direction plus 0.9 upward, and takes the damage.
- The ability ends at any point if the grabbed player dies, logs off, or switches to creative or spectator.
- There is no `taunt` setting. Use `liftMessage`.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the throw.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [pull](pull) · [charge](charge)
