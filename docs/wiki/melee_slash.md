<!-- role: Melee | summary: A quick sweeping slash in front of the boss that damages and shoves everything in the arc. -->
The boss stops, sparkles gather for a moment, then it swings a cone-shaped slash in front of it. Everything inside the cone takes damage and is pushed back. Use it as the boss's close-range bread and butter, with a short cooldown.

**How players beat it:** Stay out of the cone (behind or to the side of the boss) or step out of range during the half-second windup.

| | |
|---|---|
| Hits | Any living entity the boss may hit (players and other mobs). Friendly-fire settings apply, see [Factions](Factions). |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still and keeps facing the target |
| Starts when | Target within `range` blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `range` | `4.0` | Reach in blocks. The target must be this close to start, and only entities this close can be hit. No clamp. |
| `arc` | `90.0` | Full width of the cone in degrees (half to each side of where the boss looks). `360` hits all around, `0` only hits things exactly in line. The cone is 3D, so it also limits how far above or below the boss you can be hit. |
| `damage` | `10.0` | Damage per hit. Scaled by the phase and variant ability multipliers. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks. Only sent after the slash hit something, and then only 30% of the time. `&` colour codes work. |

## Example

```json
{ "type": "melee_slash", "cooldownTicks": 40, "params": { "range": 4.5, "arc": 120.0, "damage": 12.0, "taunt": "&7Feel my blade." } }
```

## Details

- The whole move lasts 12 steps, about 1.2 s. Enchant sparks show for the first 4 steps, and the slash lands at step 5, about 0.5 s after it starts.
- Knockback is fixed: a push of 0.7 away from the boss plus a small hop. There is no knockback setting.
- The check uses where the boss is looking at the moment of the swing, not where it was looking when it started.
- `cooldownTicks` (default `60` when left out) starts counting when the move ends. `40` is about 4 s.
- Because it only locks movement and looking, a boss with this and a higher priority ability will let the other one interrupt it. See [Abilities](Abilities).

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [aoe_smash](aoe_smash), [slam](slam), [Phases](Phases)
