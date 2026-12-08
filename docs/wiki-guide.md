# Writing wiki pages

The wiki pages in `docs/wiki/` are the only source for the FIW Bosses docs. `scripts/wiki.py` turns
them into `BOSS_CONFIG_DOCS.md` (never edit that file) and syncs them to the GitHub wiki.
Run `python3 scripts/wiki.py --check` before committing.

## Every page

- File name = page name: `Water-and-Lava.md` shows as "Water and Lava". Ability pages are named
  after the ability id: `earthquake.md`.
- No `#` title line (the wiki shows the file name). Start with 1 to 3 plain sentences: what it is
  and when you would use it. Then `##` sections, `###` below those.
- Write for a server admin who knows Minecraft but not Java. Plain words, short sentences, no hype,
  no em dashes. Second person ("you").
- Every claim must match the code (`common-26.3` is the reference, `core/` for config parsing).
  When unsure, read the code. Never copy old doc text without checking it.
- Every setting: name, default, what it does, and its limits (minimum, maximum, what 0 or a
  negative value does).
- Times: give real seconds. Write "`100`, about 10 s", never a bare "ticks".
- Links to other pages: `[Phases](Phases)` or `[Phases](Phases#shield-phase-pylons)`, where the
  part after `#` is a heading on that page, lowercased, punctuation removed, spaces as `-`. Never
  link to `BOSS_CONFIG_DOCS.md`. Repo files: full `https://github.com/Fi3w0/Fiw-Bosses/blob/main/...`.
- Every ```` ```json ```` block must be valid JSON on its own (a whole object, no comments, no `...`).
- End with a `**Works on:**` line (every version and loader, or the exact difference) and a
  `**See also:**` line with 1 to 4 links.

## Timing rule (abilities)

Mob AI runs ability logic every 2nd game tick. So for every ability except `earthquake`,
`doom_mark` and `bone_cage`, a value counted in "ticks" (durations, windups, intervals) lasts
twice as long as the number suggests: `100` is about 10 s, and "blocks per tick" speeds move at
half that per game tick. The three listed abilities count real ticks (`20` = 1 s).
`cooldownTicks` counts every 2nd tick for every ability: `60` is about 6 s.
Potion effect durations (Slowness, Glowing, ...) and `domain`'s named `cooldown` are real ticks.

## Ability page template

The first line is a hidden comment the Abilities index is built from. Role is one of:
Melee, Ranged, Area, Mobility, Control, Defense, Summons, Marks, Special.

````markdown
<!-- role: Area | summary: Stomps, then a crack runs at the target and launches players. -->
What it does from a player's point of view, 2 to 4 sentences.

**How players beat it:** one or two sentences.

| | |
|---|---|
| Hits | Survival and adventure players (or: any mob the boss may hit). Friendly-fire settings apply. |
| Damage | Normal mob attack, armor applies (or: Magic, ignores armor) |
| Boss while casting | Stands still (or: keeps moving and fighting) |
| Starts when | Target within 20 blocks (the real start condition) |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `range` | `20` | How close the target must be to start. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the cast starts. `&` colour codes work. |

## Example

```json
{ "type": "earthquake", "cooldownTicks": 160, "params": { "length": 20, "damage": 9 } }
```

## Details

- Exact rules: timings in seconds at the defaults, hit shapes, what ends it early, edge cases.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases)
````
