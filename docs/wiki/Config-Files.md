Everything FIW Bosses reads lives in one folder, `config/fiw_bosses/`, inside the server (or your game folder on a single player world). This page explains what each file and folder is, what `/boss reload` does, and how to check your files with `/boss validate`. If you ever wonder "where does this go?" or "why did my change not show up?", the answer is on this page.

> [!TIP]
> The quickest loop is: edit the file, run `/boss validate`, run `/boss reload`, then `/boss kill <id>` and `/boss spawn <id>`. Validate changes nothing, so it is always safe to run.

## Quick example

This is what a working config folder looks like after you made one boss and one minion:

```text
config/fiw_bosses/
  settings.json
  bosses/
    first_boss.json
    titan.json
  minions/
    skeleton_guard.json
  skins/
    my_boss_skin.png
  data/
    spawns.json
    lockouts.json
    records.json
    schedules.json
```

You write `bosses/`, `minions/` and `skins/`. The mod writes `settings.json` (with defaults, then you may edit it) and everything in `data/`.

## Folders and files

| Path | What it is |
|------|------------|
| `config/fiw_bosses/bosses/` | One `.json` file per boss. See [Your First Boss](Your-First-Boss). |
| `config/fiw_bosses/minions/` | One `.json` file per custom minion. See [Minions](Minions). |
| `config/fiw_bosses/skins/` | Your own skin `.png` files for `"type": "file"` skins. See [Looks](Looks#skin). |
| `config/fiw_bosses/settings.json` | Server wide settings. Created with defaults if it is missing. See [Settings File](Settings-File). |
| `config/fiw_bosses/data/` | Files the mod writes itself. Back this folder up. |

The mod creates `bosses/`, `minions/`, `skins/` and `settings.json` the first time it starts. When it creates `bosses/` it also adds an `example_boss.json`. The [`examples/`](https://github.com/Fi3w0/Fiw-Bosses/tree/main/examples) folder in the repository has more ready made files to copy.

### Rules for boss and minion files

These rules are the cause of most "my boss does not exist" problems. Each one is silent: the mod skips the file and does not complain, until you run `/boss validate` or look at `/boss list`.


- A file must end in exactly `.json` (lowercase). Other names, such as `boss.json.txt` (a common mistake when your editor hides extensions), are ignored without any message.
- Files must sit **directly** in `bosses/` or `minions/`. Subfolders are ignored, so you cannot organise bosses into folders.
- The file name is free. The `id` inside the file is what counts. A file without an `id` is skipped. If two files share an `id`, only one of them is used.
- Files are read as UTF-8 text. They must be one JSON object (a `{ ... }` at the top level) with no comments and no trailing commas.
- `id` may only contain letters, digits and `_ . + -`, because commands read it as a single word.

### The data folder

`data/` holds state the mod saves while the server runs. Do not edit these files by hand while the server is running.

| File | Holds |
|------|-------|
| `spawns.json` | Which bosses are alive and when each boss was last summoned (used by [Spawn Limits](Spawn-Limits)). |
| `lockouts.json` | Loot lockouts (see [Raid Rewards](Raid-Rewards)). |
| `records.json` | Kill records shown by `/boss stats` (see [Kill Records](Kill-Records)). |
| `schedules.json` | When each scheduled spawn last ran (see [Schedules](Schedules)). |

Back up the whole `data/` folder together with your world. If you delete it, summon cooldowns, lockouts, kill records and schedule history start from zero.

## Examples

**Splitting a server into test and live bosses.** Subfolders are ignored, so keep unfinished bosses out of `bosses/` entirely. Keep a `drafts/` folder next to `config/` and move a file into `bosses/` when it is ready.

**A safe edit routine.** Run `/boss validate`, read every line, fix, repeat until it says `No config problems found.`, then `/boss reload`. If reload prints `N config problem(s) found`, a file was dropped. Use `/boss list` to see which boss is missing.

**Changing a boss that players are fighting right now.** Do not. The live boss keeps its old settings and a reload only affects new spawns. Edit the file, reload, and spawn a fresh boss after the fight ends. If you must update at once, `/boss kill <id>` then `/boss spawn <id>`.

**Moving to a new server.** Copy the whole `config/fiw_bosses/` folder. Include `data/` if you want summon cooldowns, lockouts and kill records to come with it, and leave it out for a clean start.

## What reload changes

`/boss reload` (permission level 3) re-reads from disk:

- every file in `bosses/` and `minions/`
- `settings.json`
- the skins of all loaded bosses and minions (files are read again, player skins are fetched again)
- the spawn schedules

It then prints how many bosses and minions loaded. If your files have problems it adds a line such as `3 config problem(s) found. Run /boss validate for details.` and any schedule warnings.

What changes right away: anything that looks up the boss file at the moment you use it. That means `/boss spawn`, summon items and altars, scheduled spawns, new minions summoned by a boss, and the boss list in the command suggestions.

What does **not** change:

- **Bosses that are already alive** keep the settings they were created with: health, phases, abilities, loot, dialogue, everything in their file. They pick up the new file the next time they load, which means after their chunk unloads and loads again, or after a server restart. To test a change at once, `/boss kill <id>` and spawn a new one.
- **A boss whose file you deleted or renamed** (or whose `id` you changed) stays alive until it next loads. Then the mod cannot find its definition, logs `Boss definition '<id>' not found, entity will be removed` and removes it. Do not rename the `id` of a boss that is alive on a live server.
- **The `data/` files** are not re-read.
- **A file that now has an error** is dropped from the loaded list: after the reload that boss cannot be spawned until you fix the file.

Reload never restarts anything and never kills a boss.

> [!WARNING]
> Do not change the `id` of a boss that is alive on a live server. When its chunk next loads the mod cannot find the definition and removes the boss.

## Validate

`/boss validate` (permission level 3) checks every file in `bosses/` and `minions/`, `settings.json` and all schedules without loading anything. Run it after every edit.

It finds:

- invalid JSON, or a file that is not an object (the file is skipped)
- misspelled keys at any depth, with a suggestion: `scael` gives `did you mean 'scale'?`
- unknown ability types, also inside a [domain](domain)'s attack list
- values outside their limits, such as a `scale` above 16, or an unknown `movement`, `pathfinding` or skin `type`
- a `minionId` or shield `minion` with no matching file in `minions/`
- a summon entry that names a variant that does not exist, and rage names used by Anti-Cheese that do not exist
- unknown stuck actions, affix problems, loot entries with no `item` or `toolId`, duplicate ids
- schedule mistakes

Each line shows the file, the field and the problem. Errors (red) mean the file is not loaded at all. Warnings (yellow) mean the file loads but that part is ignored or replaced by a default.

```text
3 config problem(s):
 bosses/titan.json → scael: unknown key; ignored (did you mean 'scale'?)
 bosses/titan.json → phases[0].abilities[0].type: unknown ability 'melee_slahs'; ability skipped (did you mean 'melee_slash'?)
 bosses/broken.json: invalid JSON: ...; file skipped
```

Chat shows at most 20 lines. If there are more, the last line says `... and N more in the server log`. The full list is always written to the server log with the prefix `Config:`, and every `/boss reload` writes the same lines to the log.

### Reading a validate line

Each line is `file → field: problem`. The field is a path: `phases[0].abilities[1].params.damage` means the second ability of the first phase, its `damage` setting. Counting starts at 0. A line ending in `; ignored` or `; skipped` tells you what the mod did about it, and `(did you mean '...'?)` is a spelling suggestion you can usually copy.

Validate cannot catch everything. It does not know whether an item or entity id exists in your modpack, or whether a numeric value makes sense for your fight. A clean validate means the files are well formed, not that the boss is balanced.

---

**Works on:** every version and loader. Folder names and commands are the same everywhere. **See also:** [Commands](Commands) · [Troubleshooting](Troubleshooting) · [Settings File](Settings-File)
