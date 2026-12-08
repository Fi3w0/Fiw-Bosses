The mod keeps score of boss kills: how many times each boss died, the fastest kill and who was in that fight, the most damage one player dealt in a single fight, and kills per player. You read it with `/boss stats`. There is nothing to configure.

## What is recorded

Every rewarded kill updates the records of that boss id. A kill is recorded when the boss dies, the damage record is not empty, and it was not removed by an admin command. So `/boss kill`, the stuck `despawn` action and idle despawn record nothing. A boss does not need a `rewards` block. Variants and affixes share their boss's records.

| Record | Meaning |
|--------|---------|
| Kills | Number of recorded kills. |
| Fastest kill | The shortest fight. It is measured from the first recorded damage (dealt or taken) to the boss's death, in game time (20 ticks per second). The names of everyone in that fight are kept. |
| Top damage | The most damage one player dealt in a single fight, in boss health points, and their name. |
| Players | For each player (by UUID) their last known name and the number of kills they took part in. |

"Took part in" means being in the boss's damage record when it died: someone who hit it, or who was engaged with it and took damage or died, within [`combatTrackingRange`](Settings-File) blocks. Players who logged off before the kill still count. Loot lockouts do not matter.

## Commands

Permission level 2.

```text
/boss stats
/boss stats <bossId>
```

- `/boss stats` lists every boss with kills, most first, and its fastest time.
- `/boss stats <bossId>` shows that boss's kills, fastest kill with the party, top damage in one fight, and the top 5 players by kills. It says there are no kills when the boss has none.

Fastest times read like `2m 14s` or `45s`.

## The file

Records are saved in `config/fiw_bosses/data/records.json`. Back it up with your world. Do not edit it while the server runs. If the file cannot be read the server logs an error, keeps the old file as `records.json.broken` and starts with empty records. To clear one boss, stop the server and remove its entry. This is the layout:

```json
{
  "bosses": {
    "storm_sentinel": {
      "kills": 12,
      "fastestTicks": 2680,
      "fastestParty": ["Steve", "Alex"],
      "topDamage": 18240.0,
      "topDamageName": "Steve",
      "players": {
        "00000000-0000-0000-0000-000000000001": { "name": "Steve", "kills": 9 },
        "00000000-0000-0000-0000-000000000002": { "name": "Alex", "kills": 7 }
      }
    }
  }
}
```

`fastestTicks` is in game ticks (`2680` is 134 s). `-1` means no fastest kill yet.

A new fastest kill adds a "New fastest kill!" footer to the [Discord webhook](Discord-Webhooks).

**Works on:** every version and loader.

**See also:** [Raid Rewards](Raid-Rewards), [Fight Summary](Fight-Summary), [Discord Webhooks](Discord-Webhooks), [Commands](Commands)
