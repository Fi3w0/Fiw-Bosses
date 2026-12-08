<!-- role: Marks | summary: Marks every player nearby, then a few seconds later punishes those still in range and in sight. -->
The boss marks every player nearby with Glowing and sends a warning message. After a long countdown, the marks detonate. A marked player takes heavy damage unless they are far away or hiding behind blocks when it happens.

**How players beat it:** Break line of sight with the boss (stand behind a wall or pillar) or be more than `dodgeRange` blocks away when the countdown ends. Dying or going creative also removes you.

| | |
|---|---|
| Hits | Players marked at the start (not creative or spectator) that are still alive, within `dodgeRange` and in the boss's line of sight at the end |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving and fighting |
| Starts when | At least one non-creative, non-spectator player within `castRadius` blocks (horizontal) and 4 blocks up or down. No target needed. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `castRadius` | `32.0` | Who gets marked: players within this distance horizontally, and 4 blocks up or down. Also the range of the two messages. |
| `castTime` | `60` | Cast animation before the countdown, in steps. `60` is about 6 s. |
| `detonationDelay` | `100` | Countdown after the cast, in steps. `100` is about 10 s. The marks are set at the very start, so the total from start to blast is `castTime` + `detonationDelay`, about 16 s. |
| `damage` | `30.0` | Damage to each marked player who did not dodge. Multiplied by the boss's ability damage scale. |
| `dodgeRange` | `28.0` | Marked players farther than this from the boss at the end take nothing. The default is below `castRadius`, so players between 28 and 32 blocks are marked but safe. |
| `preCastMessage` | none | Chat line sent to players within `castRadius` when the cast starts. Empty or missing sends nothing. `&` colour codes work. |
| `postHitMessage` | none | Chat line sent to players within `castRadius` after the blast. Empty or missing sends nothing. `&` colour codes work. |

## Example

```json
{ "type": "judgment_mark", "cooldownTicks": 600, "params": { "castRadius": 32, "castTime": 60, "detonationDelay": 100, "damage": 30, "dodgeRange": 28, "preCastMessage": "&4&lJUDGMENT!", "postHitMessage": "&7The marks have detonated." } }
```

## Details

- The list of marked players is fixed when the cast starts. Players who arrive later are not marked, and marked players who leave the area are still checked at the end.
- Glowing lasts until the blast (it is set for the whole cast plus countdown and a short margin), then is removed from everyone marked.
- At the blast each marked player is checked in turn. A player farther than `dodgeRange`, or without a clear line of sight from the boss, gets only a puff of particles. Everyone else takes `damage`.
- There is no `taunt` setting. Use the two messages instead.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the blast.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [detect_mark](detect_mark), [curse_bomb](curse_bomb), [doom_mark](doom_mark)
