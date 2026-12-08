<!-- role: Marks | summary: Picks the healthiest player, makes them glow and adds bonus damage to the boss's melee hits on them. -->
The boss looks for the player with the most health nearby and casts for a moment. That player starts glowing for everyone to see, and every melee hit the boss lands on them deals extra damage until the mark runs out.

**How players beat it:** Stay out of melee range of the marked player, or have someone else take the boss's attention. The mark only adds damage to melee hits, so it is harmless at range. It ends early if the marked player dies or logs off.

| | |
|---|---|
| Hits | One player, not creative or spectator: the one with the most current health |
| Damage | Extra magic damage added to the boss's normal melee hits on the marked player, ignores armor |
| Boss while casting | Keeps moving and fighting, and looks at the marked player during the cast |
| Starts when | At least one non-creative, non-spectator player within `markRadius` blocks (horizontal) and 4 blocks up or down. No target needed. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `markRadius` | `24.0` | Search distance, in blocks, around the boss. Vertical reach is always 4 blocks up and down. |
| `markDuration` | `200` | How long the mark lasts, in steps. `200` is about 20 s. |
| `markDamageBonus` | `8.0` | Extra magic damage added to each melee hit on the marked player. `0` or less gives only the glow. Not scaled by the boss's ability damage scale. |
| `castTime` | `20` | Cast before the mark lands, in steps. `20` is about 2 s. |

## Example

```json
{ "type": "detect_mark", "cooldownTicks": 300, "params": { "markRadius": 24, "markDuration": 200, "markDamageBonus": 8, "castTime": 20 } }
```

## Details

- The player is chosen when the cast starts, by highest current health (not max health). Ties go to whoever comes first.
- The glow is kept up for the whole mark and removed when it ends, even if the player had Glowing from another source.
- Only the boss's basic melee swing (the one it makes when it walks up to a target) gets the bonus. Ability hits do not, including `melee_slash`.
- If the marked player dies, leaves, or the duration runs out, the mark is cleared. If the player is dead when the cast ends, nothing is marked and the ability ends.
- Only one mark exists per boss. Two `detect_mark` entries on one boss would overwrite each other.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the mark ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [judgment_mark](judgment_mark), [doom_mark](doom_mark)
