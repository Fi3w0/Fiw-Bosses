`config/fiw_bosses/settings.json` holds the settings that apply to the whole server. A boss or minion can override a few of them in its own file. The mod creates the file with defaults the first time it starts, and `/boss reload` reads it again. A ready copy with sample affixes is in [`examples/settings.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/settings.json).

> [!TIP]
> You never need to write this file from scratch. Start the server once, then edit the one the mod made. Only keep the keys you change.

## Quick example

A typical server file: fight summary on, a Discord webhook, shared path finding for big swarms and one shared affix.

```json
{
  "fightSummary": { "enabled": true, "topCount": 5 },
  "webhooks": { "discord": "https://discord.com/api/webhooks/ID/TOKEN" },
  "pathfinding": "shared",
  "affixes": { "swift": { "name": "&bSwift", "speedMultiplier": 1.35 } }
}
```

## The default file

This is the file with every key at its default:

```json
{
  "fightSummary": {
    "enabled": false,
    "showDamageDealt": true,
    "showDamageTaken": true,
    "showDeaths": true,
    "showUniqueDrops": true,
    "showKillingBlow": true,
    "showDuration": true,
    "topCount": 3,
    "broadcastRange": 64
  },
  "combatTrackingRange": 48,
  "showBossBarHealth": false,
  "webhooks": { "discord": "" },
  "pathfinding": "vanilla",
  "domainBreakSound": true,
  "domainBreakVolume": 50,
  "schedules": [],
  "affixes": {}
}
```

You can leave out any key. A missing key, or a missing field inside `fightSummary`, uses its default.

## Keys

Every key of the file, in the order of the default file above.

| Key | Default | What it does |
|-----|---------|--------------|
| `fightSummary` | see below | Default [Fight Summary](Fight-Summary) for every boss. A boss's own `fightSummary` overrides it field by field. |
| `combatTrackingRange` | `48` | Blocks around a boss within which players count as in the fight for damage taken and deaths. Raise it for big arenas so players at the edge are counted, lower it to ignore bystanders. `0` or less resets to `48`. |
| `showBossBarHealth` | `false` | When `true`, the boss bar title shows the real HP (such as `1,500/1,500`) for every boss. Handy for testing balance, spoiler for a mystery boss. A boss's own `bossBar.showHealth` overrides it. |
| `webhooks` | `{ "discord": "" }` | The Discord kill webhook, see [Discord Webhooks](Discord-Webhooks). |
| `pathfinding` | `"vanilla"` | Default path finding for bosses and custom minions, `"vanilla"` or `"shared"`. See [Path Finding](Path-Finding). An unknown value is reported and counts as `"vanilla"`. |
| `domainBreakSound` | `true` | Turns the collapse sound of the `domain` ability on or off for every boss. |
| `domainBreakVolume` | `50` | Volume of that sound, `0` (silent) to `100` (the loudest the setting allows). Use `20` if players find it startling. Values outside are clamped, and a warning is logged. The sound carries 48 blocks. |
| `schedules` | `[]` | Scheduled spawns, see [Schedules](Schedules). |
| `affixes` | `{}` | Shared [affix](Affixes) library by id. |

### fightSummary

| Key | Default | What it does |
|-----|---------|--------------|
| `enabled` | `false` | Turns the summary on. |
| `showDamageDealt` | `true` | Show the top damage list. |
| `showDamageTaken` | `true` | Show the most damage taken list. |
| `showDeaths` | `true` | Show who fell. |
| `showUniqueDrops` | `true` | Show unique drop winners. |
| `showKillingBlow` | `true` | Show who landed the killing blow. |
| `showDuration` | `true` | Show the fight time. |
| `topCount` | `3` | Rows per ranking. Minimum `1`. |
| `broadcastRange` | `64` | Players within this many blocks of the boss see it too. |

### webhooks

| Key | Default | What it does |
|-----|---------|--------------|
| `discord` | `""` | Discord webhook URL. Empty means no webhook. |
| `enabled` | not set | Set `false` to turn the global webhook off while keeping the URL. |

## Examples

**Minimal.** Only turn the summary on. Everything else stays at its default.

```json
{ "fightSummary": { "enabled": true } }
```

**Public server.** Summary on, Discord kill feed, quieter domain sound.

```json
{
  "fightSummary": { "enabled": true, "topCount": 5, "broadcastRange": 96 },
  "webhooks": { "discord": "https://discord.com/api/webhooks/ID/TOKEN" },
  "domainBreakVolume": 25
}
```

**Event server.** A schedule, shared affixes and shared path finding in one file. See [Schedules](Schedules) and [Affixes](Affixes).

```json
{
  "pathfinding": "shared",
  "schedules": [
    {
      "id": "evening_boss",
      "boss": "storm_sentinel",
      "times": ["20:00"],
      "locations": [ { "x": 0, "z": 0 } ]
    }
  ],
  "affixes": {
    "armored": { "name": "&7Armored", "armorBonus": 8, "healthMultiplier": 1.25 }
  }
}
```

**Balance testing.** Show real boss HP and widen the fight range while you tune a boss.

```json
{ "showBossBarHealth": true, "combatTrackingRange": 64 }
```

## How the file is loaded

- Unknown keys are ignored, and `/boss validate` and the server log report them with a hint (for example `did you mean 'webhooks'?`).
- If the file is not valid JSON, or a value has the wrong type (text where a number goes), the whole file is rejected, an error is logged and the defaults are used.
- `/boss reload` applies every key to the next thing that uses it. Bosses that are already alive keep the path finding mode they started with until they load again.
- The `/boss summary` commands change `fightSummary` and **rewrite the whole file** with the current values. If the file failed to load and the defaults are active, a `/boss summary` command would save those defaults over your broken file. Fix and reload first.
- The file is written safely (a temporary file is moved over it), so a crash in the middle does not leave half a file.

> [!WARNING]
> One wrong type, such as `"topCount": "3"` in quotes, rejects the whole file and every setting falls back to its default. Check the server log after `/boss reload`.

> [!NOTE]
> Never share this file with the webhook URL in it, see [Discord Webhooks](Discord-Webhooks).

---

**Works on:** every version and loader. **See also:** [Config Files](Config-Files) · [Fight Summary](Fight-Summary) · [Discord Webhooks](Discord-Webhooks) · [Schedules](Schedules)
