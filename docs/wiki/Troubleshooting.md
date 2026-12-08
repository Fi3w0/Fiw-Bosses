The common problems, each as a symptom, its cause and the fix. Start with `/boss validate`: most mistakes show up there with the file and field. The server log (`logs/latest.log`) has the same list, with the prefix `Config:`.

> [!TIP]
> Before anything else, run the three-step check below. It finds the cause of about nine problems out of ten.

## Quick example

You edited a boss and nothing seems to happen. Run these in order and read the answers:

```text
/boss validate
/boss list
/boss kill first_boss
/boss reload
/boss spawn first_boss
```

1. `validate` shows red or yellow lines? Fix those first. A red line means the file is not loaded at all.
2. `list` does not show your boss? The file is not being read. See "The boss will not spawn".
3. The boss shows up but behaves as before? You were looking at an old boss. The `kill` then `reload` then `spawn` order above gives you a fresh one.

## The boss will not spawn

| Symptom | Cause | Fix |
|---------|-------|-----|
| `Unknown boss: x` | The id is wrong or the file did not load. Ids are case sensitive and come from the `id` inside the file, not the file name. | Run `/boss list` and copy the id from there. |
| The boss is missing from `/boss list` | The file is not being read. It must end in `.json` (not `.json.txt`), sit directly in `config/fiw_bosses/bosses/` (subfolders are ignored), and you must have run `/boss reload` after adding it. | Rename or move the file, then `/boss reload`. |
| Missing from the list and `/boss validate` shows a red line | The file is invalid JSON (a missing comma, a trailing comma, a comment, a missing quote) or has no `id`. An error means the whole file is skipped. | Fix the line named by validate. A JSON checker in your editor shows the exact spot. |
| `Not enough room for boss 'x' here` | The hitbox does not fit. The boss is lifted up to 3 blocks to find space. Renderers like `minecraft:iron_golem` or `minecraft:warden` are bigger than a player, see [Looks](Looks#size-and-hitbox). | Spawn in an open area, or lower `scale`. |
| It spawns from a summon item or altar but not as expected | [Spawn Limits](Spawn-Limits) may be blocking it. A boss that died without being tracked can keep blocking. | `/boss limits <id>`, then `/boss limits <id> reset`. |
| It spawned, then vanished after a restart | Its file was deleted, renamed or its `id` changed. The mod logs `Boss definition '<id>' not found, entity will be removed` and removes it when it loads. | Restore the file or the old `id`. Never rename the `id` of a living boss. |
| It vanishes when you walk away | `idleTimeout` is set with `"idleAction": "despawn"`, see [Idle](Idle). | Remove `idleTimeout`, or use `"idleAction": "heal"`. |

## A change does nothing after reload

**Symptom:** you changed health, damage, a phase or a skin, reloaded, and the boss is the same.

**Cause:** bosses that are already alive keep the settings they spawned with. `/boss reload` only affects new spawns. Details on [Config Files](Config-Files#what-reload-changes).

**Fix:** `/boss kill <id>` and spawn a fresh one. If that does not help, one of these is the cause:

- The reload printed `N config problem(s) found`. A file with an error is dropped, so the boss runs on nothing new or cannot spawn. Run `/boss validate`.
- You edited a different copy of the file (another server folder, or a backup).
- A skin change needs the reload **and** a newly spawned boss.
- You changed `settings.json` values the boss does not use: boss fields live in the boss file, server wide values in [Settings File](Settings-File).

## An ability never fires

Work down this list. Each item is a cause, with its fix.

1. **The type is misspelled.** An unknown type is skipped without stopping the boss. `/boss validate` prints `unknown ability 'melee_slahs'; ability skipped (did you mean 'melee_slash'?)`. Use the exact name from the [Abilities](Abilities) page.
2. **It is in the wrong phase.** Only the abilities of the boss's current phase are active. An ability in phase 2 does nothing until HP drops to that phase's threshold (check `hpThresholdPercent`, see [Phases](Phases)). To test, use `/boss phase <targets> set 2`.
3. **The cooldown is longer than you think.** `cooldownTicks` counts every second game tick, so `600` is about 60 s, not 30 s. It starts when the ability ends, and if you leave it out it is `60` (about 6 s). Some abilities also wait before the first use (see the ability page). Lower the number to test.
4. **The target is out of range or missing.** Each ability has a "Starts when" condition, such as target within `range` blocks, or between a minimum and maximum distance. Many abilities need a target. Players in creative or spectator mode are never targeted, so test in survival.
5. **Another ability is running.** Abilities are checked in list order, and an ability that locks the boss in place (most attacks do) holds back others that also lock it. An earlier entry can interrupt a later one. Put the ability you care about first, and do not stack many abilities with the same short cooldown. Only the first 5 entries get their own priority, all later ones share the last.
6. **A health condition is not met.** Some abilities only start below a health level (for example [shield](shield) and [heal](heal)). Lower the boss's HP or raise the threshold.
7. **The boss is not in the fight yet.** A boss with `preFightDialogue` is passive until someone right-clicks it, see [Dialogue](Dialogue).
8. **You are waiting for the taunt.** Taunts are chat lines, and many abilities only send one some of the time (for example 30% of hits). A missing taunt does not mean the ability did not run. Watch the boss, not the chat.

## The boss stands still or is stuck

| Symptom | Cause | Fix |
|---------|-------|-----|
| It does not chase or attack at all | No phases. The boss gets its movement and melee from its phase. `"phases": []` or no `phases` gives a boss that stands there. `/boss validate` warns `no phases`. | Add at least one phase. `{}` is enough. |
| It stands still and has no boss bar | It is waiting for a right-click. With `preFightDialogue` the boss starts passive and immortal. | Right-click it, see [Dialogue](Dialogue). |
| It ignores you | There is no valid target. It only targets survival and adventure players within about 64 blocks. | Switch out of creative or spectator and stand closer. |
| It keeps its distance or hovers | A movement mode is holding it. `guard_point` stays near the spot where it first found a target and gives up if you go far away. `hover` floats. `sniper` keeps its distance. | Check `movement`, see [Movement](Movement). |
| It waits on the shore | By default a boss will not path into water. | Add `"fluid": { "canSwim": true }`, see [Water and Lava](Water-and-Lava). |
| A minion does not move | It is a minion with `static` movement. That holds position by design. | Use another movement mode in the minion file. |
| It is wedged in terrain or held in place by a player | Cheese or bad terrain. | Turn on stuck detection in [Anti-Cheese](Anti-Cheese) and an [Arena Leash](Arena-Leash). |
| A huge boss never reaches you | A boss with a large `scale` cannot path through narrow gaps. | Test it in an open arena. |

## The boss takes no damage

| Cause | Fix |
|-------|-----|
| It is passive: `preFightDialogue` not yet triggered, or the pre-death lines are playing. Both make it immortal. | Right-click it and wait for the speech to end. |
| A phase with a `shield` makes it immune until its pylons are destroyed, see [Phases](Phases#shield-phase-pylons). | Destroy the pylons. |
| `protection` is set to `0` for that weapon or damage type, see [Damage Protection](Damage-Protection). | Raise the value, or hit it with something else. |
| It is in the same faction as the attacker, see [Factions](Factions). | Change the faction or `damageFactionAllies`. |

## No loot

| Cause | Fix |
|-------|-----|
| No `loot` array, or every entry has a low `chance`. An entry with neither `item` nor `toolId` is skipped (validate warns). | Add entries, see [Loot](Loot). |
| Wrong item id. `minecraft:diamond` is right. A misspelt id logs `Unknown item in loot: ...`, and an id with capitals or spaces logs `Invalid item id in loot: ...`. | Use lowercase ids with a namespace. Check the log. |
| `toolId` without Fiw Custom Items. Those entries are skipped when the mod is missing. | Install the mod, see [Fiw Custom Items](Fiw-Custom-Items). |
| Per player loot. With `"rewards": { "lootMode": "per_player" }` only players who dealt enough damage (5% of the boss's health by default) get a roll, straight into their inventory instead of on the ground. | Check the damage threshold, see [Raid Rewards](Raid-Rewards). |
| Lockouts. With `lockoutHours` set in `rewards`, a player who looted the boss recently gets nothing for that long. | Wait, or lower `lockoutHours`. |
| You used `/boss kill`. It is an admin kill: shared loot still drops, but per player loot, rewards, commands, the summary and kill records are skipped. | Kill it by fighting it. |

## The name shows `&` codes

Colour codes in names, messages and dialogue use `&` followed by a code, such as `&6&lGold Bold`. If you see the raw `&6`:

- The code letter is not valid. Valid codes are `0-9`, `a-f`, `k`, `l`, `m`, `n`, `o` and `r`. Anything else, including hex colours like `&#ff0000`, is shown as plain text. Fix: use a valid code.
- You wrote a space, for example `& 6`. Fix: remove the space.
- The text is shown by a different mod or plugin that does not read FIW codes. Fix: set the text in a FIW field instead.

Also watch the order: a colour code clears styles written before it, so write `&6&l` (gold then bold), not `&l&6`. See [Text and Boss Bar](Text-and-Boss-Bar).

## The skin is Steve, or the wrong size

| Symptom | Cause | Fix |
|---------|-------|-----|
| Steve instead of the skin you asked for | `"type": "player"` asks Mojang for the skin when the server loads or reloads. It needs internet access and a real account name. The log says `Could not find UUID for player`. | Check the name and the connection, then `/boss reload` and spawn a new boss. |
| Steve with a file skin | `"type": "file"` reads `config/fiw_bosses/skins/<name>.png`. If the file is not there the log says `Skin file not found`. See [Looks](Looks#skin). | Fix the file name or move the file. |
| Thin arms look wrong | A file skin with Alex arms. | Add `"slim": true`. |
| The skin never shows | A `renderEntity` replaces the skin completely. | Remove the `renderEntity`. |
| The look or size is wrong for some players | The mod must be on the client too, in the same version. | Install the same jar on every client. |

## Minions do not appear

- **Cause:** `/boss validate` reports `no minion 'x' in minions/; nothing spawns`. The `minionId` does not match a file. **Fix:** match the minion file's `id`.
- **Cause:** the `summon_minions` ability needs a target and a free slot under `maxAlive`. **Fix:** raise `maxAlive`, or make sure a player is in range. See [summon_minions](summon_minions) and [Minions](Minions).

## Differences on 1.20.1

- **Item `nbt`** is applied as the raw item NBT, so use 1.20.1 syntax. On 1.20.5 and newer, the same text is converted to item components, see [Equipment](Equipment#nbt-and-custom-items).
- **No mace or spear.** Damage types `minecraft:mace_smash` and `minecraft:spear` do not exist there, see [Damage Protection](Damage-Protection#per-version-notes).
- **`wind_charge`** uses other particles and a different sound, because 1.20.1 has no Gust.
- Java 17 is enough. Everything else in a boss file works the same.

> [!NOTE]
> If a problem is not here, `logs/latest.log` is the next place to look. Search for `Config:` first, then for the boss id.

---

**Works on:** every version and loader, with the 1.20.1 differences above. **See also:** [Config Files](Config-Files) · [Commands](Commands) · [Boss Fields](Boss-Fields)
