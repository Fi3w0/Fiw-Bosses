A phase is one stage of the fight. Each phase has its own abilities, speed, damage and look, and takes over when the boss's health falls to its threshold. Use phases to make a boss get faster, summon helpers or change weapons as it gets hurt.

<!-- diagram: hpbar thresholds=100,66,33 -->
![Phases](images/Phases-area.svg)

> [!TIP]
> The quickest way to a good fight: give the boss 3 phases at `1.0`, `0.66` and `0.33`, and let each one change **one** thing players can see, such as a new ability, more speed or a new weapon. Test each with `/boss phase <targets> set 2`.

## Quick example

Two phases. At 50% HP the boss is faster, hits harder, gains a ground smash, takes less melee damage and announces itself.

```json
{
  "id": "two_stage_boss",
  "displayName": "&6&lTwo Stage Boss",
  "health": 600,
  "phases": [
    {
      "hpThresholdPercent": 1.0,
      "abilities": [
        { "type": "melee_slash", "cooldownTicks": 40, "params": { "range": 4, "damage": 8 } }
      ]
    },
    {
      "hpThresholdPercent": 0.5,
      "speedMultiplier": 1.3,
      "damageMultiplier": 1.5,
      "abilities": [
        { "type": "melee_slash", "cooldownTicks": 30, "params": { "range": 4, "damage": 8 } },
        { "type": "aoe_smash", "cooldownTicks": 80, "params": { "radius": 5, "damage": 15 } }
      ],
      "protection": { "melee": 0.5 },
      "transitionMessage": "&c&lThe boss enters a rage!",
      "transitionSound": "minecraft:entity.wither.spawn",
      "transitionParticle": "minecraft:explosion"
    }
  ]
}
```

## How phases work

The boss starts in the first phase and moves on as it loses health. For each phase, `hpThresholdPercent` is the share of max HP at which it starts: `1.0` is 100%, `0.5` is 50%.

- **List phases from the highest threshold to the lowest.** The boss picks the last phase in the list whose threshold is at or above its current HP. A list in the wrong order gives odd results.
- **Phases only go forward.** If the boss heals back above a threshold it stays in the later phase.
- **A big hit can skip a phase.** If a hit takes the boss from 80% straight to 20%, it goes directly to the phase for 20% and the skipped phase's message and effects never play.
- **Each phase has its own ability list.** Abilities do not carry over: if you want `melee_slash` in phase 2 too, list it there as well.
- **The current phase is saved**, so it survives a server restart. An arena or stuck reset sends the boss back to the first phase, see [Arena Leash](Arena-Leash).


## Settings

