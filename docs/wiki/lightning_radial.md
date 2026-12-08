<!-- role: Area | summary: The boss leaps, then fires a full circle of lightning blades along the ground. -->
The boss jumps straight up, is immune on the way up, and channels crackling energy for a second or two. Then it fires a ring of blades along the ground in every direction. Each blade flies out a fixed distance and hurts players it touches.

**How players beat it:** Jump over the blades or stand in the gap between two of them, farther from the boss where the gaps are wider. Distance also works: blades stop at `bladeRange`.

| | |
|---|---|
| Hits | Players only (creative players take no damage anyway). A blade hits a player at most once. |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still (no walking), jumps once at the start |
| Starts when | The boss has a living target (no distance limit) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `bladeCount` | `20` | Number of blades, spread evenly in a circle. No clamp. `0` fires nothing and the ability ends right after the channel. |
| `bladeRange` | `12.0` | How far each blade flies, in blocks. |
| `damage` | `16.0` | Damage per blade hit. Multiplied by the boss's ability damage scale. |
| `channelTime` | `16` | Channel before the blades fire, in steps. `16` is about 1.6 s. |
| `bladeSpeed` | `1.5` | Blocks each blade flies per step (about 15 blocks a second). A value of `0` or less never reaches the range, so blades never end. Keep it above `0`. |

## Example

```json
{ "type": "lightning_radial", "cooldownTicks": 220, "params": { "bladeCount": 20, "bladeRange": 12, "damage": 16, "channelTime": 16 } }
```

## Details

- The jump is a small hop of about 2 blocks. The channel starts at the top of the hop, after 8 steps at most, and the boss drops during it.
- The boss is immune to all damage only while it rises. Once the channel starts it can be hurt again.
- Blades start at the boss's position when the channel ends and travel at one fixed height: 0.3 blocks above where the boss was standing before the jump. Each blade hits a box 1.4 blocks wide, from half a block below that height to 2.5 blocks above it.
- At the defaults a blade needs about 8 steps (0.8 s) to fly its whole range.
- Hit players are pushed along the blade's direction (1.2) and up (0.3).
- Close to the boss several blades overlap, so a player standing there can be touched by more than one. The normal hit cooldown of the player usually lets only the first one through.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the last blade ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [shockwave](shockwave), [slash_wave](slash_wave)
