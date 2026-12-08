<!-- role: Marks | summary: Picks the healthiest player, makes them glow and adds bonus damage to the boss's melee hits on them. -->
![role: Marks](https://img.shields.io/badge/role-Marks-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss looks for the player with the most health nearby and casts for a moment. That player **starts glowing for everyone to see**, and every melee hit the boss lands on them deals extra damage until the mark runs out. It turns the sturdiest player into the boss's favourite target.

<!-- diagram: marks radius=24 count=1 label="one mark" -->
![Hit area](images/detect_mark-area.svg)

> [!TIP]
> **How players beat it:** stay out of melee range of the marked player, or have someone else take the boss's attention. The mark only adds damage to melee hits, so it is harmless at range. It ends early if the marked player dies or logs off.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `markRadius` | `24.0` | 16 to 40 | Search distance, in blocks, around the boss. Vertical reach is always 4 blocks up and down. |
| `markDuration` | `200` | 100 to 300 | How long the mark lasts, in steps. `200` is about 20 s. |
| `markDamageBonus` | `8.0` | 3 to 12 | Extra magic damage added to each melee hit on the marked player. It ignores armor. `0` or less gives only the glow. Not scaled by the boss's ability damage scale. |
| `castTime` | `20` | 10 to 40 | Cast before the mark lands, in steps. `20` is about 2 s. Shorter gives less warning. |

## Examples

**Default.** A good first version to test in your arena. This ability has no `taunt` setting.

```json
{ "type": "detect_mark", "cooldownTicks": 300 }
```

**Short tag** for an early phase: brief and mild.

```json
{
  "type": "detect_mark",
  "cooldownTicks": 400,
  "params": { "markDuration": 120, "markDamageBonus": 4, "castTime": 30 }
}
```

**Death sentence** for the last phase: long mark with a heavy bonus.

```json
{
  "type": "detect_mark",
  "cooldownTicks": 240,
  "params": { "markDuration": 280, "markDamageBonus": 11, "castTime": 12, "markRadius": 32 }
}
```

## Timeline

<!-- timeline: Cast 2 | Mark 20 | cooldown=30 -->
![Timeline](images/detect_mark-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 300`. It counts every 2nd tick, so `300` is about 30 s, and it starts after the mark ends.

## Details

- Hits one player, not creative or spectator: the one with the most current health. The extra damage is magic, so it ignores armor.
- Starts when at least one non-creative, non-spectator player is within `markRadius` blocks (horizontal) and 4 blocks up or down. No target needed. The boss keeps moving and fighting, and looks at the marked player during the cast.
- The player is chosen when the cast starts, by highest current health (not max health). Ties go to whoever comes first.
- The glow is kept up for the whole mark and removed when it ends, even if the player had Glowing from another source.
- Only the boss's basic melee swing (the one it makes when it walks up to a target) gets the bonus. Ability hits do not, including `melee_slash`.
- If the marked player dies, leaves, or the duration runs out, the mark is cleared. If the player is dead when the cast ends, nothing is marked and the ability ends.
- Only one mark exists per boss. Two `detect_mark` entries on one boss would overwrite each other.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the mark ends.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [judgment_mark](judgment_mark) · [doom_mark](doom_mark)
