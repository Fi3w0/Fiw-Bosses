<!-- role: Ranged | summary: A blazing arrow that flies through walls and explodes on the first player it meets. -->
The boss charges a fire arrow for a couple of seconds, then fires it in a straight line at where the target stood. It explodes when it passes close to any player or when it reaches its range, and the blast hurts every player nearby, more at the centre.

**How players beat it:** Move sideways once the arrow is fired. Its line is locked at the end of the charge, and it explodes at the end of its range even if nobody was hit. Stay outside `explosionRadius` of the blast.

| | |
|---|---|
| Hits | Players only (creative players take no damage anyway) |
| Damage | Magic, ignores armor. Falls off in a straight line from full `damage` at the centre to 0 at the edge. |
| Boss while casting | Keeps moving but cannot turn away from the target |
| Starts when | The boss has a living target (no distance limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `chargeTime` | `25` | Charge before firing, in steps. `25` is about 2.5 s. `0` or less fires on the first step. |
| `damage` | `20.0` | Damage at the centre of the blast. Multiplied by the boss's ability damage scale. |
| `explosionRadius` | `4.0` | Blast radius in blocks. Damage and knockback fade to 0 at this distance. |
| `speed` | `2.5` | Blocks the arrow flies each step (about 25 blocks a second). Minimum `0.1`, lower values are raised to `0.1`. |
| `range` | `25.0` | Blocks the arrow flies before it explodes on its own. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "fire_arrow", "cooldownTicks": 160, "params": { "chargeTime": 25, "damage": 20, "explosionRadius": 4, "speed": 2.5, "range": 25, "taunt": "&6Burn." } }
```

## Details

- During the charge the boss turns toward its target and swirling flames shrink around it. A pling sounds at the halfway point.
- When the charge ends the arrow leaves the boss at chest height, aimed at the target's body at that moment. The aim is never updated after that.
- The arrow ignores blocks and flies through walls. It checks for players in a box 2 blocks wide around its tip, so a near miss still detonates it. Any player triggers it, including creative players.
- No blocks are broken.
- The blast hits players inside the radius. Knockback is 1.5 times the damage fade factor, pointing away from the blast, including up or down.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the explosion.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [ranged_projectile](ranged_projectile), [orb_throw](orb_throw), [crimson_slash](crimson_slash)
