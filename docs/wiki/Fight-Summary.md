The fight summary is an optional chat recap sent when a boss dies: the killing blow, who dealt the most damage (with percent), who took the most damage, who fell, unique drops and how long the fight took. It is off by default.

Only real participants appear. A player who never took part is never listed as "0 damage".

## What it looks like

```text
Boss has been defeated! (2m 14s)
Killing blow: Steve
Top damage
 1. Steve 18,240 (61%)
 2. Alex 9,100 (30%)
 3. Sam 2,700 (9%)
Most damage taken
 1. Alex 140
 2. Steve 96
Fallen: Sam, Alex x2
Steve obtained Void Reaver
```

In game the boss name is coloured and each section has its own colour.

## Who counts as a participant

A player is part of the fight when they have damaged the boss, or the boss has targeted them in the last 10 seconds, while they are within `combatTrackingRange` blocks of the boss (default `48`, set in [Settings File](Settings-File)). The mod samples every quarter second.

- **Damage dealt** is counted whenever a player hits the boss, at any distance. It is measured in the boss's health points.
- **Damage taken** and **deaths** are only counted for engaged players within `combatTrackingRange`.
- A player who only stood nearby is never recorded.

The clock for "fight time" starts at the first recorded damage dealt, damage taken or death, and stops when the boss dies.

## Who sees it

Every participant, wherever they are, plus every player within `broadcastRange` blocks of the boss (default `64`).

The summary is sent only when it is enabled, the damage record is not empty and the boss was not removed by an admin command. `/boss kill` sends nothing.

## Settings

The global values live in `settings.json` under `fightSummary`. A boss can override any of them with its own `fightSummary` block. A field the boss leaves out falls back to the global value.

| Field | Default | What it does |
|-------|---------|--------------|
| `enabled` | `false` | Turns the summary on. |
| `showDamageDealt` | `true` | The "Top damage" list with each player's share. |
| `showDamageTaken` | `true` | The "Most damage taken" list. |
| `showDeaths` | `true` | The "Fallen" line, with `x2` for repeat deaths. |
| `showUniqueDrops` | `true` | One line per `unique` loot winner. |
| `showKillingBlow` | `true` | The "Killing blow" line. Not shown when the kill was not by a player. |
| `showDuration` | `true` | The fight time in the header. Not shown when it is `0`. |
| `topCount` | `3` | Rows in each ranking. Minimum `1`, a lower value counts as `1`. |
| `broadcastRange` | `64` | Blocks around the boss whose players also see it. A negative value counts as `0`. |

A section with no entries (nobody took damage, nobody died) is left out.

Per-boss override, always on for this boss, only the damage ranking:

```json
{
  "fightSummary": {
    "enabled": true,
    "showDamageTaken": false,
    "showDeaths": false,
    "topCount": 5
  }
}
```

## Changing it live

These commands change the global values and save them to `settings.json`. They need permission level 2. They do not touch any boss's own `fightSummary` block.

```text
/boss summary                         show the current settings
/boss summary on | off
/boss summary top <1-10>
/boss summary show <damage|taken|deaths|drops|killer|duration> <true|false>
```

`/boss summary` rewrites the whole `settings.json`. If the file had a mistake when it was loaded, fix and reload it first, otherwise the defaults are saved over it.

**Works on:** every version and loader.

**See also:** [Raid Rewards](Raid-Rewards), [Settings File](Settings-File), [Discord Webhooks](Discord-Webhooks), [Kill Records](Kill-Records)
