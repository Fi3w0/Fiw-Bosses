<!-- role: Area | summary: Marks spots around the target, then stone columns burst up and launch players. -->
The boss marks a set of spots around where its target stands with pulsing red rings. After about 4 seconds, stone and cobblestone columns burst out of every marked spot and throw up any player standing there.

**How players beat it:** Leave the marked ground during the warning, and do not stand next to a ring. The spots are fixed when the cast starts, so keep moving and nothing follows you. Only a small square around each spot is hit.

| | |
|---|---|
| Hits | Players only, not creative or spectator. Each player is hit at most once per cast. |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still and watches the target |
| Starts when | Target within `radius` + 8 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `10.0` | Size of the pattern around the target, in blocks. The outer ring sits at 85% of it, the inner ring at 40%. Also sets the start distance (`radius` + 8). |
| `spikeCount` | `8` | Total number of spikes. A third (rounded down) go on the inner ring, the rest on the outer ring. `0` or less makes no spikes. |
| `damage` | `12.0` | Damage to each player caught. Multiplied by the boss's ability damage scale. |
| `knockback` | `2.5` | Upward speed added to each player caught. `2.5` throws players high. There is no sideways push. |
| `markTicks` | `40` | Warning time before the spikes burst, in steps. `40` is about 4 s. |
| `spikeTicks` | `20` | How long the cast keeps going after the burst, in steps. `20` is about 2 s. The boss stays locked for this time. |

## Example

```json
{ "type": "ground_spike", "cooldownTicks": 180, "params": { "radius": 10, "spikeCount": 8, "damage": 12, "knockback": 2.5, "markTicks": 40, "spikeTicks": 20 } }
```

## Details

- The centre is the target's feet position when the cast starts. The spots do not move afterwards, even if the target does.
- The inner ring is spaced evenly. The outer ring is turned half a gap so the two rings interleave.
- At the end of the warning each spot throws up a column of 4 flying blocks (alternating stone and cobblestone), launched at different speeds. A column block only appears where there is plain air, so a spike inside a wall, water or a chest shows fewer blocks.
- No block in the world is ever changed. The flying blocks vanish when they land, never place themselves or drop items, and that still holds if the server restarts while they are in the air.
- At the same moment every player inside a box 3 blocks wide around a spot (from half a block below it to 4 blocks above) takes the damage and the upward push. A player standing between two spots is hit only once.
- The hit check runs once, at the burst. Anyone who has left the squares by then takes nothing, and nothing hurts them afterwards.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the cast ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [earthquake](earthquake), [shockwave](shockwave)
