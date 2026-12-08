The idle system decides what a boss does when nobody is around. By default a boss stays for ever and never heals by itself. With idle settings it can despawn after a while, or slowly heal back to full so players cannot chip it down over several visits.

## When a boss counts as idle

A boss is idle when no player has been within 64 blocks of it for `idleTimeout` ticks. Players who are dead, in spectator mode or in creative mode do not count as nearby, so an admin standing next to the boss does not keep it awake.

The timer starts over when:

- a player comes within 64 blocks (checked once a second)
- the boss takes damage

The system only runs while the boss is in its active fight. A boss that is still waiting for its right-click ([Dialogue](Dialogue)) never idles.

## Despawn

```json
{
  "id": "wandering_boss",
  "displayName": "&7Wandering Boss",
  "idleTimeout": 6000,
  "idleAction": "despawn",
  "phases": [ {} ]
}
```

After 6000 ticks (5 minutes) with nobody near, the boss is removed without drops. Spawn it again with a command, altar or schedule. If a [spawn limit](Spawn-Limits) was tracking it, it stops counting as alive.

## Heal

```json
{
  "id": "stubborn_boss",
  "displayName": "&cStubborn Boss",
  "idleTimeout": 3600,
  "idleAction": "heal",
  "idleHealAmount": 3.0,
  "idleHealInterval": 40,
  "phases": [ {} ]
}
```

After `idleTimeout` ticks of waiting (3600 is 3 minutes), the boss restores `idleHealAmount` HP every `idleHealInterval` ticks (3 HP every 2 s here), up to full health. When it is back at full health, the fight record resets: damage dealt before does not count toward rewards. A player arriving stops the healing within a second.

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `idleTimeout` | `-1` | Ticks with nobody near before the idle action starts. `0` or any negative value turns the system off, which is the default. |
| `idleAction` | `"despawn"` | `"despawn"` removes the boss. `"heal"` heals it. Any other text does nothing, even after the timeout. |
| `idleHealAmount` | `2.0` | HP restored on each heal step. Only used by `"heal"`. |
| `idleHealInterval` | `40` | Ticks between heal steps, `40` is 2 s. Only used by `"heal"`. `1` or less heals every tick. |

All values are real game ticks, 20 per second: `600` is 30 s, `1200` is 1 minute, `6000` is 5 minutes.

Idle only looks at players. To pull back a boss that was dragged far from its arena, or got stuck, use [Arena Leash](Arena-Leash) and [Anti-Cheese](Anti-Cheese).

**Works on:** every version and loader.

**See also:** [Boss Fields](Boss-Fields), [Arena Leash](Arena-Leash), [Dialogue](Dialogue)
