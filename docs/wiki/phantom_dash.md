<!-- role: Mobility | summary: The boss blinks in a zigzag toward the target, hurting players where it lands. -->
![role: Mobility](https://img.shields.io/badge/role-Mobility-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

After a short windup the boss **vanishes and reappears a few blocks away**, three times in a row. Each jump zigs to the opposite side of the last one. Players standing where the boss lands take a hit. The dash is a teleport, so nothing along the path is damaged.

<!-- diagram: dash count=3 label="zigzag" -->
![Hit area](images/phantom_dash-area.svg)

> [!TIP]
> **How players beat it:** do not stand where the boss will land. Each landing is a few blocks from the last one, in the general direction of the target. Players who are hit once are not hit again by the same cast.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `dashCount` | `3` | 2 to 5 | Number of dashes. More dashes cover more ground. `0` or less still does one dash. |
| `dashDistance` | `4.0` | 3 to 7 | Distance of each dash, in blocks. A dash stops about a block short of a wall. |
| `damage` | `8.0` | 4 to 14 | Damage to each player hit. It ignores armor. Multiplied by the boss's ability damage scale. |
| `delayBetweenDashes` | `8` | 4 to 14 | Pause between dashes, in steps. `8` is about 0.8 s. Short pauses are hard to read. `0` or less dashes on consecutive steps. |
| `dashHitRadius` | `1.5` | 1 to 2.5 | Half-width of the hit box at each landing, in blocks (the box reaches from half a block below the boss's feet to 2.5 blocks above). |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "phantom_dash", "cooldownTicks": 120 }
```

**Short blink** for an early phase: two slow, weak dashes.

```json
{
  "type": "phantom_dash",
  "cooldownTicks": 180,
  "params": { "dashCount": 2, "damage": 5, "delayBetweenDashes": 12 }
}
```

**Shadow storm** for the last phase: many quick, long dashes.

```json
{
  "type": "phantom_dash",
  "cooldownTicks": 90,
  "params": {
    "dashCount": 5, "dashDistance": 5.5, "damage": 11,
    "delayBetweenDashes": 5, "dashHitRadius": 2.0
  }
}
```

## Timeline

<!-- timeline: Windup 1 | Dashes 2 | cooldown=12 -->
![Timeline](images/phantom_dash-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 120`. It counts every 2nd tick, so `120` is about 12 s, and it starts after the last dash. At the defaults the whole cast is about 3 s.

## Details

- Hits players only, not creative or spectator, standing near each landing spot. A player is hit at most once per cast.
- Starts when the target is within 20 blocks. The boss stands still between dashes (it only moves by the dashes).
- The windup is a fixed 10 steps (about 1 s), with a swirl of particles around the boss.
- The first dash goes right after the windup. At the defaults the whole cast lasts about 3 s.
- The direction of each dash is the line to the target, rotated randomly by up to 20 degrees, then pushed sideways. The side flips every dash, so the path zigzags. Each direction is chosen right after the previous dash lands, so the boss follows a moving target.
- A dash is cut short about a block before a wall and then moved onto the nearest standable ground within 4 blocks up or down. If there is no safe spot the boss stays where it is for that dash. It does not teleport into blocks.
- Damage is checked only at the landing. A trail of particles shows the path but does not hurt.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the last dash.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [teleport](teleport) · [blink_strike](blink_strike) · [charge](charge)
