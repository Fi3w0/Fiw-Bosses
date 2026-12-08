<!-- role: Area | summary: The boss leaps, then fires a full circle of lightning blades along the ground. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss jumps straight up, is immune on the way up, and channels crackling energy for a second or two. Then it **fires a ring of blades along the ground** in every direction. Each blade flies out a fixed distance and hurts players it touches.

<!-- diagram: circle radius=12 label="blades" -->
![Hit area](images/lightning_radial-area.svg)

> [!TIP]
> **How players beat it:** jump over the blades or stand in the gap between two of them, farther from the boss where the gaps are wider. Distance also works: blades stop at `bladeRange`.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `bladeCount` | `20` | 12 to 32 | Number of blades, spread evenly in a circle. Fewer blades mean wider gaps to hide in, more blades leave almost none. At least `1`, lower values are raised to `1`. |
| `bladeRange` | `12.0` | 8 to 20 | How far each blade flies, in blocks. Players beyond it are safe. |
| `damage` | `16.0` | 8 to 22 | Damage per blade hit. It ignores armor. Multiplied by the boss's ability damage scale. |
| `channelTime` | `16` | 10 to 30 | Channel before the blades fire, in steps. `16` is about 1.6 s. This is the player's warning. |
| `bladeSpeed` | `1.5` | 1 to 2.5 | Blocks each blade flies per step (about 15 blocks a second). Faster blades leave less time to jump. At least `0.1`, lower values are raised to `0.1`. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "lightning_radial", "cooldownTicks": 220 }
```

**Sparse ring** for an early phase: few blades, long channel, short reach.

```json
{
  "type": "lightning_radial",
  "cooldownTicks": 260,
  "params": { "bladeCount": 12, "bladeRange": 9, "damage": 9, "channelTime": 24 }
}
```

**Storm ring** for the last phase: dense, long and quick.

```json
{
  "type": "lightning_radial",
  "cooldownTicks": 160,
  "params": {
    "bladeCount": 30, "bladeRange": 16, "damage": 18,
    "channelTime": 12, "bladeSpeed": 2.0
  }
}
```

## Timeline

<!-- timeline: Hop 0.8 | Channel 1.6 | Blades 0.8 | cooldown=22 -->
![Timeline](images/lightning_radial-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 220`. It counts every 2nd tick, so `220` is about 22 s, and it starts after the last blade ends. The hop is up to 0.8 s and the blade flight is the time to cover `bladeRange` at the default speed.

## Details

- Hits players only (creative players take no damage anyway). A blade hits a player at most once.
- Starts when the boss has a living target (no distance limit). The boss stands still (no walking) and jumps once at the start.
- The jump is a small hop of about 2 blocks. The channel starts at the top of the hop, after 8 steps at most, and the boss drops during it.
- The boss is immune to all damage only while it rises. Once the channel starts it can be hurt again.
- Blades start at the boss's position when the channel ends and travel at one fixed height: 0.3 blocks above where the boss was standing before the jump. Each blade hits a box 1.4 blocks wide, from half a block below that height to 2.5 blocks above it.
- At the defaults a blade needs about 8 steps (0.8 s) to fly its whole range.
- Hit players are pushed along the blade's direction (1.2) and up (0.3).
- Close to the boss several blades overlap, so a player standing there can be touched by more than one. The normal hit cooldown of the player usually lets only the first one through.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the last blade ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [shockwave](shockwave) · [slash_wave](slash_wave)
