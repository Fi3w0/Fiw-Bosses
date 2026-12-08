<!-- role: Ranged | summary: Charges a spinning ring, then fires a fast beam that hurts and drags players. -->
The boss turns to face its target and charges a growing, spinning ring of light in front of itself. When the charge ends it fires a fast particle beam in a straight line. Every player the beam touches takes magic damage and is thrown along the beam. Players near the boss are slowed during the charge.

**How players beat it:** The beam aims at where you stand the moment the charge ends and then flies straight. Step sideways during the last second of the charge, and get out of the 20 block slow zone if you can.

| | |
|---|---|
| Hits | Players only, including creative players (they take no damage but are still pushed). Friendly-fire settings do not apply. |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving and fighting, but turns to face the target during the charge |
| Starts when | The boss has a living target, at any distance. `range` is only the beam length. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `chargeTime` | `30` | Charge before the beam, about 3 s. Use 1 or higher: `0` makes the charge animation divide by zero and stalls the server. |
| `damage` | `25.0` | Magic damage to each player the beam touches, once per cast. Ability multipliers apply. `0` = push only. |
| `range` | `20.0` | How far the beam travels before it ends in an explosion effect. `0` or less ends it after its first step. |
| `beamWidth` | `1.2` | Half-size of the beam's hit box in blocks (a cube of this radius around the beam point). |
| `beamSpeed` | `3.0` | Blocks the beam moves per step, so about 1.5 blocks per game tick (30 blocks per second). Must be above `0`: `0` or a negative value makes the beam never end and the ability never finishes. |

This ability has no `taunt` setting.

## Example

```json
{ "type": "singularity_cannon", "cooldownTicks": 180, "params": { "chargeTime": 30, "damage": 25, "range": 20, "beamWidth": 1.2 } }
```

## Details

- **Charge:** `30` is about 3 s. The boss turns to its target the whole time (full speed turning).
- **Slow zone:** every 10 steps (about 1 s) the boss gives Slowness II for about 0.75 s to every survival or adventure player within a fixed 20 blocks of it. This radius does not depend on `range`. Creative and spectator players are not slowed.
- **Aim:** the direction is locked at the end of the charge, at the target's body height. If the target is gone, it fires along the boss's look direction.
- **Beam:** it starts at the boss's chest, moves `beamSpeed` blocks per step and passes through blocks. At the defaults it covers 20 blocks in about 0.7 s.
- **Hits:** each player is hit once per cast. A hit pushes the player forward along the beam at speed 2 with a small upward push (30% of the beam's vertical part).
- **Cooldown:** starts when the beam ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases), [Factions](Factions)
