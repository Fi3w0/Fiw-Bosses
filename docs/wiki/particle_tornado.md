<!-- role: Area | summary: A particle funnel at the boss's feet that can burn, hurt and drag players in. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **plants a rising funnel of particles** on the spot where it stood and holds still while it spins. With `damage` or `fire` set, everything inside is pulled toward the centre every half second and takes the damage or burns. With neither, it is only a visual.

<!-- diagram: circle radius=4 label="funnel" -->
![Hit area](images/particle_tornado-area.svg)

> [!TIP]
> **How players beat it:** stay out of the funnel. It stays where it started and does not follow the boss, though the boss cannot move while it lasts. It gets wider toward the top, so low ground near the base is the safest way in.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `maxRadius` | `4.0` | 3 to 8 | Radius at the top of the funnel, in blocks. Also the half-width of the search box for victims. Bigger means a larger danger zone. |
| `size` | none | | Alias for `maxRadius`, used only if `maxRadius` is missing. |
| `height` | `6.0` | 4 to 10 | Height of the funnel in blocks. At least `0.5`, lower values are raised to `0.5`. |
| `duration` | `100` | 60 to 200 | How long it lasts, in steps. `100` is about 10 s. Longer means the boss is rooted for longer. |
| `rotationSpeed` | `12.0` | -30 to 30 | Degrees the funnel turns each step. Negative values spin it the other way. Only changes how it looks. |
| `spinSpeed` | none | | Alias for `rotationSpeed`, used only if `rotationSpeed` is missing. |
| `disks` | `14` | 8 to 24 | Number of particle rings stacked in the funnel. Only changes how it looks. |
| `damage` | `0.0` | 1 to 4 | Damage dealt every 5 steps (about 0.5 s) to everything inside, reduced by armor. `0` or less deals none. |
| `fire` | `false` | | If `true`, everything inside is set on fire every 5 steps. |
| `fireSeconds` | `4` | 2 to 8 | Burn time in seconds when `fire` is on. A longer existing burn is not shortened. |
| `particle` | `minecraft:flame` | | Main particle. Must be a plain particle with no extra data (flame, smoke, soul and so on). An unknown or unsuitable id falls back to flame. |
| `accentParticle` | `minecraft:smoke` | | Second particle sprinkled through the funnel. Same rules, falls back to smoke. |
| `twist` | `22.0` | 10 to 40 | Degrees of spiral offset between one ring and the next. Only changes how it looks. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A pure visual with a message. Add `damage` to make it dangerous.

```json
{
  "type": "particle_tornado",
  "cooldownTicks": 180,
  "params": { "damage": 1.5, "taunt": "&5&lThe vortex consumes you!" }
}
```

**Warning swirl** for an early phase: small, short, no fire.

```json
{
  "type": "particle_tornado",
  "cooldownTicks": 240,
  "params": { "maxRadius": 3.0, "height": 5.0, "duration": 60, "damage": 1.0 }
}
```

**Firestorm** for the last phase: wide, tall and burning.

```json
{
  "type": "particle_tornado",
  "cooldownTicks": 160,
  "params": {
    "maxRadius": 5.0, "height": 7.0, "duration": 120,
    "spinSpeed": 10.0, "twist": 24.0, "disks": 14,
    "damage": 2.0, "fire": true, "fireSeconds": 4,
    "particle": "minecraft:flame", "accentParticle": "minecraft:smoke"
  }
}
```

## Timeline

<!-- timeline: Funnel 10 | cooldown=18 -->
![Timeline](images/particle_tornado-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 180`. It counts every 2nd tick, so `180` is about 18 s, and it starts after the tornado ends.

## Details

- Hits any mob or player the boss may hit. Friendly-fire settings apply. Damage is a normal mob attack, so armor applies.
- Starts when the boss has a living target (no distance limit). The boss stands still while it lasts.
- The funnel is anchored where the boss stood when the cast began. It does not move with the boss.
- Every 5 steps the ability looks for living entities from the ground up to `height`. The allowed radius grows with height: `maxRadius` x (height reached / `height`) + 1 block. Each one gets the damage and fire, and a pull of 0.3 toward the centre plus a small 0.15 lift.
- If `damage` is `0` and `fire` is off, nothing is hit and nothing is pulled.
- The search box reaches `maxRadius` to each side of the centre, so nothing farther out than that is hit, even though the funnel test allows 1 extra block near the top.
- The cast ends with a small burst of soul particles. It is only a visual.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the tornado ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [moving_tornado](moving_tornado) · [pull](pull) · [flames](flames)
