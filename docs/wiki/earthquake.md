<!-- role: Area | summary: Stomps, then a crack runs along the ground toward the target and launches players. -->
![role: Area](https://img.shields.io/badge/role-Area-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: real ticks](https://img.shields.io/badge/timing-real%20ticks-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **stomps the ground**, then a crack races toward its target and **launches every player it passes under**. The aim locks when the stomp ends, so a player who reads the stomp can sidestep it. It is a good "move or get punished" attack for bosses that otherwise chase in melee.

<!-- diagram: line length=16 width=3 label="crack" -->
![Hit area](images/earthquake-area.svg)

> [!TIP]
> **How players beat it:** watch for the stomp, then step sideways out of the line. The crack never turns once it starts.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `range` | `20` | 12 to 30 | How close the target must be before the boss starts the stomp. |
| `length` | `16` | 10 to 30 | How far the crack travels, in blocks. It also stops early at walls taller than 1 block. |
| `width` | `3` | 2 to 5 | Width of the danger strip. Players within half of it are hit. `2` needs good aim from the boss, `5` is hard to dodge. |
| `speed` | `0.4` | 0.25 to 0.8 | Blocks the crack moves per tick. `0.4` crosses 16 blocks in 2 s; `0.8` is hard to outrun. At least `0.05`. |
| `windupTicks` | `40` | 20 to 60 | The stomp before the crack moves: the player's warning. `40` is 2 s, `20` is 1 s (hard). At least 1. |
| `damage` | `8` | 4 to 16 | Damage to each player hit, reduced by armor like a normal attack. Phase and variant multipliers apply. `0` makes it a pure knock-up. |
| `launchPower` | `0.9` | 0.5 to 1.4 | How hard players are thrown up. They keep their sideways speed. Big values can cause fall damage. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the stomp starts. `&` colour codes work. |

## Examples

**Default, with a taunt.** A good first version to test in your arena.

```json
{ "type": "earthquake", "cooldownTicks": 160, "params": { "taunt": "&6The ground splits!" } }
```

**Warning shot** for an early phase: slow, easy to read, low damage.

```json
{
  "type": "earthquake",
  "cooldownTicks": 200,
  "params": { "windupTicks": 60, "speed": 0.3, "damage": 4 }
}
```

**Enraged** for the last phase: short warning, fast, long and wide.

```json
{
  "type": "earthquake",
  "cooldownTicks": 100,
  "params": {
    "windupTicks": 20, "speed": 0.8, "length": 28, "width": 4,
    "damage": 12, "launchPower": 1.2
  }
}
```

## Timeline

<!-- timeline: Stomp 2 | Crack 2 | cooldown=16 -->
![Timeline](images/earthquake-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 160`. This ability counts real ticks (`20` = 1 s), but `cooldownTicks` counts every 2nd tick like every ability, so `160` is about 16 s.

## Details

- Hits survival and adventure players, each at most once per cast. Creative and spectator players, and anyone the boss's friendly-fire settings protect, are ignored.
- The crack climbs 1-block steps and follows drops of up to 4 blocks. It stops at taller walls, deeper drops or unloaded chunks. No blocks are changed.
- The boss stands still and does not attack until the crack ends.

> [!WARNING]
> The cast fails if the boss is not standing on the ground, for example while it swims or falls.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [bone_cage](bone_cage)
