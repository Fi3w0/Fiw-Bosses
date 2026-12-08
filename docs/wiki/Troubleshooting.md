The common problems, with the quickest way to find the cause. Start with `/boss validate`: most mistakes show up there with the file and field. The server log (`logs/latest.log`) has the same list, with the prefix `Config:`.

## The boss will not spawn

| What you see | Cause and fix |
|--------------|---------------|
| `Unknown boss: x` | The id is wrong or the file did not load. Run `/boss list`. Use the `id` written inside the file, not the file name. Ids are case sensitive. |
| The boss is missing from `/boss list` | The file is not being read. It must end in `.json` (not `.json.txt`), sit directly in `config/fiw_bosses/bosses/` (subfolders are ignored) and you must have run `/boss reload` after adding it. |
| The boss is missing and `/boss validate` shows a red line | The file is invalid JSON (a missing comma, a trailing comma, a comment, a missing quote) or has no `id`. An error means the whole file is skipped. |
| `Not enough room for boss 'x' here` | The hitbox does not fit. The boss is lifted up to 3 blocks to find space. Spawn in an open area, or lower `scale`. Renderers like `minecraft:iron_golem` or `minecraft:warden` are bigger than a player, see [Looks](Looks#size-and-hitbox). |
| It spawns from a summon item or altar but not as expected | Check [Spawn Limits](Spawn-Limits). A boss that died without being tracked can keep blocking: run `/boss limits <id>` and then `/boss limits <id> reset`. |
| It spawned, then vanished after a restart | Its file was deleted, renamed or its `id` changed. The mod logs `Boss definition '<id>' not found, entity will be removed` and removes it when it loads. |
| It vanishes when you walk away | `idleTimeout` is set with `"idleAction": "despawn"`, see [Idle](Idle). |

## A change does nothing after reload

Bosses that are already alive keep the settings they spawned with. `/boss reload` only affects new spawns. Kill the old one (`/boss kill <id>`) and spawn a fresh one. Details on [Config Files](Config-Files#what-reload-changes).

Other causes:

- The reload printed `N config problem(s) found`. A file with an error is dropped, so the boss runs on nothing new or cannot spawn. Run `/boss validate`.
- You edited a different copy of the file (another server folder, or a backup).
- A skin change needs the reload **and** a newly spawned boss.
- You changed `settings.json` values the boss does not use: boss fields live in the boss file, server wide values in [Settings File](Settings-File).

## An ability never fires

Work down this list.

1. **The type is misspelled.** An unknown type is skipped without stopping the boss. `/boss validate` prints `unknown ability 'melee_slahs'; ability skipped (did you mean 'melee_slash'?)`. The names are on the [Abilities](Abilities) page.
2. **It is in the wrong phase.** Only the abilities of the boss's current phase are active. An ability in phase 2 does nothing until HP drops to that phase's threshold (check `hpThresholdPercent`, see [Phases](Phases)). To test, use `/boss phase <targets> set 2`.
3. **The cooldown is longer than you think.** `cooldownTicks` counts every second game tick, so `600` is about 60 s, not 30 s. It starts when the ability ends, and if you leave it out it is `60` (about 6 s). Some abilities also wait before the first use (see the ability page).
4. **The target is out of range or missing.** Each ability has a "Starts when" condition, such as target within `range` blocks, or between a minimum and maximum distance. Many abilities need a target. Players in creative or spectator mode are never targeted. Test in survival.
5. **Another ability is running.** Abilities are checked in list order, and an ability that locks the boss in place (most attacks do) holds back others that also lock it. An earlier entry can interrupt a later one. Put the ability you care about first, and do not stack many abilities with the same short cooldown. Only the first 5 entries get their own priority, all later ones share the last.
6. **A health condition is not met.** Some abilities only start below a health level (for example [shield](shield) and [heal](heal)).
7. **The boss is not in the fight yet.** A boss with `preFightDialogue` is passive until someone right-clicks it, see [Dialogue](Dialogue).
8. **You are waiting for the taunt.** Taunts are chat lines, and many abilities only send one some of the time (for example 30% of hits). A missing taunt does not mean the ability did not run.

## The boss stands still or is stuck

- **No phases.** The boss gets its movement and melee from its phase. A file with `"phases": []` or no `phases` at all makes a boss that does not chase or attack. Add at least one phase, `{}` is enough. `/boss validate` warns `no phases`.
- **It is waiting for a right-click.** With `preFightDialogue` the boss starts passive and immortal, with no boss bar. Right-click it. See [Dialogue](Dialogue).
- **There is no valid target.** It only targets survival and adventure players within about 64 blocks. Creative and spectator players are ignored.
- **A movement mode is holding it.** `guard_point` stays near the spot where it first found a target and gives up if you go far away. `hover` floats. `sniper` keeps its distance. See [Movement](Movement).
- **Water.** By default a boss will not path into water and waits on the shore. Add `"fluid": { "canSwim": true }`, see [Water and Lava](Water-and-Lava).
- **It is a minion with `static` movement.** That holds position by design.
- **It is wedged in terrain or held in place by a player.** Turn on stuck detection in [Anti-Cheese](Anti-Cheese) and an [Arena Leash](Arena-Leash).
- **The boss is huge.** A boss with a large `scale` cannot path through narrow gaps. Test it in an open arena.

## The boss takes no damage

- It is passive: `preFightDialogue` not yet triggered, or the pre-death lines are playing. Both make it immortal.
- A phase with a `shield` makes it immune until its pylons are destroyed, see [Phases](Phases#shield-phase-pylons).
- `protection` is set to `0` for that weapon or damage type, see [Damage Protection](Damage-Protection).
- It is in the same faction as the attacker, see [Factions](Factions).

## No loot

- **No `loot` array**, or every entry has a low `chance`. An entry with neither `item` nor `toolId` is skipped (validate warns).
- **Wrong item id.** `minecraft:diamond` is right. A misspelt id logs `Unknown item in loot: ...`, and an id with capitals or spaces logs `Invalid item id in loot: ...`.
- **`toolId` without Fiw Custom Items.** Those entries are skipped when the mod is missing, see [Fiw Custom Items](Fiw-Custom-Items).
- **Per player loot.** With `"rewards": { "lootMode": "per_player" }` only players who dealt enough damage (5% of the boss's health by default) get a roll, straight into their inventory instead of on the ground, and `/boss kill` pays nothing. See [Raid Rewards](Raid-Rewards).
- **Lockouts.** With `lockoutHours` set in `rewards`, a player who looted the boss recently gets nothing for that long, see [Raid Rewards](Raid-Rewards).
- **You used `/boss kill`.** It is an admin kill: shared loot still drops, but rewards, commands, the summary and kill records are skipped.

## The name shows `&` codes

Colour codes in names, messages and dialogue use `&` followed by a code, such as `&6&lGold Bold`. If you see the raw `&6`:

- The code letter is not valid. Valid codes are `0-9`, `a-f`, `k`, `l`, `m`, `n`, `o` and `r`. Anything else, including hex colours like `&#ff0000`, is shown as plain text.
- You wrote a space, for example `& 6`.
- The text is shown by a different mod or plugin that does not read FIW codes.

Also watch the order: a colour code clears styles written before it, so write `&6&l` (gold then bold), not `&l&6`. See [Text and Boss Bar](Text-and-Boss-Bar).

## The skin is Steve, or the wrong size

- `"type": "player"` asks Mojang for the skin when the server loads or reloads. It needs internet access and a real account name. A name that does not exist, or no connection, leaves the default skin. The log says `Could not find UUID for player`.
- `"type": "file"` reads `config/fiw_bosses/skins/<name>.png`. If the file is not there the log says `Skin file not found`. See [Looks](Looks#skin).
- Thin arms look wrong: for a file skin add `"slim": true`.
- A `renderEntity` replaces the skin completely.
- The mod must be on the client too.

## Minions do not appear

- `/boss validate` reports `no minion 'x' in minions/; nothing spawns` when the `minionId` does not match a file.
- The `summon_minions` ability needs a target and a free slot under `maxAlive`, see [summon_minions](summon_minions) and [Minions](Minions).

## Differences on 1.20.1

- **Item `nbt`** is applied as the raw item NBT, so use 1.20.1 syntax. On 1.20.5 and newer, the same text is converted to item components, see [Equipment](Equipment#nbt-and-custom-items).
- **No mace or spear.** Damage types `minecraft:mace_smash` and `minecraft:spear` do not exist there, see [Damage Protection](Damage-Protection#per-version-notes).
- **`wind_charge`** uses other particles and a different sound, because 1.20.1 has no Gust.
- Java 17 is enough. Everything else in a boss file works the same.

**Works on:** every version and loader, with the 1.20.1 differences above.

**See also:** [Config Files](Config-Files), [Commands](Commands), [Boss Fields](Boss-Fields), [Abilities](Abilities)
