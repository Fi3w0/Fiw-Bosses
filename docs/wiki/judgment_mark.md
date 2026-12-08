<!-- role: Marks | summary: Marks every player nearby, then a few seconds later punishes those still in range and in sight. -->
![role: Marks](https://img.shields.io/badge/role-Marks-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **marks every player nearby** with Glowing and sends a warning message. After a long countdown, the marks detonate. A marked player takes heavy damage unless they are far away or hiding behind blocks when it happens.

<!-- diagram: marks radius=32 count=4 label="marked players" -->
![Hit area](images/judgment_mark-area.svg)

> [!TIP]
> **How players beat it:** break line of sight with the boss (stand behind a wall or pillar) or be more than `dodgeRange` blocks away when the countdown ends. Dying or going creative also removes you.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `castRadius` | `32.0` | 20 to 48 | Who gets marked: players within this distance horizontally, and 4 blocks up or down. Also the range of the two messages. |
| `castTime` | `60` | 30 to 80 | Cast animation before the countdown, in steps. `60` is about 6 s. |
| `detonationDelay` | `100` | 60 to 140 | Countdown after the cast, in steps. `100` is about 10 s. The marks are set at the very start, so the total from start to blast is `castTime` + `detonationDelay`, about 16 s. A longer countdown gives players more time to find cover. |
| `damage` | `30.0` | 12 to 40 | Damage to each marked player who did not dodge. It ignores armor. Multiplied by the boss's ability damage scale. |
| `dodgeRange` | `28.0` | 20 to 40 | Marked players farther than this from the boss at the end take nothing. The default is below `castRadius`, so players between 28 and 32 blocks are marked but safe. Keep it below `castRadius`. |
| `preCastMessage` | none | | Chat line sent to players within `castRadius` when the cast starts. Empty or missing sends nothing. `&` colour codes work. |
| `postHitMessage` | none | | Chat line sent to players within `castRadius` after the blast. Empty or missing sends nothing. `&` colour codes work. |

## Examples

**Default, with a message.** A good first version to test in your arena. There is no `taunt` setting, use the two messages.

```json
{
  "type": "judgment_mark",
  "cooldownTicks": 600,
  "params": { "preCastMessage": "&4&lJUDGMENT!" }
}
```

**Soft verdict** for an early phase: long countdown, mild damage.

```json
{
  "type": "judgment_mark",
  "cooldownTicks": 800,
  "params": { "detonationDelay": 130, "damage": 15, "dodgeRange": 22 }
}
```

**Final judgment** for the last phase: quick and brutal.

```json
{
  "type": "judgment_mark",
  "cooldownTicks": 500,
  "params": {
    "castTime": 40, "detonationDelay": 70, "damage": 36, "dodgeRange": 36,
    "castRadius": 44, "preCastMessage": "&4&lNO ESCAPE.",
    "postHitMessage": "&7The marks have detonated."
  }
}
```

## Timeline

<!-- timeline: Cast 6 | Countdown 10 | cooldown=60 -->
![Timeline](images/judgment_mark-timeline.svg)

The cooldown in the picture is for `"cooldownTicks": 600`. It counts every 2nd tick, so `600` is about 60 s, and it starts after the blast.

## Details

- Hits players marked at the start (not creative or spectator) that are still alive, within `dodgeRange` and in the boss's line of sight at the end.
- Starts when at least one non-creative, non-spectator player is within `castRadius` blocks (horizontal) and 4 blocks up or down. No target needed. The boss keeps moving and fighting.
- The list of marked players is fixed when the cast starts. Players who arrive later are not marked, and marked players who leave the area are still checked at the end.
- Glowing lasts until the blast (it is set for the whole cast plus countdown and a short margin), then is removed from everyone marked.
- At the blast each marked player is checked in turn. A player farther than `dodgeRange`, or without a clear line of sight from the boss, gets only a puff of particles. Everyone else takes `damage`.
- There is no `taunt` setting. Use the two messages instead.
- `cooldownTicks` (default `60` when left out) counts every second tick and starts after the blast.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [detect_mark](detect_mark) · [curse_bomb](curse_bomb) · [doom_mark](doom_mark)
