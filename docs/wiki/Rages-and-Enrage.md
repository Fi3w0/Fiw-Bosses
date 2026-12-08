A rage is a phase that starts because of what is happening in the fight, not because of the boss's health. Three things can start one: a stuck action `rage:<name>` ([Anti-Cheese](Anti-Cheese)), `antiCheese.vehicleRage`, or the enrage timer (`afterSeconds`), which starts a rage after a set time. Admins can also start one with a command.

While a rage is active it is laid over the current HP phase. HP phases keep advancing underneath, and when the rage ends the boss is back in the phase its health calls for.

```json
{
  "rages": {
    "trapped": {
      "durationSeconds": 30,
      "extraHealthPercent": 25,
      "bossBarColor": "RED",
      "transitionMessage": "&4You can't hide!",
      "abilities": [
        { "type": "blink_strike", "cooldownTicks": 60, "params": { "damage": 8 } }
      ]
    },
    "timer": {
      "afterSeconds": 300,
      "damageMultiplier": 1.5,
      "bossBarColor": "WHITE"
    }
  }
}
```

A full boss is in [`examples/anticheese/rift_sentinel.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/anticheese/rift_sentinel.json).

## Settings

`rages` is a map from the rage name to its settings. Names are free text. Rage-only fields:

| Setting | Default | What it does |
|---------|---------|--------------|
| `durationSeconds` | `0` | How long the rage lasts, in real seconds. `0` means until the fight ends or the boss resets. |
| `afterSeconds` | `0` | Enrage timer: start this rage on its own this many seconds after the fight began. `0` turns the timer off. |
| `extraHealthPercent` | `0` | Raises max health by this percent of the boss's base health while active. Current health rises by the same amount. It is taken away again when the rage ends. |
| `healPercent` | `0` | Heals this percent of max health when the rage starts. |
| `bossBarColor` | none | Boss bar colour while active: `PINK`, `BLUE`, `RED`, `GREEN`, `YELLOW`, `PURPLE` or `WHITE`. An invalid value keeps the current colour. |

A rage can also set any phase field. Each field it sets **replaces** the same field of the current HP phase as a whole, it is not merged:

`speedMultiplier`, `damageMultiplier`, `meleeDamageMultiplier`, `abilityDamageMultiplier`, `protection`, `abilities`, `minions`, `equipment`, `shield`, `transitionMessage`, `transitionSound` and `transitionParticle`. See [Phases](Phases) for what each one does. `hpThresholdPercent` is ignored.

So a rage that lists `abilities` replaces the phase's whole ability list, and a rage with no `abilities` keeps the phase's own. Equipment from a rage is put away again when the rage ends.

## How a rage starts and ends

- When a rage starts, its own `transitionMessage` goes to players within 64 blocks, its `transitionSound` plays, and `transitionParticle` shows a burst. Only the rage's own values are used, not the HP phase's.
- A new rage replaces the active one. Starting the rage that is already active only refreshes its timer, with no new message and no second helping of extra health.
- A rage ends when `durationSeconds` runs out, with `/boss rage ... end`, or when the boss resets ([Arena Leash](Arena-Leash) or the stuck `reset` action). `0` duration means it lasts until then or until the boss dies.
- An active rage is saved, so it survives restarts. Its remaining time is kept.
- A name that does not exist in `rages` is ignored with a warning in the log. `/boss validate` finds these in `vehicleRage` and in stuck actions.

## The enrage timer

Give a rage `afterSeconds` and it starts by itself once the fight has lasted that long. It is how you stop a fight from dragging on.

- The clock starts at the first recorded damage dealt to the boss, or taken by an engaged player (see [Fight Summary](Fight-Summary) for who counts).
- Each enrage rage fires once per attempt. The check runs once a second.
- The clock restarts and an active rage ends when the damage record is cleared: the boss resets, or heals back to full by the `heal` idle action. The stuck `heal` action does not restart it.
- Several rages can have their own `afterSeconds`. Each fires at its own time, and each new one replaces the previous.

## Commands

Permission level 2. `<targets>` is an entity selector.

```text
/boss rage <targets> start <name>
/boss rage <targets> end
```

`start` only works on bosses in their active fight that have a rage with that name.

**Works on:** every version and loader.

**See also:** [Anti-Cheese](Anti-Cheese), [Arena Leash](Arena-Leash), [Phases](Phases), [Boss Fields](Boss-Fields)