| Field | Default | What it does |
|-------|---------|--------------|
| `hpThresholdPercent` | `1.0` | The phase starts when HP is at or below this fraction. `0.5` is 50%. |
| `speedMultiplier` | `1.0` | Multiplies the boss's `speed` in this phase. `1.3` is 30% faster. |
| `damageMultiplier` | `1.0` | Multiplies **all** damage the boss deals: its melee hit and its abilities. |
| `meleeDamageMultiplier` | `1.0` | Multiplies the melee hit only, on top of `damageMultiplier`. |
| `abilityDamageMultiplier` | `1.0` | Multiplies ability damage only, on top of `damageMultiplier`. |
| `abilities` | empty | Abilities active in this phase. See [Abilities](Abilities). |
| `minions` | empty | Minions the `summon_minions` ability can spawn, see below. |
| `equipment` | none | Gear for this phase, see [Equipment](Equipment#equipment-per-phase). |
| `shield` | none | Makes the boss immune until its pylons are destroyed, see [Shield phase](#shield-phase-pylons). |
| `protection` | none | Damage multipliers for this phase, merged over the boss's own `protection` key by key. See [Damage Protection](Damage-Protection). |
| `transitionMessage` | none | Chat message sent to players within 64 blocks when the phase starts. `&` colour codes work. |
| `transitionSound` | none | Sound id played from the boss at volume 2.0. An id that does not exist is ignored. |
| `transitionParticle` | none | Any non-empty text plays an explosion burst at the boss. The id itself is not read. |

### Thresholds, in numbers

`hpThresholdPercent` is a fraction of max HP, so the HP where a phase starts is `health` times the threshold.

| `health` | Threshold | Phase starts at |
|----------|-----------|-----------------|
| `300` | `0.5` | 150 HP |
| `1000` | `0.66` | 660 HP |
| `1000` | `0.33` | 330 HP |
| `60000` | `0.25` | 15,000 HP |

### Multipliers

The three multipliers stack. In a phase with `damageMultiplier` `1.5` and `meleeDamageMultiplier` `2.0`, the plain melee hit is `1.5 x 2.0 = 3x` its normal damage, while ability damage is `1.5x` (and `abilityDamageMultiplier` would multiply that further). For a gentle ramp, step `damageMultiplier` by `0.2` to `0.3` per phase. Raise `speedMultiplier` with care: a boss at the default `speed` `0.3` already walks more than twice as fast as a sprinting player (`0.13`), see [Movement](Movement#speed).

### Transition effects

`transitionMessage`, `transitionSound` and `transitionParticle` are the announcement of a new phase. Use at least a message: it tells players the fight changed. A sound such as `minecraft:entity.wither.spawn` or `minecraft:entity.ender_dragon.growl` makes it feel like an event.

The transition message, sound and particle do not play for the first phase when the boss spawns, nor when a saved boss loads back in.

`damageMultiplier` changed in version 1.3.0: it used to boost melee only and now boosts ability damage too. To keep the old behavior, rename the field to `meleeDamageMultiplier`.

### Minions in a phase

`minions` lists what `summon_minions` may spawn in this phase.

```json
{
  "hpThresholdPercent": 0.5,
  "minions": [
    { "minionId": "skeleton_guard", "count": 2, "maxAlive": 4, "spawnRadius": 5 }
  ],
  "abilities": [ { "type": "summon_minions", "cooldownTicks": 200 } ]
}
```

| Field | Default | What it does |
|-------|---------|--------------|
| `minionId` | none | The `id` of a file in `minions/`. See [Minions](Minions). |
| `entityType` | none | Older style: a plain mob id such as `minecraft:zombie`. Used only when `minionId` is empty. |
| `count` | `1` | How many to spawn each time. |
| `maxAlive` | `4` | Cap on living minions from the ability. See [summon_minions](summon_minions). |
| `spawnRadius` | `5.0` | How far from the boss they appear. |

## Examples

**Speed up at half health.** The simplest useful second phase, with no new abilities.

```json
{ "hpThresholdPercent": 0.5, "speedMultiplier": 1.25, "transitionMessage": "&cIt moves faster!" }
```

**Three stage fight.** New attack each stage, and extra damage in the last.

```json
{
  "id": "three_stage",
  "displayName": "&5Three Stage",
  "health": 900,
  "phases": [
    {
      "hpThresholdPercent": 1.0,
      "abilities": [ { "type": "melee_slash", "cooldownTicks": 40 } ]
    },
    {
      "hpThresholdPercent": 0.66,
      "abilities": [
        { "type": "melee_slash", "cooldownTicks": 40 },
        { "type": "aoe_smash", "cooldownTicks": 120 }
      ]
    },
    {
      "hpThresholdPercent": 0.33,
      "damageMultiplier": 1.4,
      "abilities": [
        { "type": "aoe_smash", "cooldownTicks": 80, "params": { "radius": 6 } }
      ]
    }
  ]
}
```

**Armor swap with a message.** A boss that puts on a helmet and shrugs off arrows in its second phase. Equipment is covered on [Equipment](Equipment#equipment-per-phase).

```json
{
  "hpThresholdPercent": 0.5,
  "equipment": { "head": { "item": "minecraft:iron_helmet" } },
  "protection": { "projectile": 0.3 },
  "transitionMessage": "&7The boss raises its guard."
}
```

**Summon a guard at 60%.** Spawns two minions each time it uses the ability.

```json
{
  "hpThresholdPercent": 0.6,
  "minions": [ { "minionId": "skeleton_guard", "count": 2, "maxAlive": 4 } ],
  "abilities": [ { "type": "summon_minions", "cooldownTicks": 200 } ]
}
```

## Shield phase (pylons)

A phase can start with a shield. The boss summons pylons in a ring around itself and takes no damage until every pylon is destroyed. The pylons are ordinary custom [minions](Minions): choose their look with `renderEntity`, give them HP and `static` movement, even abilities so they fight back. The boss bar shows how many are left.

```json
{
  "hpThresholdPercent": 0.6,
  "shield": { "minion": "rift_pylon", "count": 3, "radius": 7 },
  "abilities": []
}
```

| Field | Default | What it does |
|-------|---------|--------------|
| `minion` | none | Id of a minion file. It must use `"baseEntity": "custom"`, otherwise there is no shield and the log warns. |
| `count` | `4` | Number of pylons. At least 1. |
| `radius` | `8.0` | Distance from the boss, in blocks, in an even ring. |
| `message` | `&b{boss}&b raises a shield! Destroy the {count} pylons.` | Sent to players near the boss when the shield goes up. Empty means silent. |
| `brokenMessage` | `&b{boss}&b's shield shatters!` | Sent when the last pylon falls. |
| `blockedMessage` | `&7The shield absorbs the hit. {left} pylon(s) left.` | Sent to a player whose hit was absorbed, at most once every 2 s. |

In messages, `{boss}` is the boss name, `{count}` the pylons spawned and `{left}` the pylons still alive. The shield goes up once each time the phase (or a rage) starts. An arena reset removes the pylons and starts over. A ready made pair is [`rift_sentinel.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/anticheese/rift_sentinel.json) with [`rift_pylon.json`](https://github.com/Fi3w0/Fiw-Bosses/blob/main/examples/anticheese/minions/rift_pylon.json).

## Forcing a phase

Admins can move a live boss to another phase without changing its HP. This is useful to ease a fight players are stuck on, or to test a phase.

```text
/boss phase @e[type=fiw_bosses:boss,limit=1,sort=nearest] next
/boss phase @e[type=fiw_bosses:boss,limit=1,sort=nearest] prev
/boss phase @e[type=fiw_bosses:boss,limit=1,sort=nearest] set 2
```

Phase numbers start at 1. The normal transition plays: message, sound, particles, gear and abilities. After a forced phase, thresholds the boss has already passed will not pull it back, but crossing a new threshold further down still triggers the next phase as usual. The boss must have started its fight. See [Commands](Commands#phases-and-rages).

With [Fiw Custom Items](Fiw-Custom-Items) installed, an admin item can do the same, and item abilities can react to phase changes.

## Health above 1024

Vanilla caps the max health attribute at 1024. Bosses and custom minions ignore that cap: a boss with `"health": 60000` has 60,000 HP. Damage, healing, phase thresholds and the boss bar all use the true number, and health display mods (Jade, WTHIT, The One Probe) show `60000 / 60000` too. The global cap is not changed, only these entities report their configured health.

Minions whose `baseEntity` is a vanilla mob (such as `minecraft:zombie`) are real vanilla mobs and stay capped. A `health` above about 10,000,000 is warned about, because the value is a float and very small hits can stop registering.

> [!WARNING]
> Abilities do not carry over between phases, and a phase list in the wrong order gives odd results. If an attack "disappears" in phase 2, you forgot to list it there. If phases trigger at the wrong HP, check that thresholds go from `1.0` downwards.

---

**Works on:** every version and loader. **See also:** [Boss Fields](Boss-Fields) · [Abilities](Abilities) · [Rages and Enrage](Rages-and-Enrage) · [Minions](Minions)
