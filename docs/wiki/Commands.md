Every FIW Bosses command starts with `/boss`. You need permission level 2 (game master) to use any of them, and level 3 (admin) for `reload` and `validate`. The console and operators with a high enough level can use all of them. Boss ids and minion ids are suggested as you type. Run them in game or from the server console. If you are new, the five you will use every day are `validate`, `reload`, `spawn`, `kill` and `phase`.

> [!TIP]
> Type `/boss spawn ` and press Tab: boss ids from your files are suggested as you type, so you never have to remember them.

## Quick example

The test loop for any edit, in order:

```text
/boss validate
/boss reload
/boss kill first_boss
/boss spawn first_boss
```

`validate` finds mistakes without changing anything. `reload` reads the files again. `kill` removes the old boss, which still has the old settings, and `spawn` makes a fresh one with the new file.

## All commands

| Command | Level | What it does |
|---------|-------|--------------|
| `/boss spawn <id> [count]` | 2 | Spawn a boss where you stand. |
| `/boss spawn <id> <x> <y> <z> [count]` | 2 | Spawn at a block position. `~` works. |
| `/boss spawn <id> variant <name> [x y z]` | 2 | Spawn a difficulty variant. |
| `/boss limits <id>` | 2 | Show how many are alive and the summon cooldown. |
| `/boss limits <id> reset` | 2 | Clear that boss's summon cooldown and alive count. |
| `/boss kill <id>` | 2 | Kill every living boss with that id. |
| `/boss kill all` | 2 | Kill every living boss. |
| `/boss list` | 2 | List the loaded boss ids with HP and phase count. |
| `/boss phase <targets> next` | 2 | Move the selected bosses to the next phase. |
| `/boss phase <targets> prev` | 2 | Move them to the previous phase. |
| `/boss phase <targets> set <n>` | 2 | Jump to phase number `n` (the first phase is 1). |
| `/boss rage <targets> start <name>` | 2 | Start a named rage. |
| `/boss rage <targets> end` | 2 | End the active rage. |
| `/boss reload` | 3 | Re-read bosses, minions, settings, skins and schedules. |
| `/boss validate` | 3 | List every config problem without loading anything. |
| `/boss minion list` | 2 | List the loaded minion ids. |
| `/boss minion spawn <id> [count]` | 2 | Spawn minions where you stand. |
| `/boss minion kill <id>` | 2 | Kill every living minion with that id. |
| `/boss minion kill all` | 2 | Kill every living minion. |
| `/boss stats [id]` | 2 | Show kill records. |
| `/boss schedule list` | 2 | List the spawn schedules. |
| `/boss schedule trigger <id>` | 2 | Run a schedule now. |
| `/boss summary` | 2 | Show the global fight summary settings. |
| `/boss summary on` / `off` | 2 | Turn the fight summary on or off. |
| `/boss summary top <n>` | 2 | Set how many players the ranking lists (1 to 10). |
| `/boss summary show <section> <true/false>` | 2 | Show or hide one section. |

`<targets>` is a normal entity selector, for example `@e[type=fiw_bosses:boss,limit=1,sort=nearest]`. That one means "the single closest boss to me". Use `@e[type=fiw_bosses:boss]` for every boss, or add `,distance=..30` to only pick bosses within 30 blocks.

## Spawning

`/boss spawn` creates a boss from a loaded file. Without coordinates it appears at the position of whoever runs the command. With block coordinates it appears in the middle of that block. `count` must be at least 1; extra bosses are scattered up to 1.5 blocks around the first.

The boss needs room. If its hitbox does not fit it is lifted up to 3 blocks; if there is still no room the command fails and tells you the size it needs (`Not enough room for boss 'x' here; it needs about 1.4 x 2.7 blocks of open space`). Move to an open area or make the boss smaller with `scale` (see [Looks](Looks)).

```text
/boss spawn first_boss
/boss spawn first_boss 120 64 -35
/boss spawn first_boss ~ ~ ~ 3
/boss spawn first_boss variant hard
```

`/boss limits` and `variant` work with [Spawn Limits](Spawn-Limits) and [Variants](Variants). `limits` prints a line like `first_boss: 1/1 alive, summon cooldown 4m 10s`. `limits reset` is the fix when a boss that is no longer alive still blocks summoning.

