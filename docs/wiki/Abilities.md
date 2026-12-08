Abilities are the special attacks and tricks a boss uses on top of its normal melee hit. Each
[phase](Phases) has its own `abilities` list, so a boss can learn new moves as it loses health.
There are 61 abilities; each one has its own page, listed at the bottom.

## Adding an ability

Put an entry in a phase's `abilities` list:

```json
{ "type": "earthquake", "cooldownTicks": 160, "params": { "length": 20, "damage": 9 } }
```

| Key | Default | What it does |
|-----|---------|--------------|
| `type` | required | The ability id, for example `earthquake`. A typo is reported by `/boss validate` and the ability is skipped. |
| `cooldownTicks` | `60` | Wait after the ability ends before it can be used again. Counted every 2nd game tick, so `60` is about 6 s. A few abilities use it differently; their pages say so. |
| `params` | `{}` | The ability's own settings. Anything you leave out uses the default from its page. Unknown keys are ignored, so check the spelling. |

Most abilities also take a `taunt` param: a chat line sent as `[Boss] text` to players within 48
blocks, with `&` colour codes. Each page says when its taunt is sent.

## Timing

Minecraft runs mob AI every 2nd game tick, and most abilities count their time in those steps.
For every ability except [earthquake](earthquake), [doom_mark](doom_mark) and
[bone_cage](bone_cage), a value written in ticks lasts about twice as long as the number suggests:
`duration: 100` is about 10 s, and a speed in "blocks per tick" moves at half that per game tick.
Those three count real ticks (`20` = 1 s). Potion effect durations (Slowness, Glowing and so on)
are always real ticks. Each ability page gives the real time in seconds at the defaults.

## Order and priority

The order of the `abilities` list is the priority: the first entry wins when two abilities want
to start together. An ability that holds the boss still or turns it toward a target can be cut
off by an earlier one that also does. Abilities that do neither (such as [shield](shield),
[heal](heal) or [summon_minions](summon_minions)) run alongside everything else. The boss's normal
melee hit never interrupts an ability.

## Who gets hit and how hard

- Each page says whether the ability hits only players or any mob the boss may attack.
- Allies are spared by the [faction](Factions) and friendly-fire settings.
- Ability damage is multiplied by the phase's `damageMultiplier` and `abilityDamageMultiplier`,
  and by the [variant](Variants) the boss spawned as.
- Players in creative or spectator mode are skipped by most abilities.

## All abilities

<!-- index:start -->

### Melee

| Ability | What it does |
|---------|--------------|
| [melee_slash](melee_slash) | A quick sweeping slash in front of the boss that damages and shoves everything in the arc. |
| [arc_slash](arc_slash) | A telegraphed blade sweep in front of the boss that hits everything it passes. |

### Ranged

| Ability | What it does |
|---------|--------------|
| [ranged_projectile](ranged_projectile) | Charges for under a second, then fires fireballs or arrows at the target. |
| [meteor](meteor) | Rains fireballs or wither skulls from the sky onto the target's area. |
| [beam](beam) | Gathers sparks for 2 s, then fires a fixed laser that burns anyone standing in it. |
| [chain_lightning](chain_lightning) | A bolt strikes the target, then jumps between nearby players. |
| [slash_wave](slash_wave) | Fires a fast blade of energy in a straight line that you must sidestep. |
| [fire_arrow](fire_arrow) | A blazing arrow that flies through walls and explodes on the first player it meets. |
| [arrow_rain](arrow_rain) | Marks a patch of ground, then drops a volley of arrows from the sky onto it. |
| [crimson_slash](crimson_slash) | Waves of red claws race along the ground at the target, ending in a blast. |
| [orb_throw](orb_throw) | A green orb circles the boss, then is hurled at the target and explodes with knockback. |
| [tracking_orb](tracking_orb) | A purple orb circles the boss and fires straight shots at the nearest player. |
| [essence_absorption](essence_absorption) | A slow soul orb that weakens the player it hits, heals the boss, and then hunts for more. |
| [singularity_cannon](singularity_cannon) | Charges a spinning ring, then fires a fast beam that hurts and drags players. |
| [wither_crown](wither_crown) | Circles smoke and soul particles above its head, then fires wither skulls at the target one by one. |

### Area

