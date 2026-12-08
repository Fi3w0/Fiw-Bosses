# GitHub wiki for FIW Bosses

Status: building (2026-12-08). Fi3w0 approved v2 and asked for a template that agents fill in.
Fi3w0 reviews the local preview before anything is pushed; 1.3.4 ships in about a week.

Done in this pass: `docs/wiki-guide.md` (rules + page templates), `docs/wiki/` pages written by 5
agents from the code, `scripts/wiki.py` (check, Abilities index, generated BOSS_CONFIG_DOCS.md,
`--preview DIR` HTML, `--out DIR`), wiki check in archcheck.yml, `.github/workflows/wiki.yml`.
Still to do (later steps below): ability spec + AbilitySpecTest + typo warnings, cookbook.
Not like TideWiki (Fi3w0: "needs work too"). TideWiki keeps two copies, hand-written guides plus a
preserved dump of the big doc, and nothing stops either one drifting. The 1.3.3 docs review found
exactly that drift here: wrong defaults, a missing `taunt`, half-speed ticks. The goal of this
design is to make drift fail CI.

## 1. One set of pages, no second copy

- The wiki pages live in this repo under `docs/wiki/`, one file per page and one topic per page.
  They are the only docs source.
- `BOSS_CONFIG_DOCS.md` (2,770 lines) is split into those pages once. Afterwards it is generated
  from them as a single-file bundle, for people who want one file, and is never edited.
- The workflow copies `docs/wiki/` plus a generated `_Sidebar.md` to the wiki repo.

## 2. Ability params come from one spec, checked against the code

- `core/src/main/resources/abilities.json` holds, per ability: role, one-line summary,
  counterplay, and every param (name, type, default, minimum, unit, description). Ticks are
  marked as real ticks or AI steps.
- From the spec:
  - Each ability page's param table and copy-paste snippet are generated, so they can't be wrong.
  - `/boss validate` and every reload flag unknown or misspelled params ("`windupTick`: did you
    mean `windupTicks`?"). Today params are not checked at all.
- `AbilitySpecTest` (core test, runs in CI) reads every `common-*/goal/*Goal.java`. It fails if a
  goal reads a param that is not in the spec, if a default differs, or if a spec param is never
  read. It also checks the ability list against `AbilityTypes.KNOWN`.

## 3. Pages written for what people come to do

```text
Home                       quick start: install, first boss, the 5 commands you need
Start
  Your first boss          smallest working file, reload, spawn, validate
  Commands                 every /boss command, permission level, example
  Troubleshooting          "boss doesn't spawn / doesn't move / no loot", each with the fix
Cookbook                   complete, tested boss files you copy and change
  River hunter             canSwim chaser
  Three-phase raid boss    phases, rewards, fight summary
  Altar boss               summon item, limits, variants
  World boss on a timer    schedules, broadcasts
  Minion commander         summons, pylons shield
  Underwater ambusher      floats false, doom_mark, bone_cage
Abilities
  Abilities                index grouped by role, with a "how players beat it" column
  <one page per ability>   what it does, counterplay, params (generated), snippet, pairs well with
Systems                    one page each: phases, minions, movement, looks, water and lava, loot
                           and raid rewards, summoning, schedules, limits/variants/affixes,
                           anti-cheese and leash, rages, idle, dialogue
Server                     settings.json, webhooks, kill records and lockouts, pathfinding,
                           Fiw Custom Items
```

Every page ends with a "Works on" line: all targets, or the exact version note (for example
"1.20.1: no Gust particles").

## 4. Examples that are actually run

- Each Cookbook page embeds a real file from `examples/cookbook/`.
- `ExampleConfigsTest` validates every one, and the console smoke test spawns every one on all
  12 targets.
- JSON snippets inside pages are validated by `WikiSnippetsTest`.

## 5. Checks (all in CI)

- `wiki-check`: broken links and anchors, flat page-name clashes, every ability has a page, every
  page is in the sidebar.
- Config coverage: every field the Gson config classes read (BossDefinition, PhaseDefinition,
  settings, …) appears on a page. An undocumented key fails.
- `AbilitySpecTest`, `WikiSnippetsTest`, `ExampleConfigsTest`.

## Order (each step ships on its own)

1. Ability spec + `AbilitySpecTest` + validator param warnings. Fixes real admin pain (silent typos)
   even before the wiki exists, and will surface any remaining doc/code drift.
2. Split the docs into `docs/wiki/` pages, generate ability pages and the single-file bundle.
3. Cookbook files plus the smoke-test spawns.
4. Wiki workflow and publishing.

## Fi3w0 does once

1. Create any first wiki page on GitHub (the wiki repo does not exist until then).
2. Settings > Features > Wikis: tick "Restrict editing to collaborators only".
