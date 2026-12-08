FIW Bosses turns JSON files into custom boss fights. You write a boss file, reload, and the boss can be spawned straight away, with phases, abilities, minions, loot, dialogue and more, and no coding.

It is a framework, not one fixed boss: everything below is configured from files in `config/fiw_bosses/`.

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

[Fiw Custom Items](https://modrinth.com/mod/fiw-custom-items) is optional. When it is installed, equipment and loot can use its items by `toolId`. Without it, those entries are skipped.

## Quick start

1. **Make a boss file.** Save a `.json` file in `config/fiw_bosses/bosses/`. [Your First Boss](Your-First-Boss) has one you can copy.
2. **Reload.** Run `/boss reload` in game or from the console. No restart needed.
3. **Validate.** Run `/boss validate`. It lists every typo, unknown ability and broken reference with the file and field. Fix them and reload again.
4. **Spawn.** Run `/boss spawn <id>`, using the `id` from your file.
5. **Tune.** Fight it, then change health, damage, cooldowns and phases. Reload and spawn a new one to see the change (a boss that is already alive keeps its old settings, see [Config Files](Config-Files#what-reload-changes)).

## Where to go next

**Start**
- [Your First Boss](Your-First-Boss): the smallest working file, line by line.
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

**Works on:** every version and loader in the table above.

**See also:** [Your First Boss](Your-First-Boss), [Commands](Commands), [Troubleshooting](Troubleshooting)
