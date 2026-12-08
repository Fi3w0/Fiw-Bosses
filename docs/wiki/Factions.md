A faction is a shared name that makes bosses and custom minions allies. Allies do not fight back against each other and their abilities cannot hurt each other. Use it for a boss with its own army, or two bosses that should fight on the same side.

> [!TIP]
> For a boss with an army you usually need no faction at all: a boss and the minions it summons are already one group. Use a faction when you want **two different bosses**, or minions from different files, to stand together.

## Quick example

Set the same `faction` on every boss or minion that should be friends. Nothing else is needed:

```json
{
  "id": "bone_lord",
  "displayName": "&7Bone Lord",
  "faction": "undead",
  "phases": [ {} ]
}
```

All the options spelled out, with their default values:

```json
{
  "id": "bone_lord",
  "displayName": "&7Bone Lord",
  "faction": "undead",
  "damageFactionAllies": false,
  "targetFactionAllies": false,
  "damageOwnGroup": false,
  "phases": [ {} ]
}
```

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `faction` | none | The faction id. Bosses and custom minions that share the same non-empty id are allies. Empty or missing means no faction. |
| `damageFactionAllies` | `false` | `true` lets this entity's attacks and abilities damage allies of its faction. |
| `targetFactionAllies` | `false` | `true` lets this entity's AI target and retaliate against allies of its faction. |
| `damageOwnGroup` | `false` | `true` lets this entity damage its own group: for a boss, the minions it summoned. For a minion, its owner boss and its sibling minions. |

All three flags go in the boss file, or in a minion file (see [Minions](Minions)). They are read from the **attacker**: a boss with `damageFactionAllies: true` can hurt its allies even if those allies keep the default `false`.

### What each flag does

| Flag | Turn it on to get |
|------|-------------------|
| `damageFactionAllies` | A boss whose area attacks also hurt its allies. Good for a reckless boss that does not care who is in the way. |
| `targetFactionAllies` | A boss that can pick allies as targets or hit back at them. Good for a civil war between two bosses of the same faction. |
| `damageOwnGroup` | Friendly fire inside the boss and its own summoned minions. Good when minions are meant to be expendable. |

## How it works

- A boss and the minions it summoned are always one group, even with no faction. Set `damageOwnGroup: true` to allow friendly fire inside the group.
- Two bosses **without** a faction can hurt each other. Rival boss fights work with no setup.
- Factions only link FIW bosses and custom minions. A minion with a vanilla `baseEntity` cannot read faction settings and only gets the owner-group protection.
- Allies never choose each other as a retaliation target unless `targetFactionAllies` is `true`.
- Ability damage follows the same rules: an area ability skips allies unless the flags allow hitting them.

## Examples

**Two bosses, one side.** See the longer version below.

**Boss with a ruthless area attack.** Its slam also hurts its own minions.

```json
{
  "id": "reckless_giant",
  "displayName": "&6Reckless Giant",
  "damageOwnGroup": true,
  "phases": [
    {
      "abilities": [ { "type": "aoe_smash", "cooldownTicks": 80 } ],
      "minions": [ { "minionId": "goblin", "count": 3 } ]
    }
  ]
}
```

**Civil war.** Two bosses in the same faction that can still fight each other.

```json
{ "id": "rebel_a", "faction": "empire", "targetFactionAllies": true, "damageFactionAllies": true, "phases": [ {} ] }
```

**Rival bosses.** Give two bosses no faction at all, or different ones, and they can hurt each other with no setup.

## Two bosses, one side

```json
{
  "id": "ember_knight",
  "displayName": "&6Ember Knight",
  "faction": "ember_court",
  "phases": [ { "abilities": [ { "type": "melee_slash", "params": { "damage": 8 } } ] } ]
}
```

A second boss file with `"faction": "ember_court"` will not be hurt by the Ember Knight's slash. Change the second boss's faction (or leave it out) and the two can hurt each other.

> [!WARNING]
> The flags are read from the **attacker**. Setting `damageFactionAllies: true` on a boss lets *it* hurt its allies, not the other way round. Set the flag on every boss that should have friendly fire.

---

**Works on:** every version and loader. **See also:** [Boss Fields](Boss-Fields) · [Minions](Minions) · [Damage Protection](Damage-Protection)
