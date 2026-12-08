Schedules make a boss spawn on its own at a set place, either every N minutes or at fixed times of day, with server-wide countdown messages first. Use them for world events. At most one boss from a schedule is alive at a time. While the last one lives (even in an unloaded chunk) the schedule skips its turn.

> [!TIP]
> Quickest start: copy `examples/schedules/clockwork_guardian.json` into `config/fiw_bosses/bosses/`, run `/boss reload`, then use `/boss schedule trigger clockwork_guardian` to see the countdown and spawn now.

There are two places to write a schedule:

- In `settings.json` under `"schedules": [ ... ]`. Each entry needs `id` and `boss`.
- In a boss file as `"schedule": { ... }`. `id` and `boss` default to that boss. A `boss` that names another boss is ignored with a warning.

If the same boss is scheduled in both places, the boss file wins and the `settings.json` entry is ignored. `/boss reload` and the server log list every problem found. `examples/schedules/clockwork_guardian.json` is a working boss file with an interval schedule. Copy it to `config/fiw_bosses/bosses/`.

## Quick example

Two daily spawns of a hard Ember Warden in the Nether, at 18:00 and 21:30 server time, at one of two places, with a countdown at 10 minutes, 1 minute and 10 seconds.

```json
{
  "schedules": [
    {
      "id": "nether_warden",
      "boss": "ember_warden",
      "variant": "hard",
      "times": ["18:00", "21:30"],
      "locations": [
        { "dimension": "minecraft:the_nether", "x": 120, "y": 70, "z": -40 },
        { "dimension": "minecraft:the_nether", "x": -300, "z": 210 }
      ],
      "announceSeconds": [600, 60, 10],
      "announceMessage": "&e{boss}&e awakens in {time} at {x}, {y}, {z}!",
      "spawnMessage": "&6{boss}&6 has awakened at {x}, {y}, {z}!"
    }
  ]
}
```

