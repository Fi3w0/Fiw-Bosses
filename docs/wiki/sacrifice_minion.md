<!-- role: Summons | summary: Kills its own minions to heal, and the dying minions blast nearby players. -->
The boss pulls the life out of its own minions. Each minion it sacrifices vanishes in a soul burst, heals the boss, and damages players standing close to where the minion was.

**How players beat it:** Kill the minions fast, or stay away from them, so there is nothing to sacrifice. Do not stand next to a minion when the boss is hurt.

| | |
|---|---|
| Hits | Survival and adventure players near each sacrificed minion. Friendly-fire settings do not apply. |
| Damage | Magic, ignores armor |
| Boss while casting | Keeps moving and fighting (it is instant) |
| Starts when | The boss is at or below `belowPercent` health and has at least one of its minions within `searchRadius`. It does not need a target. |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `searchRadius` | `32.0` | Only minions within this many blocks of the boss can be sacrificed. |
| `count` | `1` | Minions sacrificed per use. Minimum 1. It takes the nearest ones first. |
| `healAmount` | `30.0` | Health the boss gets for each minion sacrificed. It cannot go above max health. |
| `damage` | `8.0` | Magic damage to players near each sacrificed minion. Ability multipliers apply. `0` or less = no damage. |
| `explosionRadius` | `4.0` | Radius of the blast around each minion, in blocks. `0` or less = no damage. |
| `belowPercent` | `1.0` | Only works while the boss health fraction is at or below this. `1.0` = always, `0.5` = at half health or lower. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when it fires. `&` colour codes work. |

## Example

```json
{ "type": "sacrifice_minion", "cooldownTicks": 200, "params": { "count": 2, "healAmount": 40, "damage": 10, "explosionRadius": 5, "belowPercent": 0.6 } }
```

## Details

- **Which minions:** any minion the boss owns, whichever ability or phase made them. That includes the clones made by [shadow_clone](shadow_clone). Minions in unloaded chunks are not found.
- **The blast:** it is a sphere around each sacrificed minion. Players it hits are pushed away (0.8 horizontal, 0.25 up).
- **No loot:** the minion is removed, not killed, so it drops nothing and gives no kill credit.
- **Cooldown:** starts right after the cast.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Minions](Minions), [shadow_clone](shadow_clone)
