<!-- role: Area | summary: Marks spots around the target, then stone columns burst up and launch players. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **marks a set of spots** around where its target stands with pulsing red rings. After about 4 seconds, stone and cobblestone columns burst out of every marked spot and throw up any player standing there. The columns are only flying blocks: the world is never changed.

<!-- diagram: zone radius=10 label="spikes" -->
![Hit area](images/ground_spike-area.svg)

> [!TIP]
> **How players beat it:** leave the marked ground during the warning, and do not stand next to a ring. The spots are fixed when the cast starts, so keep moving and nothing follows you. Only a small square around each spot is hit.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `10.0` | 6 to 14 | Size of the pattern around the target, in blocks. The outer ring sits at 85% of it, the inner ring at 40%. Also sets the start distance (`radius` + 8). |
| `spikeCount` | `8` | 6 to 16 | Total number of spikes. A third (rounded down) go on the inner ring, the rest on the outer ring. More spikes leave fewer safe tiles. `0` or less makes no spikes. |
| `damage` | `12.0` | 6 to 18 | Damage to each player caught. It ignores armor. Multiplied by the boss's ability damage scale. |
| `knockback` | `2.5` | 1 to 3 | Upward speed added to each player caught. `2.5` throws players high, so fall damage can follow. There is no sideways push. |
| `markTicks` | `40` | 25 to 60 | Warning time before the spikes burst, in steps. `40` is about 4 s. Shorter is harder to react to. |
| `spikeTicks` | `20` | 10 to 30 | How long the cast keeps going after the burst, in steps. `20` is about 2 s. The boss stays locked for this time. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "ground_spike", "cooldownTicks": 180 }
```

**Gentle spikes** for an early phase: few spikes, long warning, low damage.

```json
{
  "type": "ground_spike",
  "cooldownTicks": 240,
  "params": { "spikeCount": 6, "damage": 7, "markTicks": 55, "knockback": 1.5 }
}
```

**Spike field** for the last phase: many spikes, short warning.

```json
{
  "type": "ground_spike",
  "cooldownTicks": 140,
  "params": { "radius": 12, "spikeCount": 14, "damage": 15, "markTicks": 28 }
}
```

## Timeline

<!-- timeline: Marks 4 | Burst 2 | cooldown=18 -->
![Timeline](images/ground_spike-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 180`. It counts every 2nd tick, so `180` is about 18 s, and it starts after the cast ends.

## Details

- Hits players only, not creative or spectator. Each player is hit at most once per cast.
- Starts when the target is within `radius` + 8 blocks. The boss stands still and watches the target.
- The centre is the target's feet position when the cast starts. The spots do not move afterwards, even if the target does.
- The inner ring is spaced evenly. The outer ring is turned half a gap so the two rings interleave.
- At the end of the warning each spot throws up a column of 4 flying blocks (alternating stone and cobblestone), launched at different speeds. A column block only appears where there is plain air, so a spike inside a wall, water or a chest shows fewer blocks.
- No block in the world is ever changed. The flying blocks vanish when they land, never place themselves or drop items, and that still holds if the server restarts while they are in the air.
- At the same moment every player inside a box 3 blocks wide around a spot (from half a block below it to 4 blocks above) takes the damage and the upward push. A player standing between two spots is hit only once.
- The hit check runs once, at the burst. Anyone who has left the squares by then takes nothing, and nothing hurts them afterwards.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the cast ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [earthquake](earthquake) · [shockwave](shockwave)
