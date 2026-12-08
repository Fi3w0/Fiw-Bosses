Damage protection scales or blocks the damage a boss takes, depending on the weapon or the type of damage. Use it to tame over-tuned weapons such as the mace or spear, or custom weapons from other mods, or to give a boss immunities.

> [!TIP]
> Start with one key. If players cheese the boss with one weapon, set that weapon's item id to `0.3` and test again. Add more keys only when you see a real problem.

## Quick example

The mace is the usual culprit, so this boss takes 20% from it and is also resistant to magic:

```json
{
  "id": "mace_proof",
  "displayName": "&8Mace Proof",
  "protection": { "minecraft:mace": 0.2, "magic": 0.5 },
  "phases": [ {} ]
}
```

A fuller version with every kind of key:

```json
{
  "id": "armored_boss",
  "displayName": "&8Armored Boss",
  "protection": {
    "minecraft:mace": 0.2,
    "minecraft:mace_smash": 0.2,
    "minecraft:spear": 0.3,
    "mymod:legendary_blade": 0.5,
    "projectile": 0.8,
    "magic": 0.3,
    "fall": 0
  },
  "phases": [ {} ]
}
```

## Values

Each entry maps a key to a multiplier on the incoming damage.

| Value | Result |
|-------|--------|
| `1.0` | No change. |
| `0.3` | The boss takes 30% of that damage. |
| `0` or negative | Fully immune. The hit is cancelled: no damage, no hurt animation, no knockback. |
| `2.0` | The boss takes double damage. Values above `1.0` work as a weakness. |

## Keys

There are three kinds of key. The first that matches wins.

1. **Weapon item id.** The item behind the hit: the weapon a projectile was fired from, or else the item the attacker is holding. Examples: `minecraft:mace`, `minecraft:bow`, or any modded item id.
2. **Damage type id.** The exact damage type, such as `minecraft:mace_smash`, `minecraft:arrow`, `minecraft:sonic_boom` or `minecraft:lava`.
3. **Category.** A broad group:

| Category | Covers |
|----------|--------|
| `fire` | Fire, lava, burning. |
| `explosion` | Explosions. |
| `projectile` | Arrows, tridents, fireballs and other projectiles. |
| `magic` | Magic, potion and similar damage (the vanilla group that witches resist). |
| `lightning` | Lightning. |
| `freezing` | Powder snow freezing. |
| `drowning` | Drowning. |
| `fall` | Fall damage. |
| `melee` | A direct hit from another living thing. Checked last, after the groups above. |

Damage that matches no key is taken in full. Because the item key is checked first, a player holding a mace with `"minecraft:mace": 0.2` set deals 20% damage with every hit, including a potion thrown while the mace is still in their main hand.

## Examples

**Immune to fall damage.** Players cannot kill it by dropping it from a height. `0` means the hit is cancelled.

```json
{ "protection": { "fall": 0 } }
```

**Fire boss.** Fire and lava do nothing, explosions only a little, water and cold are normal.

```json
{ "protection": { "fire": 0, "explosion": 0.5 } }
```

**Archer killer.** Arrows and other projectiles do 20%, so players must go into melee.

```json
{ "protection": { "projectile": 0.2 } }
```

**Weak to one weapon.** A boss that takes triple damage from a trident and half from everything a player holds in melee.

```json
{ "protection": { "minecraft:trident": 3.0, "melee": 0.5 } }
```

Check order matters here: the item key matches first, so a trident hit uses `3.0`, not the `melee` value.

## Per phase

A [phase](Phases) can have its own `protection` map. It is merged over the boss's map **key by key**: a key in the phase map replaces the boss value for that key, and keys the phase does not mention keep the boss's value.

```json
{
  "id": "phase_armor_boss",
  "displayName": "&8Phase Armor Boss",
  "protection": { "projectile": 0.5 },
  "phases": [
    { "hpThresholdPercent": 1.0 },
    { "hpThresholdPercent": 0.4, "protection": { "projectile": 0.1, "melee": 0.7 } }
  ]
}
```

In the second phase, projectiles do 10% and melee 70%.

## Order of checks

When something hits the boss, these checks run in order. The first that blocks the hit ends it.

1. Admin kills (`/kill`, `/boss kill`) always work and skip everything below.
2. The boss is passive (waiting for dialogue or in its death speech), or [faction](Factions) rules block the attacker.
3. A phase [shield](Phases#shield-phase-pylons) is up.
4. **Protection** (this page).
5. Any damage reduction from abilities such as [adaptation](adaptation) and [shield](shield).

## Per-version notes

Some damage types do not exist on older Minecraft versions.

| Damage type | 26.3 | 26.1.2 | 1.21.11 | 1.21.8 | 1.21.1 | 1.20.1 |
|-------------|------|--------|---------|--------|--------|--------|
| `minecraft:mace_smash` | yes | yes | yes | yes | no | no (no mace) |
| `minecraft:spear` | yes | yes | yes | no | no | no (no spear) |

Where a damage type is missing, use the item id instead: `"minecraft:mace": 0.2` works everywhere the mace item exists. On 1.20.1, projectiles take their weapon from whatever the shooter is holding right now.

## Minions

`protection` also works on custom minions (`"baseEntity": "custom"`), at the top level of the minion file. Minions with a vanilla `baseEntity` are not affected, see [Minions](Minions).

> [!WARNING]
> `0` means full immunity, not "no protection". The hit is cancelled with no hurt animation, which looks like a bug to players. A multiplier of `1.0` is the neutral value.

---

**Works on:** every version and loader, with the damage type differences above. **See also:** [Boss Fields](Boss-Fields) · [Phases](Phases) · [Factions](Factions) · [Equipment](Equipment)
