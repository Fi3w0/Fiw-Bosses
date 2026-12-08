Raid rewards turn a boss into an MMO style raid. Everyone who really fought it rolls the loot table on their own and receives the items straight in their inventory. No one fights over a ground pile and no one player takes everything. You can also run commands for the killer, the top damage dealer and every participant.

Add a `rewards` block to the boss file. Without it the boss keeps the classic behaviour: its [loot](Loot) drops once on the ground.

> [!TIP]
> Quickest start: add `"rewards": { "lootMode": "per_player" }` and leave everything else out. Every player who did at least 5 percent of the boss's health gets their own roll of the `loot` list.

## Quick example

A raid boss. Each fighter rolls diamonds, the top 3 can win golden apples, one lucky player gets the unique sword, and the top dealer gets a nether star. Everyone is locked out for 24 hours.

```json
{
  "rewards": {
    "lootMode": "per_player",
    "minDamagePercent": 2.0,
    "damageLuck": 0.5,
    "maxChance": 0.9,
    "commands": ["say {killer} slew {boss} with {participants} raiders!"],
    "participantCommands": ["xp add {player} 30 levels"],
    "mvpCommands": ["give {player} minecraft:nether_star 1"],
    "lockoutHours": 24,
    "lockoutPerVariant": false,
    "lockoutMessage": "&7You looted {boss}&7 recently. No rewards for another {time}."
  },
  "loot": [
    { "item": "minecraft:diamond", "minCount": 4, "maxCount": 12, "chance": 1.0 },
    { "item": "minecraft:enchanted_golden_apple", "chance": 0.5, "topRanks": 3, "damageLuck": 1.0 },
    { "toolId": "void_reaver", "unique": true, "chance": 1.0, "damageLuck": 0.7 }
  ]
}
```

