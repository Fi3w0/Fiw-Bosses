<!-- role: Defense | summary: Turns invisible and jumps between fake image spots, then reappears with an optional blast. -->
![role: Defense](https://img.shields.io/badge/role-Defense-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **turns invisible** and a ring of decoy spots, shown only as particles, appears around it. At regular intervals it teleports to one of those spots and a new ring forms. When the ability ends it reappears with a flash and can hurt players standing next to it.

<!-- diagram: circle radius=5 label="decoy ring" -->
![Hit area](images/mirror_image-area.svg)

> [!TIP]
> **How players beat it:** watch for the particle ring and the boss's teleport sound, and stay out of `reappearRadius` when the time runs out. The decoys are only particles, so hitting them does nothing.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `cloneCount` | `4` | 3 to 8 | Number of decoy spots in the ring. More spots make the next teleport harder to guess. At least 1. |
| `radius` | `5.0` | 3 to 9 | Ring size in blocks. Each spot is placed at 0.75 to 1.1 times this distance from the boss. |
| `duration` | `100` | 60 to 160 | How long the ability lasts, about 10 s. Longer means a longer stretch where players cannot see the boss. `0` or less ends it after one step. |
| `swapInterval` | `25` | 15 to 40 | Time between teleports, about 2.5 s. Lower means more frequent jumps. `0` or less means the boss never teleports. |
| `invisibility` | `true` | | Make the boss invisible for the whole ability. `false` keeps it visible. |
| `reappearDamage` | `0.0` | 0 to 14 | Magic damage dealt when the boss reappears. `0` or less means no damage. Ability multipliers apply. |
| `reappearRadius` | `3.0` | 2 to 6 | Blast radius around the boss when it reappears, in blocks. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** Pure confusion, no damage.

```json
{ "type": "mirror_image", "cooldownTicks": 300, "params": { "taunt": "&dWhich one is me?" } }
```

**Short trick** for an early phase: few decoys, short.

```json
{
  "type": "mirror_image",
  "cooldownTicks": 360,
  "params": { "cloneCount": 3, "duration": 70, "swapInterval": 35 }
}
```

**Deadly reappearance** for the last phase: fast jumps, then a blast.

```json
{
  "type": "mirror_image",
  "cooldownTicks": 240,
  "params": {
    "cloneCount": 6, "radius": 7, "duration": 120, "swapInterval": 18,
    "reappearDamage": 12, "reappearRadius": 5
  }
}
```

## Timeline

<!-- timeline: Invisible 10 | cooldown=30 -->
![Timeline](images/mirror_image-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 300`. It starts when the ability ends. The boss teleports at about 2.5, 5, 7.5 and 10 s.

## Details

- **Who is hit:** only the reappear blast, which hits survival and adventure players (no creative or spectator). Friendly-fire settings do not apply.
- **Starts when:** the target is within 24 blocks (fixed). The boss keeps moving and fighting while it casts.
- **Invisibility:** it lasts for the whole ability and is removed when it ends, even if the ability is cut short.
- **Decoy spots:** they are fixed points around where the boss stood at the start and after each teleport, at the boss's own height. There is no floor check, so the boss can land in mid-air and fall. After each teleport, or a skipped one, a new ring is made around the boss.
- **Skipped teleports:** if the boss would not fit at the chosen spot (a wall is in the way), it stays where it is.
- **Reappear:** the blast hits players within `reappearRadius` of the boss in a sphere.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [shadow_clone](shadow_clone)
