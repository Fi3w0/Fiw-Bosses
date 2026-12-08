Bosses and minions never break blocks, and players may build during fights (protect spawn points and altars with a claim mod). The `antiCheese` block handles the classic cheeses: hiding where the boss cannot reach, boats and minecarts, and slowing blocks such as cobwebs.

> [!TIP]
> Quickest start: `"antiCheese": { "stuck": {} }`. A boss that cannot reach its target for 8 seconds teleports next to it. Everything else here is optional.

## Quick example

Stuck boss escalates (teleports, then teleports and strikes, then teleports and enrages), boats are destroyed and start a rage, and powder snow still slows it.

```json
{
  "antiCheese": {
    "stuck": {
      "seconds": 8,
      "escalation": [["teleport_to_target"], ["teleport_attack"], ["teleport_to_target", "rage:trapped"]]
    },
    "destroyVehicles": true,
    "vehicleRage": "boated",
    "ignoreSlowBlocks": { "blocks": { "minecraft:powder_snow": false } }
  },
  "rages": {
    "trapped": { "durationSeconds": 30, "bossBarColor": "RED" },
    "boated": { "durationSeconds": 20, "speedMultiplier": 1.5 }
  }
}
```

A full boss is in [`examples/anticheese/rift_sentinel.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/anticheese/rift_sentinel.json).

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `stuck` | off | Stuck detection. Opt-in: add the block to turn it on. It stops players from standing on a pillar or behind a fence where the boss can never reach. See Stuck detection. |
| `destroyVehicles` | `true` | Stops the boat and minecart cheese. A boss or custom minion that ends up riding a boat or minecart gets off and the vehicle is destroyed at once. A living vehicle (a horse, for example) is not destroyed, the boss just dismounts. |
| `vehicleRage` | none | Name of a [rage](Rages-and-Enrage) to start when that happens. Boss only. A name not in `rages` is reported by `/boss validate`. |
| `ignoreSlowBlocks` | off | Opt-in: cobwebs, powder snow, sweet berry bushes, honey, soul sand and other slowing blocks do not slow the boss. See Slowing blocks. |

## Stuck detection

The boss counts as stuck when it has a living target more than 3 blocks away, but stays within `radius` blocks of one spot for `seconds`. It is checked once a second and only while the boss is in its active fight. It is never checked for `guard_point` or `static` movement, before the fight starts, or during pre-death dialogue. If the target dies, comes within 3 blocks, or the boss moves out of the radius, the timer starts over.

| Setting | Default | What it does |
|---------|---------|--------------|
| `enabled` | `true` | Turn it off without deleting the block. |
| `seconds` | `8` | How long the boss must stay in place, in real seconds. Minimum `1`. `5` is strict and can fire during a normal stall, `15` gives players a long grace. |
| `radius` | `1.5` | How far (in blocks, any direction) it may move and still count as stuck. Raise it for a boss that paces back and forth at a wall. |
| `actions` | `["teleport_to_target"]` | What to do every time the boss gets stuck. |
| `escalation` | none | A list of action lists, one per occurrence (1st, 2nd, 3rd...). The last entry repeats. When present it replaces `actions`. |
| `teleportAttackMultiplier` | `1.0` | Damage of the `teleport_attack` strike, as a multiple of the boss's current melee attack damage. |
| `despawnMessage` | `&c{boss}&c was stuck and vanished.` | Sent to players within 64 blocks when `despawn` runs. |

The count of occurrences is kept for the boss's life and starts over when the boss resets (arena leash or the `reset` action).

### escalation

`escalation` is a list of steps, one per time the boss gets stuck. `[["teleport_to_target"], ["teleport_attack"], ["teleport_to_target", "rage:trapped"]]` means: first time a plain teleport, second time a teleport with a strike, third time (and every time after) a teleport and a rage. Several actions in one step run together. Use `actions` instead when every occurrence should do the same thing.

### Actions

| Action | Effect |
|--------|--------|
| `teleport_to_target` | Teleports next to the target, onto free ground within about 3 blocks (16 tries), or onto the target when boxed in. |
| `teleport_attack` | Teleports like the above, then hits the target once with a normal mob attack (armor applies). |
| `teleport_home` | Teleports to the boss's spawn point. |
| `heal` | Heals to full health. |
| `reset` | Same as the [arena leash](Arena-Leash) reset. |
| `despawn` | Removes the boss with no loot, no rewards, no summary. |
| `rage:<name>` | Starts the named rage from the boss's `rages`. |

An unknown action is ignored, and `/boss validate` warns about it. To make a stuck boss use specific abilities, combine `teleport_to_target` with a rage that lists them, as in the example above.

## Slowing blocks

`ignoreSlowBlocks` only removes the slowdown. Damage from berry bushes or freezing still applies. To make the boss immune to that, use [Damage Protection](Damage-Protection) (`"minecraft:sweet_berry_bush": 0` or `"freezing": 0`).

| Setting | Default | What it does |
|---------|---------|--------------|
| `enabled` | `true` | Turn it off without deleting the block. |
| `blocks` | `{}` | Map of block id to `true` or `false`. `false` keeps that block's slowdown. A block not listed is ignored (no slowdown). |

An empty `"ignoreSlowBlocks": {}` already turns it on for every slowing block.

## Examples

**Just unstick it.** The simplest setup. The boss teleports to its target after 8 seconds.

```json
{ "antiCheese": { "stuck": {} } }
```

**Pillar punisher.** A player who towers up out of reach gets a strike. The boss teleports and hits once, with 1.5 times its melee damage.

```json
{
  "antiCheese": {
    "stuck": { "seconds": 6, "actions": ["teleport_attack"], "teleportAttackMultiplier": 1.5 }
  }
}
```

**Boat stopper with a rage.** Boats and minecarts are destroyed (default) and the boss gets faster for 20 seconds when it happens.

```json
{
  "antiCheese": { "vehicleRage": "boated" },
  "rages": { "boated": { "durationSeconds": 20, "speedMultiplier": 1.5 } }
}
```

**Full set.** Stuck escalation ending in a reset, no slowing from cobwebs and honey, and a custom despawn line.

```json
{
  "antiCheese": {
    "stuck": {
      "seconds": 10,
      "escalation": [["teleport_to_target"], ["teleport_attack"], ["reset"]],
      "despawnMessage": "&c{boss}&c gave up."
    },
    "ignoreSlowBlocks": {}
  }
}
```

> [!WARNING]
> `despawn` removes the boss with no loot, rewards or summary, and `reset` wipes the damage record. Use them as a last resort in `escalation`, never as the first step.

## Minions

Custom minions use `destroyVehicles` and have their own stuck handling, `teleportWhenStuck`, described in [Minions](Minions). They do not use `stuck`, `ignoreSlowBlocks` or `vehicleRage`.

> [!NOTE]
> `ignoreSlowBlocks` removes only the slowdown, not the damage from berry bushes or freezing. Use [Damage Protection](Damage-Protection) for that.

---

**Works on:** every version and loader. **See also:** [Arena Leash](Arena-Leash) · [Rages and Enrage](Rages-and-Enrage) · [Damage Protection](Damage-Protection) · [Minions](Minions)
