<!-- role: Summons | summary: Kills its own minions to heal, and the dying minions blast nearby players. -->
![role: Summons](https://img.shields.io/badge/role-Summons-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **pulls the life out of its own minions**. Each minion it sacrifices vanishes in a soul burst, heals the boss, and damages players standing close to where the minion was. It works well next to a summon ability, so killing the minions slowly becomes a bad idea.

<!-- diagram: self label="sacrifice" -->
![Hit area](images/sacrifice_minion-area.svg)

> [!TIP]
> **How players beat it:** kill the minions fast, or stay away from them, so there is nothing to sacrifice. Do not stand next to a minion when the boss is hurt.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `searchRadius` | `32.0` | 20 to 48 | Only minions within this many blocks of the boss can be sacrificed. |
| `count` | `1` | 1 to 3 | Minions sacrificed per use. It takes the nearest ones first. At least 1. |
| `healAmount` | `30.0` | 10 to 60 | Health the boss gets for each minion sacrificed. It cannot go above max health. At least 0. |
| `damage` | `8.0` | 4 to 16 | Magic damage to players near each sacrificed minion. Ability multipliers apply. `0` or less means no damage. |
| `explosionRadius` | `4.0` | 2.5 to 6 | Radius of the blast around each minion, in blocks. `0` or less means no damage. |
| `belowPercent` | `1.0` | 0.3 to 1.0 | Only works while the boss health fraction is at or below this. `1.0` is always, `0.5` is at half health or lower. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when it fires. `&` colour codes work. |

## Examples

**Default, with a taunt.** Works at any health.

```json
{ "type": "sacrifice_minion", "cooldownTicks": 200, "params": { "taunt": "&5Your life, for mine." } }
```

**Small bite** for an early phase: only when hurt, small heal.

```json
{
  "type": "sacrifice_minion",
  "cooldownTicks": 300,
  "params": { "belowPercent": 0.6, "healAmount": 15, "damage": 5, "explosionRadius": 3 }
}
```

**Feast** for the last phase: eats several minions with big blasts.

```json
{
  "type": "sacrifice_minion",
  "cooldownTicks": 160,
  "params": { "count": 3, "healAmount": 45, "damage": 12, "explosionRadius": 5, "belowPercent": 0.4 }
}
```

## Details

- **Who is hit:** survival and adventure players near each sacrificed minion. Friendly-fire settings do not apply.
- **Starts when:** the boss is at or below `belowPercent` health and has at least one of its minions within `searchRadius`. It does not need a target. It is instant, so the boss keeps moving and fighting.
- **Which minions:** any minion the boss owns, whichever ability or phase made them. That includes the clones made by [shadow_clone](shadow_clone). Minions in unloaded chunks are not found.
- **The blast:** it is a sphere around each sacrificed minion. Players it hits are pushed away (0.8 horizontal, 0.25 up).
- **No loot:** the minion is removed, not killed, so it drops nothing and gives no kill credit.
- **Cooldown:** starts right after the cast.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Minions](Minions) · [shadow_clone](shadow_clone)
