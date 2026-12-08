<!-- role: Defense | summary: Passive. The boss grows resistant to the damage type that has hurt it most recently. -->
![role: Defense](https://img.shields.io/badge/role-Defense-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **tracks which kind of damage has hurt it most** in the last few seconds and then takes less of that kind. It pushes players to mix melee, arrows, magic, fire and explosions instead of using one weapon.

<!-- diagram: self label="adapt" -->
![Hit area](images/adaptation-area.svg)

> [!TIP]
> **How players beat it:** switch damage type every few seconds. The resistance follows the damage you have dealt recently, so rotating weapons keeps it off balance.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `resistPercent` | `0.4` | 0.2 to 0.6 | Damage cut against the adapted type. `0.4` is 40% less. Higher punishes one-weapon play harder. Limited to `0.0` to `0.9`. |
| `windowTicks` | `200` | 100 to 400 | How long each adaptation lasts before it must be set again, in game ticks. `200` is 10 s. At least 1. |
| `updateInterval` | `100` | 40 to 200 | Time between re-checks, about 10 s at the default. Lower means the boss reacts faster to a weapon switch. At least `20`, about 2 s. |
| `announce` | `false` | | `true` sends `taunt` whenever the adapted type changes. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the type changes and `announce` is on. `{type}` is replaced by the damage type. `&` colour codes work. |

## Examples

**Default.** Quiet and always on.

```json
{ "type": "adaptation", "cooldownTicks": 0 }
```

**Mild, with a taunt** for an early phase: low resistance, slow to react.

```json
{
  "type": "adaptation",
  "cooldownTicks": 0,
  "params": { "resistPercent": 0.25, "updateInterval": 160, "announce": true, "taunt": "&bI am learning your {type}." }
}
```

**Ruthless** for the last phase: strong and quick to switch.

```json
{
  "type": "adaptation",
  "cooldownTicks": 0,
  "params": { "resistPercent": 0.6, "windowTicks": 240, "updateInterval": 40 }
}
```

## Details

- **Who it affects:** only the boss itself. It is not a cast and locks nothing.
- **Starts when:** always on, from the moment the boss is active. `cooldownTicks` is not used.
- **Damage types:** `fire`, `explosion`, `projectile` and `magic`. Anything else counts as `melee`, including falling and void damage.
- **Memory:** the boss adds up the damage it takes per type, after damage protection. Every second the totals lose 15%, and tiny totals are dropped, so only recent damage counts.
- **The check:** every `updateInterval` it picks the type with the highest total and sets the resistance for `windowTicks`. If nothing has hurt the boss, nothing happens. The resistance applies to every hit of that type from any source.
- **Effect:** only one type at a time is resisted. A new check replaces the old choice.
- **Feedback:** a burst of particles and a sound play when the adapted type changes.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Damage Protection](Damage-Protection) · [Phases](Phases)
