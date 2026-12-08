<!-- role: Summons | summary: Spawns weak copies of the boss that follow it; killing one can curse the killer. -->
The boss spawns a few copies of itself. They look the same, with the same skin, equipment, size and speed, but have 1 health and hit for 1 damage by default. When a clone dies it bursts into black smoke and can give a debuff to the player who killed it.

**How players beat it:** Work out which one is real. At the defaults the clones die in one hit and the real boss does not. If the clones carry a debuff, be careful who lands the killing blow.

| | |
|---|---|
| Hits | The clones attack like melee minions. The debuff goes to a player who kills one. |
| Damage | Each clone's melee damage (`damage`). It is the clone's own attack, not ability damage. |
| Boss while casting | Not a cast. It keeps moving and fighting. |
| Starts when | The boss has a living target and no clones from the last wave are still alive |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `count` | `3` | Clones per wave. Minimum 1. |
| `health` | `1.0` | Health of each clone. |
| `damage` | `1.0` | Melee damage of each clone. |
| `debuff` | none | Effect id given to the player who kills a clone, such as `minecraft:blindness`. Missing or unknown ids are ignored with no warning, so no debuff. |
| `debuffSeconds` | `5` | Length of the debuff in seconds (the number is a whole number of seconds, times 20). |
| `debuffAmplifier` | `0` | Debuff level minus 1. `0` = level I. |
| `taunt` | none | Chat line sent as `[Boss] text` to players within 48 blocks when the clones spawn. `&` colour codes work. |

## Example

```json
{ "type": "shadow_clone", "cooldownTicks": 300, "params": { "count": 3, "health": 1, "damage": 2, "debuff": "minecraft:blindness", "debuffSeconds": 4, "debuffAmplifier": 0 } }
```

## Details

- **Spawn:** each clone appears 1.5 to 3.5 blocks from the boss at a random angle, already targeting the boss's target.
- **Copies:** the clones copy the boss's name, size, reach, speed, equipment, skin and disguise. They follow the boss. Their armor and knockback resistance are 0.
- **They are minions:** the boss registers them like any other minion, so [sacrifice_minion](sacrifice_minion) can eat them.
- **Debuff:** only if the last thing to hit the clone was a player. A clone that is sacrificed or removed gives no debuff.
- **Cooldown:** the ability stays active as long as any clone lives. The cooldown starts when the last one dies, and a new wave only comes after that.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Minions](Minions), [sacrifice_minion](sacrifice_minion)
