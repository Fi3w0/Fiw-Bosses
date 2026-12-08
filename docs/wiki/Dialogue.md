Dialogue lets a boss talk. Before the fight it can wait, passive, until a player right-clicks it and then deliver a speech. When it is about to die it can say its last words first. Both are optional and independent.

> [!TIP]
> Put the boss's name in every line, as in the examples: dialogue lines go out as plain chat and the mod does not add a speaker name.

## Quick example

A boss that waits for a right-click, speaks, fights, and says a last line before dying:

```json
{
  "id": "hermit",
  "displayName": "&7Hermit",
  "preFightDialogue": [ "&7[Hermit] &fWho disturbs my rest?" ],
  "preDeathDialogue": [ "&7[Hermit] &fAt last, peace." ],
  "phases": [ {} ]
}
```

## Pre-fight dialogue

```json
{
  "id": "ancient_king",
  "displayName": "&6&lAncient King",
  "preFightDialogue": [
    "&6[Ancient King] &fYou dare challenge me?",
    "&6[Ancient King] &ePrepare yourself, mortal.",
    "&6[Ancient King] &cDIE!"
  ],
  "dialogueLineDelay": 60,
  "phases": [ {} ]
}
```

| Setting | Default | What it does |
|---------|---------|--------------|
| `preFightDialogue` | empty | The lines, in order. Empty means the boss starts the fight the moment it spawns. Non-empty means it waits for a right-click. |
| `dialogueLineDelay` | `60` | Ticks between lines. `60` is 3 s, `20` is 1 s. |

How it plays:

1. The boss spawns **passive and immortal**. It stands still, has no boss bar and attacks nobody.
2. A player right-clicks it. The first line is sent at once, then one more every `dialogueLineDelay` ticks.
3. One more delay after the last line, the fight starts: the boss bar appears, the first phase begins and the boss goes after players.

While the lines play the boss is still immortal and passive. Only an admin kill (`/kill`, `/boss kill`) can remove it.

Lines go to every player within 80 blocks, as plain chat text. The boss's name is **not** added, so put it in the line if you want it (as above). `&` colour codes work, see [Text and Boss Bar](Text-and-Boss-Bar).

If the server restarts while a boss is waiting or in the middle of its speech, it goes back to waiting for a right-click. A boss that is still waiting does not idle-despawn, see [Idle](Idle).

### Writing good lines

- Keep each line short: a long line is hard to read before the next one arrives.
- With the default `dialogueLineDelay` of `60`, every line stays on screen for 3 s. Use `80` to `100` for longer lines.
- The last line is the best place for the threat that starts the fight. The boss attacks one delay after it.
- Use colour to separate voices: `&6` for the boss, `&7` for narration.

## Pre-death dialogue

```json
{
  "id": "ancient_king_last_words",
  "displayName": "&6&lAncient King",
  "preDeathDialogue": [
    "&7[Ancient King] ...impossible.",
    "&8[Ancient King] I will... return..."
  ],
  "preDeathDialogueDelay": 40,
  "phases": [ {} ]
}
```

| Setting | Default | What it does |
|---------|---------|--------------|
| `preDeathDialogue` | empty | The lines. Empty means the boss simply dies when its health runs out. |
| `preDeathDialogueDelay` | `40` | Ticks between lines. `40` is 2 s. |

How it plays:

1. A hit that would kill the boss is stopped instead: the boss is left at 1 HP, becomes invulnerable and stops attacking and targeting.
2. The first line is sent at once, then one every `preDeathDialogueDelay` ticks.
3. One more delay after the last line, the boss dies. Its loot and rewards are handed out then, and the player whose hit started the sequence counts as the killer.

It happens once per boss. A hit from an admin kill (`/kill`, `/boss kill`) skips the speech. If the server restarts during the speech the boss comes back active at 1 HP and the next hit kills it. Lines go to players within 80 blocks.

## Examples

**One line intro.** The shortest useful speech.

```json
{ "preFightDialogue": [ "&c[Warden] &fLeave." ] }
```

**Slow, dramatic intro.** Longer delay, one line at a time.

```json
{
  "preFightDialogue": [
    "&8[Lich] &7A thousand years I slept...",
    "&8[Lich] &7And you wake me for this?",
    "&4[Lich] &cThen join the dead."
  ],
  "dialogueLineDelay": 100
}
```

**Boss that taunts in defeat.** Short lines, quick delay.

```json
{
  "preDeathDialogue": [ "&6[Pirate] &fArgh!", "&6[Pirate] &fThe sea... takes me." ],
  "preDeathDialogueDelay": 30
}
```

**Both together.** The first example on this page, a hermit with both.

> [!WARNING]
> A boss with `preFightDialogue` is passive, immortal and silent until someone right-clicks it. If you test damage or abilities on it and "nothing works", this is why, see [Troubleshooting](Troubleshooting#the-boss-stands-still-or-is-stuck).

---

**Works on:** every version and loader. **See also:** [Boss Fields](Boss-Fields) · [Text and Boss Bar](Text-and-Boss-Bar) · [Idle](Idle) · [Phases](Phases)
