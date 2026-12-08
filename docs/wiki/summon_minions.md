<!-- role: Summons | summary: Calls minions from the current phase's minion list around the boss. -->
The boss spawns the minions listed in its current phase, in a burst of soul fire, and they attack the boss's target. This ability has no minion settings of its own. The list, counts and caps live in the phase (see [Minions](Minions) and [Phases](Phases)).

**How players beat it:** Kill the minions quickly before the next wave, or burst the boss while the cap keeps new ones from spawning.

| | |
|---|---|
| Hits | Nothing, it spawns mobs |
| Damage | None (the minions do their own) |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a target and the current phase has at least one entry in `minions` |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks. Only sent when at least one minion was spawned. `&` colour codes work. |

Each entry in the phase's `minions` list has these fields:

| Field | Default | What it does |
|-------|---------|--------------|
| `minionId` | none | Id of a minion file. Takes priority over `entityType`. |
| `entityType` | none | Older form: a mob id such as `minecraft:skeleton`, used only when there is no `minionId`. |
| `count` | `1` | How many to spawn per summon. |
| `maxAlive` | `4` | Cap on living minions. See Details. |
| `spawnRadius` | `5.0` | How far from the boss they appear. |

## Example

```json
{ "type": "summon_minions", "cooldownTicks": 200, "params": { "taunt": "&5&lRise, servants!" } }
```

Phase entry that goes with it:

```json
{ "minions": [ { "minionId": "shadow_guard", "count": 2, "maxAlive": 4, "spawnRadius": 5.0 } ] }
```

## Details

- Each minion appears 1.5 blocks away plus a random extra up to `spawnRadius`, in a random direction, at the boss's height.
- `maxAlive` is a shared cap for this ability: it counts every living minion this ability has summoned, from all entries of the list together. If it is reached, an entry spawns nothing. Otherwise an entry spawns `count`, or fewer to stay at the cap. Minions from other sources are not counted.
- The count is reset when the phase changes, because abilities are rebuilt.
- The first summon waits half the cooldown, then each later one waits the full `cooldownTicks` (default `60` when left out, counting every second tick: `200` is about 20 s).
- Minions are given the boss's current target. They are marked as the boss's minions and never attack it.
- If a minion cannot be created (unknown id or mob type), it is skipped silently.
- It holds no locks, so it runs alongside other abilities.

**Works on:** every version and loader.

**See also:** [Minions](Minions), [Phases](Phases), [Abilities](Abilities), [sacrifice_minion](sacrifice_minion)
