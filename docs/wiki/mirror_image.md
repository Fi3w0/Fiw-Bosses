<!-- role: Defense | summary: Turns invisible and jumps between fake image spots, then reappears with an optional blast. -->
The boss turns invisible and a ring of decoy spots, shown only as particles, appears around it. At regular intervals it teleports to one of those spots and a new ring forms. When the ability ends it reappears with a flash and can hurt players standing next to it.

**How players beat it:** Watch for the particle ring and the boss's teleport sound, and stay out of `reappearRadius` when the time runs out. The decoys are only particles, so hitting them does nothing.

| | |
|---|---|
| Hits | Only the reappear blast: survival and adventure players, no creative or spectator. Friendly-fire settings do not apply. |
| Damage | Magic, ignores armor (only if `reappearDamage` is above 0) |
| Boss while casting | Keeps moving and fighting |
| Starts when | Target within 24 blocks (fixed) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `cloneCount` | `4` | Number of decoy spots in the ring. Minimum 1. |
| `radius` | `5.0` | Ring size in blocks. Each spot is placed at 0.75 to 1.1 times this distance from the boss. |
| `duration` | `100` | How long the ability lasts, about 10 s. `0` or less ends it after one step. |
| `swapInterval` | `25` | Time between teleports, about 2.5 s. `0` or less means the boss never teleports. |
| `invisibility` | `true` | Make the boss invisible for the whole ability. |
| `reappearDamage` | `0.0` | Magic damage dealt when the boss reappears. `0` or less = no damage. Ability multipliers apply. |
| `reappearRadius` | `3.0` | Blast radius around the boss when it reappears, in blocks. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "mirror_image", "cooldownTicks": 300, "params": { "cloneCount": 5, "radius": 6, "duration": 120, "swapInterval": 30, "reappearDamage": 8, "reappearRadius": 4 } }
```

## Details

- **Timing at the defaults:** the ability lasts about 10 s and the boss teleports at about 2.5, 5, 7.5 and 10 s. The cooldown starts when it ends.
- **Invisibility:** it lasts for the whole ability and is removed when it ends, even if the ability is cut short.
- **Decoy spots:** they are fixed points around where the boss stood at the start and after each teleport, at the boss's own height. There is no floor check, so the boss can land in mid-air and fall. After each teleport, or a skipped one, a new ring is made around the boss.
- **Skipped teleports:** if the boss would not fit at the chosen spot (a wall is in the way), it stays where it is.
- **Reappear:** the blast hits players within `reappearRadius` of the boss in a sphere.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases)
