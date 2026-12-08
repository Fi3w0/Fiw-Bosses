The fight summary is an optional chat recap sent when a boss dies: the killing blow, who dealt the most damage (with percent), who took the most damage, who fell, unique drops and how long the fight took. It is off by default.

Only real participants appear. A player who never took part is never listed as "0 damage".

> [!TIP]
> Quickest start: run `/boss summary on` as an admin. It saves to `settings.json` and every boss sends the recap from the next kill.

## Quick example

Turn it on for the whole server in `settings.json`, with a top 5 list and a larger audience:

```json
{
  "fightSummary": { "enabled": true, "topCount": 5, "broadcastRange": 96 }
}
```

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

### Settings in practice

- `topCount` sets how long the rankings are. `3` fits a 5-player group, `5` to `10` suits a raid. The `/boss summary top` command accepts `1` to `10`.
- `broadcastRange` is only about outsiders. Participants always get the message wherever they are. Raise it for a world boss so onlookers see it, set `0` to tell only the fighters.
- Turn off `showDamageTaken` and `showDeaths` when you do not want to shame players who died. Keep `showUniqueDrops` on for raids: it announces who won the rare item.
- `showDuration` and `showKillingBlow` are cheap, keep them on.

## Examples

**Server default.** On for everybody, standard lists. This goes in `settings.json`.

```json
{ "fightSummary": { "enabled": true } }
```

**One boss only.** The global summary stays off. This boss, a raid boss, turns it on with a top 5.

```json
{
  "id": "raid_titan",
  "fightSummary": { "enabled": true, "topCount": 5 }
}
```

**Quiet boss.** Damage ranking only, shown to the fighters and nobody else.

```json
{
  "fightSummary": {
    "enabled": true,
    "showDamageTaken": false,
    "showDeaths": false,
    "showKillingBlow": false,
    "broadcastRange": 0
  }
}
```

**Always on for this boss**, with the damage ranking only and a longer list:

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

> [!WARNING]
> `/boss summary` rewrites the whole `settings.json`. If the file had a mistake when it was loaded, fix and reload it first, otherwise the defaults are saved over it.

---

**Works on:** every version and loader. **See also:** [Raid Rewards](Raid-Rewards) · [Settings File](Settings-File) · [Discord Webhooks](Discord-Webhooks) · [Kill Records](Kill-Records)