| Ability | What it does |
|---------|--------------|
| [aoe_smash](aoe_smash) | Charges a growing ring, then slams the ground and launches everyone around the boss. |
| [slam](slam) | A vortex gathers, the boss may shadow-step next to its target, then slams the ground. |
| [shockwave](shockwave) | Slams the ground and sends several rings outward that you must jump over. |
| [sonic_boom](sonic_boom) | Warden-style charge, then a sound blast in a cone that ignores armor. |
| [particle_tornado](particle_tornado) | A particle funnel at the boss's feet that can burn, hurt and drag players in. |
| [orbital](orbital) | Glowing orbs circle the boss and hurt any player they touch. |
| [ground_spike](ground_spike) | Marks spots around the target, then stone columns burst up and launch players. |
| [lightning_radial](lightning_radial) | The boss leaps, then fires a full circle of lightning blades along the ground. |
| [moving_tornado](moving_tornado) | A tornado spawns on the target and drifts away from the boss, dragging players into it. |
| [potion_field](potion_field) | Lobs a potion that lands as a lingering field applying a status effect to players inside. |
| [rift_cleave](rift_cleave) | Marks a straight line on the ground, then tears it open for damage and knockback. |
| [fear_burst](fear_burst) | Charges a ring, then bursts to shove everyone back and apply Darkness, Weakness and Slowness. |
| [last_breath](last_breath) | A low-health channel that ends in a huge wither blast unless players hurt the boss enough to interrupt it. |
| [earthquake](earthquake) | Stomps, then a crack runs along the ground toward the target and launches players. |

### Mobility

| Ability | What it does |
|---------|--------------|
| [dodge](dodge) | When hurt, the boss may sidestep in a puff of smoke. |
| [teleport](teleport) | Blinks right behind a distant target. |
| [charge](charge) | Roars, locks onto a spot, then rams straight through everything in the way. |
| [swap](swap) | Instantly trades places with the target. |
| [phantom_dash](phantom_dash) | The boss blinks in a zigzag toward the target, hurting players where it lands. |
| [blink_strike](blink_strike) | Marks the target's spot, then teleports behind them and slashes. |
| [wind_charge](wind_charge) | Leaps at the target and slams down with a mace-style shockwave. |

### Control

| Ability | What it does |
|---------|--------------|
| [pull](pull) | A portal vortex drags every nearby player toward the boss for about 2 s. |
| [freeze](freeze) | Holds everything near the boss in a frozen state for a few seconds. |
| [ice_crystal](ice_crystal) | A snowflake of ice crystals around the boss slows everyone, and freezes those standing close. |
| [gravity_well](gravity_well) | Lifts nearby players with Levitation and pulls them in, then drops them. |
| [soul_tether](soul_tether) | Ties the nearest players to the boss with a pulling soul chain. Straying too far snaps it for damage. |
| [bone_cage](bone_cage) | Traps players in a ring of bone particles that slows them and hurts anyone who crosses the wall. |

### Defense

| Ability | What it does |
|---------|--------------|
| [shield](shield) | Below 60% health, the boss takes much less damage for a few seconds. |
| [heal](heal) | When low on health, the boss channels for about 3 s and heals itself. |
| [guardian_shield](guardian_shield) | Cyan particles circle the boss, and any player who hits it gets zapped straight back. |
| [mirror_image](mirror_image) | Turns invisible and jumps between fake image spots, then reappears with an optional blast. |
| [cleanse](cleanse) | Strips every harmful effect off the boss and blocks new ones for a few seconds. |
| [second_wind](second_wind) | One-shot auto-revive: the next killing blow is cancelled and the boss comes back at part health. |
| [adaptation](adaptation) | Passive. The boss grows resistant to the damage type that has hurt it most recently. |
| [rewind](rewind) | When badly hurt, the boss snaps back to where it stood seconds ago and recovers the health it had then. |

### Summons

| Ability | What it does |
|---------|--------------|
| [summon_minions](summon_minions) | Calls minions from the current phase's minion list around the boss. |
| [sacrifice_minion](sacrifice_minion) | Kills its own minions to heal, and the dying minions blast nearby players. |
| [shadow_clone](shadow_clone) | Spawns weak copies of the boss that follow it; killing one can curse the killer. |

### Marks

| Ability | What it does |
|---------|--------------|
| [detect_mark](detect_mark) | Picks the healthiest player, makes them glow and adds bonus damage to the boss's melee hits on them. |
| [judgment_mark](judgment_mark) | Marks every player nearby, then a few seconds later punishes those still in range and in sight. |
| [curse_bomb](curse_bomb) | Marks the nearest players with Glowing, then each mark explodes where the player is standing. |
| [doom_mark](doom_mark) | Puts a ticking ring over one player. It hurts them only if the boss can see them when it ends. |

### Special

| Ability | What it does |
|---------|--------------|
| [flames](flames) | Visual only: flame particles swirl around the boss. |
| [random_message](random_message) | Sends a random chat line from a list to nearby players. |
| [divine_execution](divine_execution) | Walks up to a player, holds them in the air for seconds, then throws them with heavy damage. |
| [domain](domain) | The boss's ultimate: seals a dark sphere around nearby players and can run its own set of attacks inside it. |

<!-- index:end -->

**Works on:** every version and loader. Small visual differences on 1.20.1 are noted on each page.

**See also:** [Phases](Phases), [Minions](Minions), [Troubleshooting](Troubleshooting)
