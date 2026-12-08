The arena leash stops players from dragging a boss far away to cheese it. A boss pulled too far from where it spawned resets: it teleports home, heals to full, goes back to phase 1, ends any rage, and its damage record is cleared. Nobody earns loot for the abandoned attempt.

```json
{
  "arena": {
    "radius": 32,
    "resetMessage": "&7{boss}&7 retreats to its lair and recovers.",
    "minionsOnReset": "despawn"
  }
}
```

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `0` | Distance in blocks from the spawn point. `0` or less means no leash. |
| `resetMessage` | `&7{boss}&7 retreats to its lair and recovers.` | Sent to players within 64 blocks of the boss after it is back home. `{boss}` is the display name. Empty means silent. |
| `minionsOnReset` | `"despawn"` | What happens to the boss's own custom minions: `"despawn"` removes them with no loot, `"teleport"` brings them to the boss. Anything else counts as `"despawn"`. |

## How it works

- The check runs once a second while the boss is in its active fight. It uses the straight distance in 3D from the spawn point, so a boss lured high up also counts. A boss can briefly go past the radius before the next check.
- The spawn point is saved with the boss. A boss that spawned before version 1.3.0 uses the spot where it was when the server first ran 1.3.0 with it.
- A reset does all of this:
  - teleports the boss to the spawn point and heals it to full
  - goes back to phase 1 (the HP phases start again) and ends the active rage and any shield
  - clears the damage record, so nobody is owed [rewards](Raid-Rewards), and the [enrage timer](Rages-and-Enrage) starts again
  - forgets the boss's target and its stuck count
  - handles minions: custom minions within 128 blocks of the boss are removed or teleported. Vanilla-base minions are not touched. See [Minions](Minions).
- The same reset can be triggered by the stuck action `reset`, see [Anti-Cheese](Anti-Cheese).

A boss with no `arena` block has no leash. Bosses do not despawn on their own unless you set up [Idle](Idle) despawn, so a leash is the usual way to stop a boss from being lost far away.

**Works on:** every version and loader.

**See also:** [Anti-Cheese](Anti-Cheese), [Rages and Enrage](Rages-and-Enrage), [Raid Rewards](Raid-Rewards), [Idle](Idle)
