<!-- role: Area | summary: Warden-style charge, then a sound blast in a cone that ignores armor. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players and mobs](https://img.shields.io/badge/hits-players%20and%20mobs-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss stops and charges for about 4 s with rising sculk particles and a growing hum, then **releases a sound blast in a wedge** in front of it. Everyone in the blast takes heavy damage that ignores armor, is knocked back, and can be blinded by Darkness.

<!-- diagram: cone radius=15 angle=120 label="sonic boom" -->
![Hit area](images/sonic_boom-area.svg)

> [!TIP]
> **How players beat it:** get out of the wedge or behind the boss during the charge, or put distance between you and the boss. The direction is locked at the last moment, so keep out of the cone when it fires.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `damage` | `30.0` | 15 to 40 | Damage to each entity hit. Ignores armor, so it hurts everyone equally. Scaled by the phase and variant ability multipliers. |
| `radius` | `15.0` | 10 to 24 | How far the blast reaches, measured in 3D. It also covers from 2 blocks below to 4 above the boss. The target must be within this plus 4 blocks to start. |
| `coneAngle` | `60.0` | 30 to 90 | Half the width of the blast, in degrees around the boss's facing: `60` makes a 120 degree wedge. `180` or more hits all around with no safe direction. Measured flat, ignoring height. |
| `chargeTime` | `40` | 25 to 60 | Charge before the blast: `40`, about 4 s. Shorter is harder to react to. At least `1` (lower values are raised to 1). |
| `knockback` | `2.0` | 1 to 3 | Push strength away from the boss. It falls to 50% at the edge of the radius. There is also a fixed upward pop. |
| `darkness` | `true` |  | Gives hit entities Darkness for 80 ticks (4 s, real time). `false` turns it off. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks when the charge starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test.

```json
{"type": "sonic_boom", "cooldownTicks": 220, "params": {"taunt": "&8&lBrace yourself."}}
```

**Early phase:** narrow, weak and slow, with no Darkness.

```json
{
  "type": "sonic_boom",
  "cooldownTicks": 300,
  "params": {
    "damage": 18.0,
    "coneAngle": 40.0,
    "chargeTime": 55,
    "darkness": false
  }
}
```

**Last phase:** wide, heavy and quicker to charge.

```json
{
  "type": "sonic_boom",
  "cooldownTicks": 180,
  "params": {
    "damage": 34.0,
    "radius": 18.0,
    "coneAngle": 80.0,
    "chargeTime": 30,
    "knockback": 2.5
  }
}
```

## Timeline

<!-- timeline: Charge 4 | Pulse 0.5 | cooldown=22 -->
![Timeline](images/sonic_boom-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 220`, counted when the move ends.

## Details

- Hits any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). Damage is magic and ignores armor. Starts when the target is within `radius` + 4 blocks. The boss stands still and turns to face the target.
- The boss keeps turning toward the target during the charge. The blast direction is the boss's facing at the end of it. After the blast, 5 more steps (about 0.5 s) show the travelling pulse, then the move ends. With the defaults the move lasts about 4.5 s.
- Damage does not fall off with distance, only the knockback does.
- Standing at the boss's sides or back, outside `coneAngle`, is safe.
- `cooldownTicks` (default `60` when left out) starts when the move ends. `220` is about 22 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [beam](beam) · [slash_wave](slash_wave) · [fear_burst](fear_burst)
