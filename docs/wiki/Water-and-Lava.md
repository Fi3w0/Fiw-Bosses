By default a boss acts like a vanilla land mob: it floats up to the surface, can drown, burns in lava and will not path into water. A player can cheese it from a river. The optional `fluid` block changes this for one boss.

> [!TIP]
> Most water bosses need only two lines: `"canSwim": true` so it follows you in, and `"drownImmune": true` so it does not drown. Add the rest only when you want a special behavior.

## Quick example

```json
{
  "id": "lake_lurker",
  "displayName": "&3Lake Lurker",
  "fluid": { "canSwim": true, "drownImmune": true },
  "phases": [ {} ]
}
```

It follows players into the water and never runs out of air. Everything else stays vanilla.

The same idea with every setting written out:

```json
{
  "id": "river_hunter",
  "displayName": "&3River Hunter",
  "speed": 0.3,
  "fluid": {
    "drownImmune": true,
    "fireImmune": false,
    "floats": true,
    "swimSpeed": 1.5,
    "pushedByFluids": false,
    "canSwim": true
  },
  "phases": [ {} ]
}
```

Leave the whole block out for vanilla behavior. It works on bosses and on custom minions (`"baseEntity": "custom"`), see [Minions](Minions).

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `drownImmune` | `false` | The boss never runs out of air, so it can fight underwater for ever. |
| `fireImmune` | `false` | Immune to fire, lava and burning damage. It also never shows as burning. |
| `floats` | `true` | `true`: vanilla behavior, it swims up toward the surface whenever it is not chasing. `false`: it never swims up by itself, so it sinks and waits on the bottom. Good with `drownImmune` for a boss that lives underwater. A boss with `canSwim` that is chasing a target it can see chooses its own height either way. |
| `swimSpeed` | `1.0` | Swimming speed multiplier. See below. |
| `pushedByFluids` | `true` | `false`: currents and flowing water or lava do not move it. |
| `canSwim` | `false` | `true`: the boss paths into water instead of pacing on the shore. It does not path into lava (add `fireImmune` for a lava boss). |

### Swimming

With `canSwim` on, the boss steers freely in all three directions, turns to face the way it goes and follows paths around obstacles. A boss with `speed` `0.3` and `swimSpeed` `1.0` swims like a player, about 2.2 blocks per second. Both numbers scale that: `speed` `0.36` with `swimSpeed` `1.5` is about 4 blocks per second, though a player who sprint-swims can still get away.

When the boss can see its target and its movement mode closes in, it swims straight at it, up, down or sideways, unless an ability is holding it in place. That applies to the modes `side`, `vanilla`, `berserk`, `phase_walk`, and `hit_and_run` while it is not retreating. Other [movement](Movement) modes keep their own movement in water.

Without `canSwim`, `swimSpeed` only scales the vanilla swimming push: below `1.0` it slows the sideways movement, above `1.0` it adds a small push. Vanilla mobs swim slowly, so use `canSwim` for real speed.

## Examples

**River hunter.** Chases players into rivers and swims faster than a player.

```json
{ "canSwim": true, "drownImmune": true, "swimSpeed": 1.5 }
```

**Deep-sea boss.** Waits underwater and is not moved by currents.

```json
{ "canSwim": true, "drownImmune": true, "floats": false, "pushedByFluids": false }
```

**Lava fiend.** Walks through lava without burning.

```json
{ "fireImmune": true, "pushedByFluids": false }
```

**Shore guard.** Still waits on the shore like a vanilla mob, but never runs out of air if it ends up in the water anyway.

```json
{ "drownImmune": true }
```

> [!WARNING]
> `canSwim` does not path into lava. Use `fireImmune` for a boss that should stand in it. A boss with `floats: false` sinks and waits on the bottom, so pair it with `drownImmune`.

---

**Works on:** every version and loader. **See also:** [Movement](Movement) · [Boss Fields](Boss-Fields) · [Anti-Cheese](Anti-Cheese) · [Troubleshooting](Troubleshooting)
