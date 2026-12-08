<!-- role: Mobility | summary: Marks the target's spot, then teleports behind them and slashes. -->
The boss stops and a warning ring closes in on its target. After the windup it teleports just behind the target and slashes the spot where they stand.

**How players beat it:** The ring follows the target until the strike, so you cannot walk out of it. Armor reduces the hit, so plan to absorb it. Other players can avoid it by staying out of the ring.

| | |
|---|---|
| Hits | Survival and adventure players near the target's position. Friendly-fire settings do not apply. |
| Damage | Normal mob attack, armor applies |
| Boss while casting | Stands still until it teleports |
| Starts when | Target within `maxRange` blocks |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `maxRange` | `18.0` | The target must be within this many blocks for the ability to start. |
| `backstepDistance` | `2.2` | How far behind the target (the opposite way they are facing) the boss lands. |
| `strikeRadius` | `2.8` | Radius of the strike around the target's position, in blocks. |
| `damage` | `10.0` | Damage to each player hit. Ability multipliers apply. |
| `knockback` | `0.9` | Horizontal push away from where the boss lands. A 0.35 upward push is always added. |
| `windupTicks` | `16` | Warning time before the strike, about 1.6 s. `0` strikes on the first step. |

This ability has no `taunt` setting.

## Example

```json
{ "type": "blink_strike", "cooldownTicks": 160, "params": { "maxRange": 18, "strikeRadius": 2.8, "damage": 10, "windupTicks": 16 } }
```

## Details

- **Timing at the defaults:** the ring tightens for about 1.6 s, the strike comes right after it, and the cast ends about 0.8 s later (about 2.4 s in total). The cooldown starts then.
- **Aim follows the target:** during the whole windup the strike centre is the target's current position, and the boss lands behind them at the end. The strike hits the target (and anyone within `strikeRadius`, from 0.5 blocks below to 2.5 above) wherever they stand at that moment.
- **Landing spot:** the boss looks for a safe, standable spot `backstepDistance` behind the target, up to 4 blocks up or down. If none, it tries 8 spots in a circle, and if all fail it stays where it is and the strike still happens.
- **Cooldown:** starts when the cast ends.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases)
