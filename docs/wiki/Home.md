[![CurseForge](https://img.shields.io/badge/CurseForge-download-F16436?logo=curseforge&style=flat-square)](https://www.curseforge.com/minecraft/mc-mods/fiw-bosses) ![Modrinth](https://img.shields.io/modrinth/dt/fiw-bosses?logo=modrinth&label=downloads&style=flat-square) ![version](https://img.shields.io/modrinth/v/fiw-bosses?label=latest&style=flat-square) ![loaders](https://img.shields.io/badge/loaders-Fabric%20%7C%20NeoForge%20%7C%20Forge-6e7781?style=flat-square)

FIW Bosses turns JSON files into custom boss fights. You write a boss file, reload, and the boss can be spawned straight away, with phases, abilities, minions, loot, dialogue and more, and no coding. It is a framework, not one fixed boss: a skeleton king with a shield of pylons, a river monster that chases players into the water and a silent warden that teleports behind you are all the same kind of file, built from the same pieces. Everything is configured from files in `config/fiw_bosses/`, and `/boss validate` tells you what is wrong with them.

> [!TIP]
> New here? Do [Your First Boss](Your-First-Boss). It takes about ten minutes and builds one boss from a 5 line file to a full fight.

## Pick your path

| I want to... | Go to |
|--------------|-------|
| Make my first boss | [Your First Boss](Your-First-Boss) |
| Know where every file goes and what reload does | [Config Files](Config-Files) |
| Look up a `/boss` command | [Commands](Commands) |
| Find out why something does not work | [Troubleshooting](Troubleshooting) |
| See every field of a boss file | [Boss Fields](Boss-Fields) |
| Add stages, shields and gear swaps to a fight | [Phases](Phases) and [Equipment](Equipment) |
| Give a boss attacks and tricks | [Abilities](Abilities) |
| Change how it looks, moves and sounds | [Looks](Looks), [Movement](Movement), [Text and Boss Bar](Text-and-Boss-Bar) |
| Make it talk before and after the fight | [Dialogue](Dialogue) |
| Control what it drops and who gets it | [Loot](Loot) and [Raid Rewards](Raid-Rewards) |
| Let players summon it or spawn it on a timer | [Summoning and Altars](Summoning-and-Altars) and [Schedules](Schedules) |
| Set server wide options | [Settings File](Settings-File) |

## Install

| Loader | Minecraft | Java |
|--------|-----------|------|
| Fabric | 26.3 | 25 |
| NeoForge | 26.3 | 25 |
| Fabric | 26.1.2 | 25 |
| NeoForge | 26.1.2 | 25 |
| Fabric | 1.21.11 | 21 |
| NeoForge | 1.21.11 | 21 |
| Fabric | 1.21.8 | 21 |
| NeoForge | 1.21.8 | 21 |
| Fabric | 1.21.1 | 21 |
| NeoForge | 1.21.1 | 21 |
| Fabric | 1.20.1 | 17 |
| Forge | 1.20.1 | 17 |

1. Install the loader for your Minecraft version.
2. On Fabric, also install [Fabric API](https://modrinth.com/mod/fabric-api).
3. Put the matching FIW Bosses jar in `mods/` on the server **and** on every client. The mod is needed on both sides: on Fabric, a client without it is kicked by Fabric API's registry sync when it joins.
4. Start the server once. It creates `config/fiw_bosses/` for you.

> [!NOTE]
> On a single player world you are the server and the client at once, so one copy in your own `mods/` folder is enough. On a multiplayer server, every player needs the jar too, in the same version as the server.

[Fiw Custom Items](https://modrinth.com/mod/fiw-custom-items) is optional. When it is installed, equipment and loot can use its items by `toolId`. Without it, those entries are skipped.

## Quick start

1. **Make a boss file.** Save a `.json` file in `config/fiw_bosses/bosses/`. [Your First Boss](Your-First-Boss) has one you can copy.
2. **Reload.** Run `/boss reload` in game or from the console. No restart needed.
3. **Validate.** Run `/boss validate`. It lists every typo, unknown ability and broken reference with the file and field. Fix them and reload again.
4. **Spawn.** Run `/boss spawn <id>`, using the `id` from your file.
5. **Tune.** Fight it, then change health, damage, cooldowns and phases. Reload and spawn a new one to see the change (a boss that is already alive keeps its old settings, see [Config Files](Config-Files#what-reload-changes)).

If you only want the smallest thing that works, this is a whole boss:

```json
{
  "id": "first_boss",
  "displayName": "&6&lFirst Boss",
  "phases": [ {} ]
}
```

## Where to go next

**Start**
- [Your First Boss](Your-First-Boss): one boss, built step by step, from the smallest file to a full fight.
- [Config Files](Config-Files): folders, reload and validate.
- [Commands](Commands): every `/boss` command.
- [Troubleshooting](Troubleshooting): the boss will not spawn, an ability never fires, no loot.

**Build a boss**
- [Boss Fields](Boss-Fields): every top level field in one table.
- [Phases](Phases), [Movement](Movement), [Looks](Looks), [Text and Boss Bar](Text-and-Boss-Bar), [Equipment](Equipment), [Damage Protection](Damage-Protection), [Factions](Factions), [Water and Lava](Water-and-Lava), [Minions](Minions), [Dialogue](Dialogue), [Idle](Idle).
- [Abilities](Abilities): the 50+ attacks and tricks a boss can use.

**Run the fight**
- [Loot](Loot), [Raid Rewards](Raid-Rewards), [Fight Summary](Fight-Summary), [Summoning and Altars](Summoning-and-Altars), [Spawn Limits](Spawn-Limits), [Variants](Variants), [Affixes](Affixes), [Schedules](Schedules), [Arena Leash](Arena-Leash), [Anti-Cheese](Anti-Cheese), [Rages and Enrage](Rages-and-Enrage).

**Server**
- [Settings File](Settings-File), [Discord Webhooks](Discord-Webhooks), [Kill Records](Kill-Records), [Path Finding](Path-Finding), [Fiw Custom Items](Fiw-Custom-Items), [Behavior Notes](Behavior-Notes).

Found a security problem? Use GitHub's [private reporting](https://github.com/Fi3w0/Fiw-Bosses/security/advisories/new) instead of a public issue. Other bugs go to the [issue tracker](https://github.com/Fi3w0/Fiw-Bosses/issues).

---

**Works on:** every version and loader in the table above. **See also:** [Your First Boss](Your-First-Boss) · [Commands](Commands) · [Troubleshooting](Troubleshooting)
