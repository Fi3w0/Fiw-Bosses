Path finding decides how a boss or custom minion plans its walking route to a target. The default is plain Minecraft path finding. Switch to `shared` when a boss calls big swarms of minions, because many mobs each planning their own route is slow.

## Settings

| Setting | Where | Default | What it does |
|---------|-------|---------|--------------|
| `pathfinding` | `settings.json` | `"vanilla"` | The default for every boss and custom minion. |
| `pathfinding` | boss file | the `settings.json` value | This boss only. |
| `pathfinding` | minion file | the `settings.json` value | This minion only. Custom minions only. |

Values are `"vanilla"` and `"shared"`, in any letter case. Anything else is reported by `/boss validate` and counts as `"vanilla"`.

```json
{
  "id": "swarm_queen",
  "displayName": "&2Swarm Queen",
  "pathfinding": "shared",
  "health": 500.0,
  "phases": [
    { "hpThresholdPercent": 1.0, "abilities": [] }
  ]
}
```

## The two modes

| Mode | Behavior |
|------|----------|
| `vanilla` | Plain Minecraft ground path finding, unchanged. |
| `shared` | Fewer re-plans and shared routes, as described below. |

In `shared` mode:

- **Fewer re-plans.** An entity keeps its current route while the target is still within about 4 blocks of where the route ends, and re-plans only after a pause that depends on how far away the target is: every 0.25 s within 16 blocks, every 1 s within 32 blocks, every 2 s beyond.
- **Shared routes.** Entities chasing the same target, with the same hitbox size and the same water handling, reuse a route a squad-mate found in the last second, as long as the target has moved less than 2 blocks since. They join it at its nearest point. An entity more than 4 blocks from that route plans its own, and becomes the next one others copy.

Shared routes are only used within one dimension. A boss with `fluid.canSwim` only shares with others that can swim.

## When a change takes effect

The mode is set when the entity is created or loaded. After `/boss reload`, new spawns use the new value. Entities that are already alive keep their mode until they load again, for example after a restart. Vanilla-base minions always use their own mob's path finding.

**Works on:** every version and loader.

**See also:** [Minions](Minions), [Movement](Movement), [Settings File](Settings-File), [Water and Lava](Water-and-Lava)
