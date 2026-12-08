The arena leash stops players from dragging a boss far away to cheese it. A boss pulled too far from where it spawned resets: it teleports home, heals to full, goes back to phase 1, ends any rage, and its damage record is cleared. Nobody earns loot for the abandoned attempt.

<!-- diagram: circle radius=32 label="leash radius" -->
![Leash radius](images/Arena-Leash-area.svg)

The picture shows the radius used in the example (`32`). The default is `0`, which means no leash.

> [!TIP]
> Quickest start: `"arena": { "radius": 40 }`. Pick a radius a little bigger than your arena build, so the fight fits but a boss cannot be pulled out of it.

## Quick example

A 32 block leash. A boss dragged further than that goes home, heals and starts over, and its minions are removed.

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
| `radius` | `0` | Distance in blocks from the spawn point. `0` or less means no leash. `24` to `40` suits a normal arena, `64` or more suits an open world boss that roams. A very small radius (under about 12) can reset the boss in a normal fight when it chases a player. |
| `resetMessage` | `&7{boss}&7 retreats to its lair and recovers.` | Sent to players within 64 blocks of the boss after it is back home. `{boss}` is the display name. Empty means silent. |
| `minionsOnReset` | `"despawn"` | What happens to the boss's own custom minions: `"despawn"` removes them with no loot (so a reset never gives free minion drops), `"teleport"` brings them home with the boss (keeps a ready swarm). Anything else counts as `"despawn"`. |

## Examples

**Basic arena.** A boss in a dungeon room.

```json
{ "arena": { "radius": 30 } }
```

**World boss with a message.** A bigger leash and a clear line when it resets, for players who lured it away.

```json
{
  "arena": {
    "radius": 64,
    "resetMessage": "&c{boss}&c shakes off its chasers and returns to its throne."
  }
}
```

**Minion boss, keep the swarm.** Resets teleport the minions home with the boss instead of deleting them, so players cannot thin the swarm by luring.

```json
{
  "arena": { "radius": 40, "minionsOnReset": "teleport" }
}
```

**Layered anti-cheese.** The leash plus stuck detection: a boss that cannot reach anyone teleports to its target first, then resets the second time. See [Anti-Cheese](Anti-Cheese).

```json
{
  "arena": { "radius": 36 },
  "antiCheese": { "stuck": { "seconds": 10, "escalation": [["teleport_to_target"], ["reset"]] } }
}
```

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

> [!WARNING]
> A reset clears the damage record, so players who fought for ten minutes get nothing. Tell your players the radius, and do not set it smaller than the area you expect the fight to cover.

> [!NOTE]
> Scheduled bosses use their spawn point as the arena centre, so a schedule plus a leash keeps world bosses near their spot.

---

**Works on:** every version and loader. **See also:** [Anti-Cheese](Anti-Cheese) · [Rages and Enrage](Rages-and-Enrage) · [Raid Rewards](Raid-Rewards) · [Idle](Idle)
