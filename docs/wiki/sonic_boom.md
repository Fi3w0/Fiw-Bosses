<!-- role: Area | summary: Warden-style charge, then a sound blast in a cone that ignores armor. -->
The boss stops and charges for about 4 s with rising sculk particles and a growing hum, then releases a sound blast in a wedge in front of it. Everyone in the blast takes heavy damage that ignores armor, is knocked back, and can be blinded by Darkness.

**How players beat it:** Get out of the wedge or behind the boss during the charge, or put distance between you and the boss. The direction is locked at the last moment, so keep out of the cone when it fires.

| | |
|---|---|
| Hits | Any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). |
| Damage | Magic, ignores armor |
| Boss while casting | Stands still and turns to face the target |
| Starts when | Target within `radius` + 4 blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `damage` | `30.0` | Damage to each entity hit. Scaled by the phase and variant ability multipliers. |
| `radius` | `15.0` | How far the blast reaches, measured in 3D. It also covers from 2 blocks below to 4 above the boss. |
| `coneAngle` | `60.0` | Half the width of the blast, in degrees around the boss's facing: `60` makes a 120 degree wedge. `180` or more hits all around with no safe direction. Measured flat, ignoring height. |
| `chargeTime` | `40` | Charge before the blast: `40`, about 4 s. At least `1`. |
| `knockback` | `2.0` | Push strength away from the boss. It falls to 50% at the edge of the radius. There is also a fixed upward pop. |
| `darkness` | `true` | Gives hit entities Darkness for 80 ticks (4 s, real time). `false` turns it off. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the charge starts. `&` colour codes work. |

## Example

```json
{ "type": "sonic_boom", "cooldownTicks": 220, "params": { "damage": 28.0, "radius": 16.0, "coneAngle": 65.0, "chargeTime": 45, "knockback": 2.5, "darkness": true, "taunt": "&8&lBrace yourself." } }
```

## Details

- The boss keeps turning toward the target during the charge. The blast direction is the boss's facing at the end of it. After the blast, 5 more steps (about 0.5 s) show the travelling pulse, then the move ends. With the defaults the move lasts about 4.5 s.
- Damage does not fall off with distance, only the knockback does.
- Standing at the boss's sides or back, outside `coneAngle`, is safe.
- `cooldownTicks` (default `60` when left out) starts when the move ends. `220` is about 22 s.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [beam](beam), [slash_wave](slash_wave), [fear_burst](fear_burst)
