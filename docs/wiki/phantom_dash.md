<!-- role: Mobility | summary: The boss blinks in a zigzag toward the target, hurting players where it lands. -->
After a short windup the boss vanishes and reappears a few blocks away, three times in a row. Each jump zigs to the opposite side of the last one. Players standing where the boss lands take a hit. The dash is a teleport, so nothing along the path is damaged.

**How players beat it:** Do not stand where the boss will land. Each landing is a few blocks from the last one, in the general direction of the target. Players who are hit once are not hit again by the same cast.

| | |
|---|---|
| Hits | Players only, not creative or spectator, standing near each landing spot. A player is hit at most once per cast. |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still between dashes (it only moves by the dashes) |
| Starts when | Target within 20 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `dashCount` | `3` | Number of dashes. `0` or less still does one dash. |
| `dashDistance` | `4.0` | Distance of each dash, in blocks. A dash stops about a block short of a wall. |
| `damage` | `8.0` | Damage to each player hit. Multiplied by the boss's ability damage scale. |
| `delayBetweenDashes` | `8` | Pause between dashes, in steps. `8` is about 0.8 s. `0` or less dashes on consecutive steps. |
| `dashHitRadius` | `1.5` | Half-width of the hit box at each landing, in blocks (the box reaches from half a block below the boss's feet to 2.5 blocks above). |

## Example

```json
{ "type": "phantom_dash", "cooldownTicks": 120, "params": { "dashCount": 3, "dashDistance": 4, "damage": 8, "delayBetweenDashes": 8, "dashHitRadius": 1.5 } }
```

## Details

- The windup is a fixed 10 steps (about 1 s), with a swirl of particles around the boss.
- The first dash goes right after the windup. At the defaults the whole cast lasts about 3 s.
- The direction of each dash is the line to the target, rotated randomly by up to 20 degrees, then pushed sideways. The side flips every dash, so the path zigzags. Each direction is chosen right after the previous dash lands, so the boss follows a moving target.
- A dash is cut short about a block before a wall and then moved onto the nearest standable ground within 4 blocks up or down. If there is no safe spot the boss stays where it is for that dash. It does not teleport into blocks.
- Damage is checked only at the landing. A trail of particles shows the path but does not hurt.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the last dash.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [teleport](teleport), [blink_strike](blink_strike), [charge](charge)