A boss with `preFightDialogue` spawns passive and waits for a right-click, see [Dialogue](Dialogue).

## Killing and listing

`/boss kill` only finds bosses in loaded chunks, in every dimension. It marks the kill as an admin kill: no raid rewards, no reward commands, no fight summary and no kill record. Whether loot drops depends on the loot mode: the normal shared loot still drops, while per player loot (see [Raid Rewards](Raid-Rewards)) does not.

`/boss kill` removes bosses. Minions are separate, use `/boss minion kill`.

```text
/boss list
/boss kill first_boss
/boss kill all
```

## Phases and rages

These move a boss without touching its HP. Targets must be bosses whose fight has started. The command fails if the phase does not exist or is the one the boss is already in. The normal transition message, sound and equipment change play. After a forced phase, HP thresholds the boss already passed do not pull it back, while a new threshold further down still triggers as usual. See [Phases](Phases#forcing-a-phase).

`rage start` needs the name of a rage in that boss's `rages` block, see [Rages and Enrage](Rages-and-Enrage).

```text
/boss phase @e[type=fiw_bosses:boss,limit=1,sort=nearest] set 2
/boss phase @e[type=fiw_bosses:boss,limit=1,sort=nearest] next
/boss rage @e[type=fiw_bosses:boss,limit=1,sort=nearest] start fury
/boss rage @e[type=fiw_bosses:boss,limit=1,sort=nearest] end
```

## Examples

**Test phase 2 without grinding.** Spawn the boss, then jump straight to its second phase. The transition message and sound play as normal.

```text
/boss spawn first_boss
/boss phase @e[type=fiw_bosses:boss,limit=1,sort=nearest] set 2
```

**Fix a summon that is stuck.** A boss died in an odd way and the summon item says it is still alive. Look first, then clear it.

```text
/boss limits first_boss
/boss limits first_boss reset
```

**Test a rage.** The boss needs a `rages` block with a rage called `fury`, see [Rages and Enrage](Rages-and-Enrage). Start it, watch it, end it.

```text
/boss rage @e[type=fiw_bosses:boss,limit=1,sort=nearest] start fury
/boss rage @e[type=fiw_bosses:boss,limit=1,sort=nearest] end
```

**Clean up after a test session.** Remove every boss and every minion in loaded chunks.

```text
/boss kill all
/boss minion kill all
```

**Quieten the chat after a kill.** Show only the top 3 players and hide the deaths section.

```text
/boss summary top 3
/boss summary show deaths false
```

## Reload and validate

```text
/boss validate
/boss reload
```

What they check and change is on [Config Files](Config-Files#what-reload-changes). Run `validate` first: it changes nothing. Use `reload` once it is clean.

## Minions

`/boss minion spawn` creates a minion from a file in `minions/`, at the position of whoever runs the command, whether it is a custom minion or one with a vanilla base. See [Minions](Minions).

```text
/boss minion list
/boss minion spawn rift_pylon 2
/boss minion kill rift_pylon
/boss minion kill all
```

## Stats and schedules

`/boss stats` lists the kill count of every boss. `/boss stats <id>` adds the fastest kill, the highest damage in one fight and the top killers, see [Kill Records](Kill-Records).

`/boss schedule list` shows each schedule, the boss it spawns, its timing and when it next runs. `schedule trigger` spawns it now. It fails if the last boss from that schedule is still alive. See [Schedules](Schedules).

```text
/boss stats
/boss stats first_boss
/boss schedule list
/boss schedule trigger nightly_titan
```

## Fight summary

The summary is the chat message after a kill, see [Fight Summary](Fight-Summary). These commands change the global setting and save it to `settings.json`. A boss with its own `fightSummary` block overrides them. The sections are `damage`, `taken`, `deaths`, `drops`, `killer` and `duration`.

```text
/boss summary
/boss summary off
/boss summary top 5
/boss summary show deaths false
```

> [!WARNING]
> `/boss kill` is an admin kill: no raid rewards, no reward commands, no fight summary and no kill record. Do not use it to "finish" a real fight if players expect their rewards.

---

**Works on:** every version and loader. The permission levels are the same everywhere. **See also:** [Config Files](Config-Files) · [Troubleshooting](Troubleshooting) · [Phases](Phases)
