<!-- role: Defense | summary: Passive. The boss grows resistant to the damage type that has hurt it most recently. -->
The boss tracks which kind of damage has hurt it most in the last few seconds and then takes less of that kind. It pushes players to mix melee, arrows, magic, fire and explosions instead of using one weapon.

**How players beat it:** Switch damage type every few seconds. The resistance follows the damage you have dealt recently, so rotating weapons keeps it off balance.

| | |
|---|---|
| Hits | Only the boss itself. |
| Damage | None |
| Boss while casting | Not a cast. It runs all the time the boss is active and locks nothing. |
| Starts when | Always on, from the moment the boss is active. `cooldownTicks` is not used. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `resistPercent` | `0.4` | Damage cut against the adapted type. `0.4` = 40% less. Limited to `0.0` to `0.9`. |
| `windowTicks` | `200` | How long each adaptation lasts before it must be set again, in game ticks. `200` is 10 s. |
| `updateInterval` | `100` | Time between re-checks, about 10 s at the default. Minimum `20`, about 2 s. |
| `announce` | `false` | `true` sends `taunt` whenever the adapted type changes. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the type changes and `announce` is on. `{type}` is replaced by the damage type. `&` colour codes work. |

## Example

```json
{ "type": "adaptation", "cooldownTicks": 0, "params": { "resistPercent": 0.5, "windowTicks": 240, "updateInterval": 100, "announce": true, "taunt": "&bI have learned your {type}." } }
```

## Details

- **Damage types:** `fire`, `explosion`, `projectile` and `magic`. Anything else counts as `melee`, including falling and void damage.
- **Memory:** the boss adds up the damage it takes per type, after damage protection. Every second the totals lose 15%, and tiny totals are dropped, so only recent damage counts.
- **The check:** every `updateInterval` it picks the type with the highest total and sets the resistance for `windowTicks`. If nothing has hurt the boss, nothing happens. The resistance applies to every hit of that type from any source.
- **Effect:** only one type at a time is resisted. A new check replaces the old choice.
- **Feedback:** a burst of particles and a sound play when the adapted type changes.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Damage Protection](Damage-Protection), [Phases](Phases)
