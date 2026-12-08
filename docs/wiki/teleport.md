<!-- role: Mobility | summary: Blinks right behind a distant target. -->
![role: Mobility](https://img.shields.io/badge/role-Mobility-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

When the target is far away, the boss vanishes in a purple burst and **reappears right behind it**, facing it. Use it to stop players from kiting a boss with a bow or from standing off at range.

<!-- diagram: dash count=1 label="blink" -->
![Hit area](images/teleport-area.svg)

> [!TIP]
> **How players beat it:** expect it when you keep your distance, and be ready to turn around. It does no damage by itself, so pair it with an attack ability and watch for that follow-up.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `minDistance` | `8.0` | 6 to 16 | The boss only teleports when the target is at least this far away (measured in 3D). Lower makes it jump more often. `0` or less means it can teleport at any range. |
| `maxDistance` | `20.0` |  | Read from the config but not used. It changes nothing, the boss teleports from any distance above `minDistance`. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks. Only after a successful teleport, and then 40% of the time. `&` colour codes work. |

## Examples

**Default, with a taunt.** Blinks to far targets.

```json
{"type": "teleport", "cooldownTicks": 120, "params": {"taunt": "&5Behind you."}}
```

**Early phase:** only for very distant targets, rarely.

```json
{"type": "teleport", "cooldownTicks": 200, "params": {"minDistance": 14.0}}
```

**Last phase:** jumps often, even at medium range.

```json
{
  "type": "teleport",
  "cooldownTicks": 60,
  "params": {
    "minDistance": 6.0,
    "taunt": "&5&lNo distance is safe."
  }
}
```

## Details

- Hits nothing and does no damage. It is instant with no windup. Starts when the target is at least `minDistance` blocks away (no upper limit).
- The boss first tries a spot 2.5 blocks behind the target (the opposite way from where the target looks). If that spot is blocked it tries up to 10 random spots 2 to 5 blocks from the target.
- A spot is valid when it has two free blocks of air, solid ground below, room for the boss's size, and is within 2 blocks below to 3 blocks above the target's feet.
- After a successful jump the boss looks at the target.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `120` is about 12 s.

> [!WARNING]
> If no spot works, the boss stays where it is. The cooldown still starts, so a failed try costs the full cooldown.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [swap](swap) · [charge](charge) · [dodge](dodge)
