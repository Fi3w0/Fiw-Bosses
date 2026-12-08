Raid rewards turn a boss into an MMO style raid. Everyone who really fought it rolls the loot table on their own and receives the items straight in their inventory. No one fights over a ground pile and no one player takes everything. You can also run commands for the killer, the top damage dealer and every participant.

Add a `rewards` block to the boss file. Without it the boss keeps the classic behaviour: its [loot](Loot) drops once on the ground.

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

The three command lists use the placeholders below. The `minDamagePercent` check uses the boss's final health, after its variant and affixes.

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

Lockouts are saved in `config/fiw_bosses/data/lockouts.json` and survive restarts. A lockout cannot stop the classic ground drop, since anyone can pick that up. Use `per_player` loot together with `lockoutHours`.

## Cases that earn nothing

- `/boss kill` and `/boss kill all` grant no rewards, commands, summary, kill record or webhook. In shared mode the ground drop still happens.
- If the boss heals back to full on its own (the `heal` idle action), the damage record is cleared. A boss reset by the [arena leash](Arena-Leash) or by the stuck `reset` action also clears it. The stuck `heal` action does not.
- Rewards pay out exactly once per boss.
- In `per_player` mode, if no player is eligible, nothing drops at all.
- Minions never run any of this.

The damage record is saved with the boss, so rewards survive a restart in the middle of a fight.

**Works on:** every version and loader.

**See also:** [Loot](Loot), [Fight Summary](Fight-Summary), [Kill Records](Kill-Records), [Variants](Variants)