The same idea inside a boss file (the schedule goes in the boss's own JSON, and `id` and `boss` default to that boss):

```json
{
  "id": "clockwork_guardian",
  "displayName": "&6&lClockwork Guardian",
  "health": 300.0,
  "schedule": {
    "intervalMinutes": 30,
    "locations": [ { "dimension": "minecraft:overworld", "x": 0, "z": 0 } ],
    "announceSeconds": [600, 60, 10]
  },
  "phases": [
    { "hpThresholdPercent": 1.0, "abilities": [ { "type": "slam", "cooldownTicks": 160, "params": { "radius": 4, "damage": 8 } } ] }
  ]
}
```

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `id` | the boss id (boss file) | Unique schedule name, used by `/boss schedule trigger`. Required in `settings.json`. A repeated id disables the later schedule. |
| `boss` | the boss id (boss file) | Boss to spawn. Required in `settings.json`. An unknown boss disables the schedule. |
| `variant` | none | [Variant](Variants) to spawn. An unknown name spawns the normal boss. |
| `enabled` | `true` | `false` turns the schedule off without deleting it. |
| `intervalMinutes` | `0` | Spawn every N real minutes. `0` or less means this is not an interval schedule. |
| `times` | none | Daily spawn times as `"HH:mm"` in 24 hour format, in the server's time zone. `"9:30"` is accepted. |
| `locations` | none, required | List of places. One is picked at random per spawn. |
| `announceSeconds` | `[600, 60, 10]` | Countdown broadcasts, in seconds before the spawn. Values of `0` or less are ignored. An empty list means no countdown. |
| `announceMessage` | `&e{boss}&e awakens in {time} at {x}, {y}, {z}!` | Countdown text. Empty means silent. |
| `spawnMessage` | `&6{boss}&6 has awakened at {x}, {y}, {z}!` | Sent when the boss appears. Empty means silent. |

Use **exactly one** of `intervalMinutes` and `times`. A schedule with both or neither is disabled with a warning. A schedule with no `locations`, a bad time or an unknown boss is also disabled with a warning.

Each location:

| Field | Default | What it does |
|-------|---------|--------------|
| `dimension` | `minecraft:overworld` | Dimension id. An unknown dimension logs a warning and nothing spawns. |
| `x`, `z` | `0` | Block position. |
| `y` | none | Height. When left out, the boss stands on the top block at that spot. |

### intervalMinutes or times

`intervalMinutes` is a repeating timer: `30` spawns every half hour, good for a busy server's roaming boss. `times` is a clock: `["20:00"]` is every evening at eight, good for an event people plan around. The clock is the server's time zone. There is no day-of-week setting, so for a weekends-only event use `enabled` and `/boss reload`, or run `/boss schedule trigger <id>` yourself.

### announceSeconds

Seconds before the spawn at which a countdown message goes out. `[600, 60, 10]` warns 10 minutes, 1 minute and 10 seconds before. Give `[]` for a surprise spawn, or `[300]` for one warning. The countdown also shows where the boss will appear, which is what draws players to the spot.

### locations

One entry is picked at random for each spawn. List several for a roaming boss. Leave out `y` and the boss stands on the highest block at that spot, which is almost always what you want. Give `y` for caves or the Nether, where a top block would be the ceiling.

Message placeholders: `{boss}` (display name), `{time}` (such as `10m 00s` or `45s`), `{x}`, `{y}`, `{z}` and `{dimension}`. In the countdown, `{y}` shows `~` when the location has no `y`. In the spawn message `{y}` is the real height.

## Examples

**Roaming boss.** Spawns every 45 minutes at the world centre. Nothing else to set. This uses a default countdown.

```json
{ "id": "roamer", "boss": "clockwork_guardian", "intervalMinutes": 45, "locations": [ { "x": 0, "z": 0 } ] }
```

**Evening world boss.** One fixed time, a long warning, and a message that tells players where to go. There is no weekday setting, so for a weekends-only event flip `"enabled"` on Friday and Monday and run `/boss reload`.

```json
{
  "id": "evening_titan",
  "boss": "storm_sentinel",
  "times": ["20:00"],
  "locations": [ { "dimension": "minecraft:overworld", "x": 500, "z": -200 } ],
  "announceSeconds": [900, 300, 60, 10],
  "announceMessage": "&e{boss}&e rises in {time} at {x}, {z}. Bring friends!",
  "spawnMessage": "&c{boss}&c has risen at {x}, {y}, {z}!"
}
```

**Random lair, hard variant.** Two lairs in different dimensions, the nether one underground.

```json
{
  "id": "hard_hunt",
  "boss": "ember_warden",
  "variant": "hard",
  "intervalMinutes": 120,
  "locations": [
    { "dimension": "minecraft:overworld", "x": 300, "z": 300 },
    { "dimension": "minecraft:the_nether", "x": 100, "y": 70, "z": -80 }
  ],
  "spawnMessage": "&4The hunt begins! {boss}&4 is at {x}, {y}, {z} in {dimension}."
}
```

**Event with rewards and a record.** Pair a schedule with [Raid Rewards](Raid-Rewards) and a 22 hour lockout, so each player can loot the daily boss once a day. Scheduled spawns ignore [Spawn Limits](Spawn-Limits).

```json
{
  "schedule": { "times": ["19:00"], "locations": [ { "x": 0, "z": 0 } ] },
  "rewards": { "lootMode": "per_player", "lockoutHours": 22 }
}
```

## When it fires

- **Interval schedules** start counting one interval after the server first sees the schedule. The next time is saved, so the count continues across restarts. If a restart takes longer than the time that was left, the boss spawns right after the server starts.
- **Daily times** fire at each listed time. A slot that was missed by up to a minute (lag, a restart) still fires once. A slot missed by more than that is skipped until the next day.
- The schedule is checked once a second. If the server is empty and `pause-when-empty-seconds` in `server.properties` (Minecraft 1.21.2 and newer) has paused it, nothing is checked, so an interval spawn that came due is made as soon as someone joins. A daily time is only made up if it is less than a minute late.
- If the schedule's last boss is still alive when its time comes, that turn is skipped and the next time is counted from then.
- The countdown picks the location when the first message goes out, so the spawn matches what was announced. After a restart the location is picked again.
- At most one countdown message is sent per second: the closest mark that has been crossed. After a restart with 30 s left, you get the 60 s message once and then the 10 s one, not a burst including the 600 s message.
- The countdown stops while the schedule's boss is alive.
- If the boss does not fit at the spot (not enough open space), a warning is logged, nothing spawns, and the schedule counts that turn as done.

Scheduled spawns are not limited by [Spawn Limits](Spawn-Limits). They roll [affixes](Affixes) like any other spawn. The spawn point becomes the boss's arena center.

## Commands

Permission level 2.

```text
/boss schedule list
/boss schedule trigger <id>
```

`list` shows every schedule, its boss, its timing and when it runs next (or "boss alive"). `trigger` spawns it now, unless its last boss is still alive. It does not change the normal timing. After a `/boss reload`, new schedules show up in `list`.

State is kept in `config/fiw_bosses/data/schedules.json`.

> [!WARNING]
> A schedule with both `intervalMinutes` and `times`, or with neither, is disabled with a log warning, and so is one with no `locations`. After editing, read the log or run `/boss reload`, which lists every problem.

> [!NOTE]
> Make sure the area is loaded and has room. If the boss does not fit at the spot, nothing spawns and that turn counts as done.

---

**Works on:** every version and loader. **See also:** [Spawn Limits](Spawn-Limits) · [Variants](Variants) · [Settings File](Settings-File) · [Commands](Commands)