A complete boss is in [`examples/raid/raid_titan.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/raid/raid_titan.json).

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `lootMode` | `"shared"` | `"shared"` is the classic single ground drop. `"per_player"` gives every eligible player their own roll. Any other text counts as `"shared"`. |
| `minDamagePercent` | `5.0` | A player must deal at least this percent of the boss's max health to be eligible for per-player loot and for participant and MVP commands. `0` lets everyone who is in the fight record qualify, even with no damage. A negative value counts as `0`. |
| `damageLuck` | `0.0` | `0` gives everyone the same odds. `1` scales odds fully with contribution: twice the average damage means twice the chance. Between `0` and `1` blends both. Values outside are clamped. |
| `maxChance` | `1.0` | Ceiling for luck-boosted chances. It never lowers an entry's own `chance`. |
| `commands` | `[]` | Run once when the boss dies. |
| `participantCommands` | `[]` | Run once for each eligible player. |
| `mvpCommands` | `[]` | Run once for the top damage dealer. |
| `lockoutHours` | `0` | After a player earns rewards from this boss, they get no per-player loot and no participant or MVP commands from it for this many hours (real time). `0` turns it off. A fraction such as `0.5` is allowed. |
| `lockoutPerVariant` | `false` | `false`: one lockout for the boss, shared by all its variants. `true`: each variant has its own. |
| `lockoutMessage` | `&7You looted {boss}&7 recently. No rewards for another {time}.` | Sent to a locked-out player. Placeholders: `{boss}`, `{time}` (such as `1h 05m` or `12m 30s`). Empty means no message. |

### minDamagePercent

The bar to count as a real fighter. At `5.0`, a 1000 HP boss needs 50 damage from you. Raise it to `10` or more to stop players who tag along for one hit. Set `0` for small bosses where everyone in the fight record should be paid.

### damageLuck and maxChance

With `damageLuck` `0` every eligible player has the same odds, which is friendly to support players. With `1` odds follow damage: someone who dealt twice the average gets twice the `chance`. Values like `0.5` blend the two. `maxChance` stops the boost from reaching 100 percent. Example: an entry with `chance` `0.3`, `damageLuck` `1` and `maxChance` `0.9` can give the top dealer up to 90 percent, never more.

### lockoutHours

Use it to make the boss a daily or weekly event: `24` for daily, `168` for weekly. It counts real time and uses the player's id, so a rename does not reset it.

The three command lists use the placeholders below. The `minDamagePercent` check uses the boss's final health, after its variant and affixes.

## Examples

**Everyone gets a roll.** The simplest raid setup. Every fighter gets their own roll for each entry.

```json
{
  "rewards": { "lootMode": "per_player" },
  "loot": [ { "item": "minecraft:diamond", "minCount": 2, "maxCount": 6 } ]
}
```

**Reward effort.** Higher damage means better odds, and the top 3 get a bonus drop. A player must deal 10 percent to qualify.

```json
{
  "rewards": { "lootMode": "per_player", "minDamagePercent": 10.0, "damageLuck": 0.7, "maxChance": 0.95 },
  "loot": [
    { "item": "minecraft:diamond", "minCount": 3, "maxCount": 8 },
    { "item": "minecraft:enchanted_golden_apple", "chance": 0.4, "topRanks": 3 }
  ]
}
```

**Weekly boss with a lockout.** The loot is per player, and a player who got rewards cannot get more for a week. The locked-out message tells them how long is left.

```json
{
  "rewards": {
    "lootMode": "per_player",
    "lockoutHours": 168,
    "lockoutMessage": "&7You already looted {boss}&7. Come back in {time}."
  },
  "loot": [ { "item": "minecraft:netherite_ingot", "chance": 0.5 } ]
}
```

**Hard variant with its own lockout.** Normal and hard are separate runs, so a player can loot each once a day. The hard variant also pays commands for the MVP.

```json
{
  "rewards": {
    "lootMode": "per_player",
    "lockoutHours": 24,
    "lockoutPerVariant": true,
    "participantCommands": ["xp add {player} 10 levels"],
    "mvpCommands": ["say {mvp} led the raid on {boss} with {percent}% of the damage!"]
  },
  "variants": {
    "hard": { "healthMultiplier": 2.0, "lootMultiplier": 2.0 }
  },
  "loot": [ { "item": "minecraft:diamond", "minCount": 4, "maxCount": 10 } ]
}
```

## Who is eligible

A player is eligible when all of these are true at the moment the boss dies:

1. They dealt at least `minDamagePercent` of the boss's max health. Standing nearby earns nothing. Only damage from players counts, including their arrows and other projectiles, not pets or minions.
2. They are online. A player who logged out forfeits their roll.
3. They are not locked out (see Lockouts).

Eligible players are ranked by damage. Rank 1 is the MVP.

## How the rolls work

- A normal entry rolls **independently for each eligible player**, so two players can both get diamonds.
- A player's chance is the entry's `chance` multiplied by `(1 - luck) + luck * relative`, where `relative` is their share of the damage times the number of players in the roll. The result is capped at the larger of the entry's own `chance` and `maxChance`.
- A `unique` entry rolls its `chance` **once**. On success exactly one eligible player receives it, picked by weight: equal weights at `damageLuck` `0`, weights by damage share at `1`. There is never a second copy. This suits one-of-a-kind [Fiw Custom Items](Fiw-Custom-Items) weapons. If the item cannot be created (for example the mod is missing) the roll is simply lost.
- `topRanks` limits an entry's candidates to the top N damage dealers.
- Items go into the inventory. Anything that does not fit drops at the player's feet and only that player can pick it up. Each player gets a chat line listing what they got.
- Amounts follow the [Loot](Loot) rules. Variant and affix `lootMultiplier` values apply.

## Reward commands

Commands run as the server, with their output hidden. A leading `/` is allowed and ignored. A command that uses a placeholder that has no value is skipped, so a broken command never runs.

| Placeholder | Where | Value |
|-------------|-------|-------|
| `{boss}` | all | The boss id (not the display name). |
| `{killer}` | all | Name of the player who landed the killing blow, or a projectile owner. Empty (command skipped) when the boss died to something else, such as lava. |
| `{mvp}` | all | Name of the top eligible damage dealer. Empty when nobody is eligible. |
| `{x}` `{y}` `{z}` | all | The boss's block position when it died. |
| `{participants}` | all | Number of eligible players after the offline and lockout filters. |
| `{player}` | per player and MVP | The player's name. |
| `{damage}` | per player and MVP | Their damage dealt, rounded, in boss health points. |
| `{percent}` | per player and MVP | Their share of all player damage, rounded to a whole percent. |
| `{rank}` | per player and MVP | `1` for the top dealer, then `2`, `3` and so on. |

`commands` run first, then for each player in rank order the participant commands, with the MVP commands after the first player's.

## Lockouts

With `lockoutHours` above `0`, every eligible player who is not already locked gets locked for that many hours as soon as the boss dies. A player who is still locked is removed from the roll: no loot, no commands, and they are not counted in `{participants}`. They still appear in the [Fight Summary](Fight-Summary) and are told how long is left.

Lockouts are saved in `config/fiw_bosses/data/lockouts.json` and survive restarts.

> [!WARNING]
> A lockout cannot stop the classic ground drop, since anyone can pick that up. Always use `"lootMode": "per_player"` together with `lockoutHours`.

## Cases that earn nothing

- `/boss kill` and `/boss kill all` grant no rewards, commands, summary, kill record or webhook. In shared mode the ground drop still happens.
- If the boss heals back to full on its own (the `heal` idle action), the damage record is cleared. A boss reset by the [arena leash](Arena-Leash) or by the stuck `reset` action also clears it. The stuck `heal` action does not.
- Rewards pay out exactly once per boss.
- In `per_player` mode, if no player is eligible, nothing drops at all.
- Minions never run any of this.

The damage record is saved with the boss, so rewards survive a restart in the middle of a fight.

> [!NOTE]
> Reward commands run as the server and skip silently when a placeholder is empty. Test them on a throwaway boss, since a command with a typo shows no error in game.

---

**Works on:** every version and loader. **See also:** [Loot](Loot) · [Fight Summary](Fight-Summary) · [Kill Records](Kill-Records) · [Variants](Variants)
