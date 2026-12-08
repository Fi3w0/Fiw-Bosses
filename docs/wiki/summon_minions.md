<!-- role: Summons | summary: Calls minions from the current phase's minion list around the boss. -->
![role: Summons](https://img.shields.io/badge/role-Summons-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **spawns the minions** listed in its current phase, in a burst of soul fire, and they attack the boss's target. This ability has no minion settings of its own. The list, counts and caps live in the phase (see [Minions](Minions) and [Phases](Phases)).

<!-- diagram: circle radius=6.5 label="spawn ring" -->
![Hit area](images/summon_minions-area.svg)

> [!TIP]
> **How players beat it:** kill the minions quickly before the next wave, or burst the boss while the cap keeps new ones from spawning.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks. Only sent when at least one minion was spawned. `&` colour codes work. |

Each entry in the phase's `minions` list has these fields:

| Field | Default | Good range | What it does |
|-------|---------|------------|--------------|
| `minionId` | none | | Id of a minion file. Takes priority over `entityType`. |
| `entityType` | none | | Older form: a mob id such as `minecraft:skeleton`, used only when there is no `minionId`. |
| `count` | `1` | 1 to 4 | How many to spawn per summon. |
| `maxAlive` | `4` | 2 to 8 | Cap on living minions. See Details. |
| `spawnRadius` | `5.0` | 3 to 8 | How far from the boss they appear. |

## Examples

**Default, with a taunt.** Needs a `minions` list in the same phase (the entry is below it).

```json
{
  "type": "summon_minions",
  "cooldownTicks": 200,
  "params": {
    "taunt": "&5&lRise, servants!"
  }
}
```

Phase entry that goes with it:

```json
{ "minions": [ { "minionId": "shadow_guard", "count": 2, "maxAlive": 4, "spawnRadius": 5.0 } ] }
```

**Early phase:** a slow trickle of one guard at a time.

```json
{"type": "summon_minions", "cooldownTicks": 300}
```

Phase entry that goes with it:

```json
{ "minions": [ { "minionId": "shadow_guard", "count": 1, "maxAlive": 2, "spawnRadius": 4.0 } ] }
```

**Last phase:** frequent waves, with a bigger list.

```json
{
  "type": "summon_minions",
  "cooldownTicks": 140,
  "params": {
    "taunt": "&4&lAll of you, to me!"
  }
}
```

Phase entry that goes with it:

```json
{
  "minions": [
    { "minionId": "shadow_guard", "count": 3, "maxAlive": 6, "spawnRadius": 6.0 },
    { "entityType": "minecraft:skeleton", "count": 2, "maxAlive": 6 }
  ]
}
```

## Details

- Hits nothing and does no damage (the minions do their own). Starts when the boss has a target and the current phase has at least one entry in `minions`.
- Each minion appears 1.5 blocks away plus a random extra up to `spawnRadius`, in a random direction, at the boss's height.
- `maxAlive` is a shared cap for this ability: it counts every living minion this ability has summoned, from all entries of the list together. If it is reached, an entry spawns nothing. Otherwise an entry spawns `count`, or fewer to stay at the cap. Minions from other sources are not counted.
- The count is reset when the phase changes, because abilities are rebuilt.
- The first summon waits half the cooldown, then each later one waits the full `cooldownTicks` (default `60` when left out, counting every second tick: `200` is about 20 s).
- Minions are given the boss's current target. They are marked as the boss's minions and never attack it.
- It holds no locks, so it runs alongside other abilities.

---

**Works on:** every version and loader. **See also:** [Minions](Minions) · [Phases](Phases) · [Abilities](Abilities) · [sacrifice_minion](sacrifice_minion)
