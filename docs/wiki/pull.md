<!-- role: Control | summary: A portal vortex drags every nearby player toward the boss for about 2 s. -->
Portal particles spiral inward and every player in range is dragged toward the boss, harder the farther out they are. It does no damage. Use it to force players into melee range or into another ability's area.

**How players beat it:** Break line by moving or jumping away with speed, or use the pull deliberately to close in. Move toward the edge of the pull's radius early. The pull is strongest at the edge.

| | |
|---|---|
| Hits | Players only (including creative mode), inside a sphere of `radius` blocks around the boss's feet |
| Damage | None |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a living target (any distance) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `10.0` | Size of the pull sphere in blocks. No clamp. |
| `strength` | `0.8` | Pull force at the very edge of the radius, applied every step. Closer players are pulled with `strength x distance / radius`, so half as hard at half the radius. A negative value pushes players away. |
| `duration` | `20` | How long it lasts: `20`, about 2 s. `0` or less makes it end at once. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when it starts. `&` colour codes work. |

## Example

```json
{ "type": "pull", "cooldownTicks": 160, "params": { "radius": 12.0, "strength": 1.5, "duration": 30, "taunt": "&5&lCome here!" } }
```

## Details

- Players closer than 1.5 blocks to the boss are not pulled any more, so they do not get stuck inside it.
- The pull has a small upward part (30% of the vertical direction to the boss's chest).
- At the end, an implosion burst of portal particles and an Enderman sound play.
- Other mobs are not pulled.
- `cooldownTicks` (default `60` when left out) starts when the vortex ends. `160` is about 16 s.
- It holds no locks, so it runs alongside other abilities, which is what makes it a good setup for [aoe_smash](aoe_smash) or [melee_slash](melee_slash).

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [swap](swap), [aoe_smash](aoe_smash), [shockwave](shockwave)
