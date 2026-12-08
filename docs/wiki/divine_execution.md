<!-- role: Special | summary: Walks up to a player, holds them in the air for seconds, then throws them with heavy damage. -->
When a player gets close, the boss rushes them, lifts them 3 blocks above itself and holds them pinned in the air. A message can warn everyone nearby. After the hold the boss throws the player away and deals heavy damage.

**How players beat it:** Keep more than `approachRange` blocks from the boss, or stay out of reach for the 4 seconds it chases. Once you are lifted you are pinned in place and cannot walk away. You can still use items and attack, so heal up for the throw or have teammates stop the boss.

| | |
|---|---|
| Hits | One player: the boss's target, only if it is a player (survival or adventure) |
| Damage | Magic, ignores armor, once at the throw |
| Boss while casting | Stands still while holding the player. It walks toward the player first, up to 4 s. |
| Starts when | The boss's target is a player within `approachRange` blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `grabRange` | `4.0` | The boss grabs the player once it is this close, in blocks. Smaller than `approachRange` means the boss must walk up. |
| `approachRange` | `6.0` | The ability can only start if the target is within this distance. |
| `liftDuration` | `60` | How long the player is held, in steps. `60` is about 6 s. `0` or less throws right after the grab. |
| `throwDamage` | `20.0` | Damage dealt at the throw. Multiplied by the boss's ability damage scale. |
| `throwPower` | `2.5` | Horizontal speed given to the player when thrown, in the direction the boss is facing. Negative values throw them behind the boss. |
| `liftMessage` | none | Chat line sent to players within 64 blocks when the player is lifted. Empty or missing sends nothing. `&` colour codes work. |

## Example

```json
{ "type": "divine_execution", "cooldownTicks": 400, "params": { "grabRange": 4, "approachRange": 6, "liftDuration": 80, "throwDamage": 20, "throwPower": 2.5, "liftMessage": "&c&lYou will face divine judgment." } }
```

## Details

- Phase one is the approach. The boss walks at the player (speed 1.4) and faces them. If it has not come within `grabRange` after 40 steps (about 4 s), the ability ends without anything happening, and the cooldown starts.
- Phase two is the hold. Every step the player is teleported to a point 3.2 blocks above the boss and their speed is set to zero. They cannot move away, but they can still use items, attack and be hurt by other things.
- Phase three is one step: the player gets the throw speed in the boss's facing direction plus 0.9 upward, and takes the damage.
- The ability ends at any point if the grabbed player dies, logs off, or switches to creative or spectator.
- There is no `taunt` setting. Use `liftMessage`.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the throw.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [pull](pull), [charge](charge)
