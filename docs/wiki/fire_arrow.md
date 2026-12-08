<!-- role: Ranged | summary: A blazing arrow that flies through walls and explodes on the first player it meets. -->
![role: Ranged](https://img.shields.io/badge/role-Ranged-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss charges a fire arrow for a couple of seconds, then **fires it in a straight line** at where the target stood. It explodes when it passes close to any player or when it reaches its range, and the blast hurts every player nearby, more at the centre.

<!-- diagram: projectile range=25 blast=4 label="fire arrow" -->
![Hit area](images/fire_arrow-area.svg)

> [!TIP]
> **How players beat it:** move sideways once the arrow is fired. Its line is locked at the end of the charge, and it explodes at the end of its range even if nobody was hit. Stay outside `explosionRadius` of the blast.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `chargeTime` | `25` | 15 to 40 | Charge before firing, in steps. `25` is about 2.5 s. This is the player's warning. `0` or less fires on the first step. |
| `damage` | `20.0` | 8 to 24 | Damage at the centre of the blast. It ignores armor. Multiplied by the boss's ability damage scale. |
| `explosionRadius` | `4.0` | 3 to 7 | Blast radius in blocks. Damage and knockback fade to 0 at this distance. A big radius is hard to dodge. |
| `speed` | `2.5` | 1.5 to 4 | Blocks the arrow flies each step (about 25 blocks a second). Faster is harder to sidestep. At least `0.1`, lower values are raised to `0.1`. |
| `range` | `25.0` | 15 to 40 | Blocks the arrow flies before it explodes on its own. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test in your arena.

```json
{ "type": "fire_arrow", "cooldownTicks": 160, "params": { "taunt": "&6Burn." } }
```

**Slow ember** for an early phase: long charge, slow arrow, small blast.

```json
{
  "type": "fire_arrow",
  "cooldownTicks": 200,
  "params": { "chargeTime": 35, "damage": 10, "explosionRadius": 3, "speed": 1.8 }
}
```

**Meteor arrow** for the last phase: fast, big and hard.

```json
{
  "type": "fire_arrow",
  "cooldownTicks": 100,
  "params": { "chargeTime": 18, "damage": 22, "explosionRadius": 6, "speed": 3.5, "range": 35 }
}
```

## Timeline

<!-- timeline: Charge 2.5 | Flight 1 | cooldown=16 -->
![Timeline](images/fire_arrow-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 160`. It counts every 2nd tick, so `160` is about 16 s, and it starts after the explosion. The flight takes about 1 s at the default speed and range (25 blocks at 25 blocks a second).

## Details

- Hits players only (creative players take no damage anyway), with magic damage that ignores armor. It falls off in a straight line from full `damage` at the centre to 0 at the edge.
- Starts when the boss has a living target (no distance limit). During the charge the boss keeps moving but cannot turn away from the target.
- During the charge the boss turns toward its target and swirling flames shrink around it. A pling sounds at the halfway point.
- When the charge ends the arrow leaves the boss at chest height, aimed at the target's body at that moment. The aim is never updated after that.
- The arrow ignores blocks and flies through walls. It checks for players in a box 2 blocks wide around its tip, so a near miss still detonates it. Any player triggers it, including creative players.
- No blocks are broken.
- The blast hits players inside the radius. Knockback is 1.5 times the damage fade factor, pointing away from the blast, including up or down.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the explosion.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [ranged_projectile](ranged_projectile) · [orb_throw](orb_throw) · [crimson_slash](crimson_slash)
