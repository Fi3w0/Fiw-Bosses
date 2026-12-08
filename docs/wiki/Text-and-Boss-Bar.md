Text in a boss file (names, messages, dialogue) can be coloured with `&` codes, and every boss shows a boss bar at the top of the screen. This page lists the codes and the bar's settings.

## Colour codes

Write `&` followed by one character. `"&6&lSkeleton King"` is gold and bold.

| Code | Colour | Code | Colour |
|------|--------|------|--------|
| `&0` | Black | `&8` | Dark gray |
| `&1` | Dark blue | `&9` | Blue |
| `&2` | Dark green | `&a` | Green |
| `&3` | Dark aqua | `&b` | Aqua |
| `&4` | Dark red | `&c` | Red |
| `&5` | Dark purple | `&d` | Light purple |
| `&6` | Gold | `&e` | Yellow |
| `&7` | Gray | `&f` | White |

| Code | Style |
|------|-------|
| `&l` | Bold |
| `&o` | Italic |
| `&n` | Underline |
| `&m` | Strikethrough |
| `&k` | Obfuscated (scrambled letters) |
| `&r` | Reset everything |

Rules:

- **A colour code clears the styles before it.** Write the colour first and the styles after: `&6&lGold bold` works, `&l&6Gold` is gold but not bold.
- Styles stack: `&l&n` is bold and underlined.
- `&r` removes the colour and all styles.
- Codes are not case sensitive: `&C` is the same as `&c`.
- Anything that is not a valid code stays as written. That includes hex colours such as `&#ff0000`: they are not supported and show up as text.
- A lone `&` at the very end of a line is shown as `&`.

The codes work in `displayName`, phase `transitionMessage`, ability `taunt` and message fields, dialogue lines, shield messages, summon messages and most other text fields in the boss files. In JSON, quote the whole text: `"displayName": "&c&lFire Lord"`.

If the codes show up as text in the game, see [Troubleshooting](Troubleshooting#the-name-shows--codes).

## Boss bar

Players within 64 blocks see the bar while the fight is active. It shows `displayName` as its title and the boss's health as the fill. It is hidden while a boss waits for its pre-fight dialogue, see [Dialogue](Dialogue).

```json
{
  "id": "bar_boss",
  "displayName": "&5Bar Boss",
  "bossBar": { "color": "PURPLE", "overlay": "NOTCHED_10", "showHealth": true },
  "phases": [ {} ]
}
```

| Setting | Default | What it does |
|---------|---------|--------------|
| `color` | `"RED"` | `PINK`, `BLUE`, `RED`, `GREEN`, `YELLOW`, `PURPLE` or `WHITE`. Not case sensitive. |
| `overlay` | `"PROGRESS"` | `PROGRESS` (smooth) or the notched styles `NOTCHED_6`, `NOTCHED_10`, `NOTCHED_12`, `NOTCHED_20`. |
| `showHealth` | the `showBossBarHealth` value in [settings.json](Settings-File), which is `false` | `true` adds the real HP to the title, for example `Raid Titan  1,500/1,500 ❤`. `false` hides it. |

A colour or overlay that does not exist is ignored: the bar keeps its default and the server log says `Invalid boss bar color`. `/boss validate` does not check these two fields, so look at the log.

`showHealth` shows the true health, also for a boss above the 1024 vanilla cap, see [Phases](Phases#health-above-1024). While a [shield](Phases#shield-phase-pylons) is up, the title also shows how many pylons are left.

[Rages](Rages-and-Enrage) can change the bar colour for as long as they last.

**Works on:** every version and loader.

**See also:** [Boss Fields](Boss-Fields), [Dialogue](Dialogue), [Settings File](Settings-File)
