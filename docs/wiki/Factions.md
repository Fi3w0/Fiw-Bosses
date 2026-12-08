A faction is a shared name that makes bosses and custom minions allies. Allies do not fight back against each other and their abilities cannot hurt each other. Use it for a boss with its own army, or two bosses that should fight on the same side.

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

## How it works

- A boss and the minions it summoned are always one group, even with no faction. Set `damageOwnGroup: true` to allow friendly fire inside the group.
- Two bosses **without** a faction can hurt each other. Rival boss fights work with no setup.
- Factions only link FIW bosses and custom minions. A minion with a vanilla `baseEntity` cannot read faction settings and only gets the owner-group protection.
- Allies never choose each other as a retaliation target unless `targetFactionAllies` is `true`.
- Ability damage follows the same rules: an area ability skips allies unless the flags allow hitting them.

## Example: two bosses, one side

```json
{
  "id": "ember_knight",
  "displayName": "&6Ember Knight",
  "faction": "ember_court",
  "phases": [ { "abilities": [ { "type": "melee_slash", "params": { "damage": 8 } } ] } ]
}
```

A second boss file with `"faction": "ember_court"` will not be hurt by the Ember Knight's slash. Change the second boss's faction (or leave it out) and the two can hurt each other.

**Works on:** every version and loader.

**See also:** [Boss Fields](Boss-Fields), [Minions](Minions), [Damage Protection](Damage-Protection)
