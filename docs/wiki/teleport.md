<!-- role: Mobility | summary: Blinks right behind a distant target. -->
When the target is far away, the boss vanishes in a purple burst and reappears right behind it, facing it. Use it to stop players from kiting a boss with a bow or from standing off at range.

**How players beat it:** Expect it when you keep your distance, and be ready to turn around. It does no damage by itself, so pair it with an attack ability and watch for that follow-up.

| | |
|---|---|
| Hits | Nothing, it only moves the boss |
| Damage | None |
| Boss while casting | Instant, no windup |
| Starts when | Target at least `minDistance` blocks away (no upper limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `minDistance` | `8.0` | The boss only teleports when the target is at least this far away (measured in 3D). `0` or less means it can teleport at any range. |
| `maxDistance` | `20.0` | Read from the config but not used. It changes nothing, the boss teleports from any distance above `minDistance`. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks. Only after a successful teleport, and then 40% of the time. `&` colour codes work. |

## Example

```json
{ "type": "teleport", "cooldownTicks": 120, "params": { "minDistance": 10.0, "taunt": "&5Behind you." } }
```

## Details

- The boss first tries a spot 2.5 blocks behind the target (the opposite way from where the target looks). If that spot is blocked it tries up to 10 random spots 2 to 5 blocks from the target.
- A spot is valid when it has two free blocks of air, solid ground below, room for the boss's size, and is within 2 blocks below to 3 blocks above the target's feet.
- If no spot works, the boss stays where it is. The cooldown still starts, so a failed try costs the full cooldown.
- After a successful jump the boss looks at the target.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `120` is about 12 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [swap](swap), [charge](charge), [dodge](dodge)
