<!-- role: Summons | summary: Spawns weak copies of the boss that follow it; killing one can curse the killer. -->
![role: Summons](https://img.shields.io/badge/role-Summons-e5534b?style=flat-square) ![damage: armor applies](https://img.shields.io/badge/damage-armor%20applies-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss **spawns a few copies of itself**. They look the same, with the same skin, equipment, size and speed, but have 1 health and hit for 1 damage by default. When a clone dies it bursts into black smoke and can give a debuff to the player who killed it.

<!-- diagram: self label="clones" -->
![Hit area](images/shadow_clone-area.svg)

> [!TIP]
> **How players beat it:** work out which one is real. At the defaults the clones die in one hit and the real boss does not. If the clones carry a debuff, be careful who lands the killing blow.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `count` | `3` | 2 to 6 | Clones per wave. More clones means more noise and more melee pressure. At least 1. |
| `health` | `1.0` | 1 to 20 | Health of each clone. `1` dies to anything. Raise it to make clones real fighters. |
| `damage` | `1.0` | 1 to 6 | Melee damage of each clone. |
| `debuff` | none | | Effect id given to the player who kills a clone, such as `minecraft:blindness`. Missing or unknown ids are ignored with no warning, so no debuff. |
| `debuffSeconds` | `5` | 3 to 10 | Length of the debuff in seconds (the number is a whole number of seconds, times 20). |
| `debuffAmplifier` | `0` | 0 to 2 | Debuff level minus 1. `0` is level I. |
| `taunt` | none | | Chat line sent as `[Boss] text` to players within 48 blocks when the clones spawn. `&` colour codes work. |

## Examples

**Default, with a taunt.** Harmless decoys.

```json
{ "type": "shadow_clone", "cooldownTicks": 300, "params": { "taunt": "&8Shadows, rise." } }
```

**Cursed decoys** for an early phase: killing one blinds you.

```json
{
  "type": "shadow_clone",
  "cooldownTicks": 360,
  "params": { "count": 2, "debuff": "minecraft:blindness", "debuffSeconds": 4 }
}
```

**Shadow army** for the last phase: many sturdy clones with a stronger curse.

```json
{
  "type": "shadow_clone",
  "cooldownTicks": 240,
  "params": {
    "count": 5, "health": 10, "damage": 4,
    "debuff": "minecraft:slowness", "debuffSeconds": 8, "debuffAmplifier": 1
  }
}
```

## Details

- **Who is hit:** the clones attack like melee minions, with the clone's own melee damage (`damage`), not ability damage. The debuff goes to a player who kills one.
- **Starts when:** the boss has a living target and no clones from the last wave are still alive. It is not a cast: the boss keeps moving and fighting.
- **Spawn:** each clone appears 1.5 to 3.5 blocks from the boss at a random angle, already targeting the boss's target.
- **Copies:** the clones copy the boss's name, size, reach, speed, equipment, skin and disguise. They follow the boss. Their armor and knockback resistance are 0.
- **They are minions:** the boss registers them like any other minion, so [sacrifice_minion](sacrifice_minion) can eat them.
- **Debuff:** only if the last thing to hit the clone was a player. A clone that is sacrificed or removed gives no debuff.
- **Cooldown:** the ability stays active as long as any clone lives. The cooldown starts when the last one dies, and a new wave only comes after that.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Minions](Minions) · [sacrifice_minion](sacrifice_minion)
