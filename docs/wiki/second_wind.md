<!-- role: Defense | summary: One-shot auto-revive: the next killing blow is cancelled and the boss comes back at part health. -->
While armed, the boss survives the next hit that would have left it at 1 health or less. The hit is cancelled, the boss jumps back to a fraction of its max health, and it gets a short burst of Regeneration and Resistance with a totem effect. After that it needs a while to arm again.

**How players beat it:** Expect the boss to come back once. Save damage cooldowns and keep pressure on after the revive, while Resistance lasts only about 3 s.

| | |
|---|---|
| Hits | Only the boss itself. |
| Damage | None |
| Boss while casting | Not a cast. It only arms the revive and locks nothing. |
| Starts when | The boss is not already armed and the re-arm delay is over. At the start of the fight the delay is already over, so it arms at once. No target needed. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `revivePercent` | `0.5` | Health fraction the boss comes back at. Limited to `0.05` to `1.0`. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the boss arms the revive (not when it is used). `&` colour codes work. |

## Example

```json
{ "type": "second_wind", "cooldownTicks": 6000, "params": { "revivePercent": 0.4, "taunt": "&c...not yet." } }
```

## Details

- **The trigger:** a hit that would take the boss to 1 health or less, after shields, damage protection, adaptation and damage reduction have been applied. The hit does no damage at all.
- **After the revive:** Regeneration II for 5 s and Resistance II for 3 s, both in real ticks.
- **Re-arm delay:** `cooldownTicks` is the wait after the revive is spent. It counts about 2 game ticks per unit, so `6000` is about 10 minutes. Short values make the boss nearly unkillable. If you leave it out, the default is `60`, about 6 s, which is almost never what you want.
- **Armed state:** it stays armed until used, even across phase changes.
- **Admin kills:** `/kill` and `/boss kill` ignore it.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases), [Damage Protection](Damage-Protection)
