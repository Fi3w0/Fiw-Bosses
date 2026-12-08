Spawn limits stop players from spamming a boss. They cap how many of a boss can be alive and add a server-wide cooldown between summons. They only apply to **player summons** (summon items and altars, see [Summoning and Altars](Summoning-and-Altars)). Admin `/boss spawn`, command blocks, [schedules](Schedules) and Fiw Custom Items `run_command` items are never limited.

> [!TIP]
> Quickest start: `"spawnLimits": { "maxAlive": 1 }`. Nobody can summon a second copy while one is alive.

## Quick example

One boss at a time, and a 30 minute pause on the whole server after each summon, with custom messages.

```json
{
  "spawnLimits": {
    "maxAlive": 1,
    "cooldownSeconds": 1800,
    "aliveMessage": "&c{boss}&c is already awake.",
    "cooldownMessage": "&c{boss}&c can be summoned again in {time}.",
    "playerCooldownMessage": "&cYou can summon {boss}&c again in {time}."
  }
}
```

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `maxAlive` | `0` | Refuse a summon while this many of this boss are alive. `0` or less means unlimited. |
| `cooldownSeconds` | `0` | Real seconds the whole server must wait between two summons of this boss, whoever does them. `0` means none. |
| `aliveMessage` | `&c{boss}&c is already awake.` | Shown when `maxAlive` is reached. |
| `cooldownMessage` | `&c{boss}&c can be summoned again in {time}.` | Shown during the server-wide cooldown. |
| `playerCooldownMessage` | `&cYou can summon {boss}&c again in {time}.` | Shown during a summon entry's per-player cooldown. |

Placeholders in all three messages: `{boss}` (display name), `{alive}`, `{max}` and `{time}`. `{time}` reads like `1h 05m`, `12m 30s` or `45s`, and is `0s` in `aliveMessage`. `&` colour codes work.

### maxAlive or cooldown

Use `maxAlive` when you want one fight at a time, it lifts as soon as the boss dies. Use `cooldownSeconds` when you want a pause between fights even if the first boss dies fast. Using both is common: `maxAlive` `1` and a `cooldownSeconds` of `600` means the boss cannot return for 10 minutes after the last summon. The cooldown counts from the summon, not from the kill.

The per-player wait itself is not set here. It is `cooldownSeconds` inside each entry of the boss's `summon` list.

## Examples

**One at a time.** Nothing else.

```json
{ "spawnLimits": { "maxAlive": 1 } }
```

**Hourly world boss.** Anyone can summon it, but only once an hour for the whole server. A friendly message shows the remaining time.

```json
{
  "spawnLimits": {
    "cooldownSeconds": 3600,
    "cooldownMessage": "&6{boss}&6 is resting. Try again in {time}."
  }
}
```

**Three allowed, per-player waits too.** Up to 3 alive, a short server pause, and each player also waits through their own entry cooldown (set in the boss's `summon` list, see [Summoning and Altars](Summoning-and-Altars)).

```json
{
  "spawnLimits": { "maxAlive": 3, "cooldownSeconds": 120, "aliveMessage": "&c{alive}/{max} {boss}&c are already awake." },
  "summon": [ { "item": "minecraft:blaze_rod", "cooldownSeconds": 900 } ]
}
```

## How it is checked

When a player uses a summon item the mod checks, in this order:

1. `maxAlive`: how many bosses of this id are alive.
2. The server-wide `cooldownSeconds`, measured from the last successful player summon of this boss.
3. The entry's per-player `cooldownSeconds`.

The first failed check sends its message and the item is kept. A summon refused for lack of room does not start any cooldown.

## What counts as alive

Every boss of this id counts, whichever way it was spawned (player, command or schedule), and whichever variant it is. Bosses in unloaded chunks count too, because the mod keeps its own list. A boss leaves the list when it dies or is removed. A boss that is only unloaded stays on it.

The state is saved in `config/fiw_bosses/data/spawns.json`, so cooldowns and the alive list survive restarts.

## Commands

Permission level 2.

```text
/boss limits <bossId>
/boss limits <bossId> reset
```

The first shows the alive count (as `1/1 alive` when `maxAlive` is set) and the remaining server-wide cooldown. `reset` clears the server-wide and per-player cooldowns and the alive list, then counts again the bosses of that id that are loaded right now. Use it if a boss was deleted by a world edit or a crash and the mod still thinks it is alive. Bosses in unloaded chunks are added back when their chunk loads.

> [!WARNING]
> Limits do nothing against `/boss spawn`, command blocks and [schedules](Schedules). If a summoned boss seems stuck at "already awake" after you deleted it by editing the world, run `/boss limits <bossId> reset`.

---

**Works on:** every version and loader. **See also:** [Summoning and Altars](Summoning-and-Altars) · [Schedules](Schedules) · [Variants](Variants)
