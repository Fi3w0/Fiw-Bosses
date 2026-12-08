<!-- role: Mobility | summary: Leaps at the target and slams down with a mace-style shockwave. -->
The boss jumps high toward its target and, when it lands, smashes the ground with a burst of wind. Everything close to the landing spot takes damage and is thrown up and away. The damage is set by this ability, not by the item the boss holds, so a boss can wield a mace for looks and hit for any amount.

**How players beat it:** Watch where the boss will come down and be more than `radius` blocks from that spot when it lands. The leap is short, so you can usually simply back away.

| | |
|---|---|
| Hits | Any mob the boss may hit, including creative players (they take no damage). Friendly-fire settings apply. |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Leaps: it cannot walk, turn or jump on its own until it lands |
| Starts when | The boss is standing on the ground and the target is between `minRange` and `maxRange` blocks away |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `damage` | `8.0` | Base damage on landing. Ability multipliers apply. |
| `fallDamagePerBlock` | `0.0` | Extra damage for each block the boss fell from the top of its leap to the landing. `0` = no bonus. |
| `maxFallBonus` | `20.0` | Most extra damage the fall bonus can add. |
| `radius` | `3.0` | Slam radius in blocks, measured from the boss. |
| `knockback` | `1.1` | Horizontal push away from the boss. |
| `launchPower` | `0.7` | Upward push on everything hit. |
| `jumpPower` | `1.0` | Upward speed of the leap. Vanilla jump is about 0.42. |
| `horizontalSpeed` | `0.5` | Forward speed of the leap, in blocks per game tick at takeoff. It fades quickly in the air. |
| `selfNoFallDamage` | `true` | The boss takes no fall damage from the landing. |
| `minRange` | `3.0` | The target must be at least this far for the ability to start. |
| `maxRange` | `12.0` | The target must be no farther than this. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the leap starts. `&` colour codes work. |

## Example

```json
{ "type": "wind_charge", "cooldownTicks": 200, "params": { "damage": 12, "fallDamagePerBlock": 1.0, "maxFallBonus": 8, "radius": 4, "taunt": "&bFeel the wind!" } }
```

## Details

- **The leap:** at the defaults it lasts about 1.25 s, rises about 6 blocks and carries the boss about 5 blocks forward. Targets farther than that are not reached, so `maxRange` above about 8 makes the slam land short.
- **The slam:** triggers on the first landing after the boss has been airborne for a moment. If the boss never lands, the ability gives up after about 10 s.
- **Fall bonus:** `fallDamagePerBlock` x the blocks fallen from the highest point, capped at `maxFallBonus`.
- **Hit shape:** every allowed entity whose position is within `radius` of the boss. Hit entities are pushed away with `knockback` and up with `launchPower`.
- **Cooldown:** starts when the boss lands.
- **Holding a real mace:** a mace in the boss's hand gets the normal vanilla smash on its own. The two are independent.

**Works on:** every version and loader. On 1.20.1 the wind particles and sound are different, because Minecraft 1.20.1 has no wind charge effects.

**See also:** [Abilities](Abilities), [Equipment](Equipment), [Factions](Factions)
