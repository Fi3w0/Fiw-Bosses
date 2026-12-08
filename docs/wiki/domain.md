<!-- role: Special | summary: The boss's ultimate: seals a dark sphere around nearby players and can run its own set of attacks inside it. -->
![role: Special](https://img.shields.io/badge/role-Special-e5534b?style=flat-square) ![damage: magic](https://img.shields.io/badge/damage-magic%2C%20ignores%20armor-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The domain is the boss's ultimate. It **seals a sphere of dark particles** around the spot where the boss stands, and the players inside are trapped in it. Outsiders cannot enter, and trapped players are dragged back if they try to leave. While it lasts, the boss moves faster and can run its own list of attacks (`attacks`). When it ends, a break sound plays and the boss goes back to its normal abilities.

<!-- diagram: circle radius=15 label="domain" -->
![Hit area](images/domain-area.svg)

> [!TIP]
> **How players beat it:** kill the boss, or survive until the time runs out. Stay inside the sphere and close together, and learn the attacks in the list. Players who were outside when it started cannot come in to help.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `radius` | `15.0` | 10 to 24 | Sphere radius in blocks. Keep it well above 3. A small sphere packs players against the boss, a big one gives room to dodge the attacks. |
| `duration` | `300` | 150 to 450 | How long the domain lasts, about 30 s. Longer means more attacks from the list. `0` or less ends it after one step. |
| `domainSpeed` | `0.36` | 0.25 to 0.45 | The boss's movement speed inside the domain. A walking player is about 0.1 and a sprinting one about 0.13, so anything above 0.3 outruns players. |
| `pushDamage` | `3.0` | 2 to 8 | Magic damage to outsiders who push deep into the sphere. See Details. |
| `pullDamage` | `3.0` | 2 to 8 | Magic damage to trapped players who stray too far out. Raise it to punish trying to leave. See Details. |
| `darkness` | `true` | | Apply Darkness to trapped players for the whole domain. |
| `blindness` | `false` | | Apply Blindness to trapped players for the whole domain. Much harsher than Darkness. |
| `cooldown` | larger of the ability's `cooldownTicks` and `1800` | 1200 to 3600 | Wait before the boss can use the domain again, counted from when it ends. Real game ticks, so `1800` is 90 s. Stored on the boss, so it survives phase changes. See Details. |
| `taunt` | none | | Chat line sent as `[Boss] text` when the domain starts. `&` colour codes work. It reaches players within `radius` + 32 blocks of the sphere centre (not 48). |
| `attacks` | `[]` | 2 to 4 entries | The attacks the boss uses inside the domain. See the next section. |

## Attacks inside the domain (`attacks`)

`attacks` is a list of attack entries. Each entry runs one ability, using the same settings as when it is used in a phase. If the list is empty or missing, the boss simply keeps using its phase abilities during the domain.

If the list has any entry, the boss's other abilities are switched off for the whole domain, and only the entries in `attacks` run. Basic melee, swimming, wandering and looking around still work. When the domain ends, the phase abilities come back. They restart from a fresh state, so their cooldowns are reset.

Each entry has these fields:

| Field | Default | What it does |
|-------|---------|--------------|
| `type` | none | The ability id, such as `sonic_boom`, `shockwave` or `slash_wave`. Any ability type works. An unknown or missing type is logged as a warning and the entry never fires. |
| `params` | `{}` | The settings of that ability, exactly as in its own page. |
| `cooldown` | `40` | The pause between uses. Not a normal cooldown: see below. |
| `cooldownTicks` | `40` | Another name for `cooldown`. If both are present, `cooldown` wins. |

### A full example domain

This domain traps players for 24 s in a sphere with three attacks: a wide sonic boom, a fast slash wave and a series of shockwaves. Each attack runs on its own timer.

```json
{
  "type": "domain",
  "cooldownTicks": 600,
  "params": {
    "radius": 18,
    "duration": 240,
    "domainSpeed": 0.38,
    "pushDamage": 4.0,
    "pullDamage": 4.0,
    "darkness": true,
    "blindness": false,
    "cooldown": 2400,
    "taunt": "&5&lDOMAIN EXPANSION",
    "attacks": [
      {
        "type": "sonic_boom",
        "cooldown": 100,
        "params": { "damage": 20, "radius": 16, "coneAngle": 180, "chargeTime": 30 }
      },
      {
        "type": "slash_wave",
        "cooldown": 80,
        "params": { "damage": 12, "speed": 2.0, "range": 16 }
      },
      {
        "type": "shockwave",
        "cooldown": 120,
        "params": { "damage": 9, "waves": 3, "maxRadius": 15 }
      }
    ]
  }
}
```

With these pauses (`100`, `80` and `120`) the attacks repeat after about 20 s, 16 s and 24 s, plus their own run time. Each of them starts as soon as the domain does.

### How the attack timing works

- **First use:** each attack starts as soon as its own start rules are met, with no wait. At the start of the domain all attacks that can start do so.
- **Pause between uses:** after an attack ends, it waits `cooldown` steps, and then the attack's own cooldown, which is set to the same number, counts down again (true for almost every attack). So a `cooldown` of `N` makes a wait of about `4 x N` game ticks, or `N / 5` seconds. Use about a fifth of the seconds you want: for a pause of 10 s, write `50`. The default `40` gives about 8 s.
- **Several at once:** attacks do not block each other. Each entry runs its own timer, and two attacks can run at the same time. The movement and look locks that normally make one attack wait for another are not applied here. Attacks that stop the boss by zeroing its speed still do that while they run.
- **Speed:** the attacks are stepped on the same slow clock as the domain, so even `earthquake`, `doom_mark` and `bone_cage` (which normally count real ticks) run at half speed here, and their times are doubled.
- **When the domain ends:** any attack still running is stopped on the spot.
- **Entries must be objects:** an entry that is not a JSON object stops the domain from starting.

> [!WARNING]
> `cooldown` inside an attack entry is a fifth of seconds, not game ticks. A value of `40` is about 8 s, while a value of `40` on the domain's own `cooldown` is only 2 s.

## Examples

**Default, with a taunt.** The domain with no attack list: the boss keeps its phase abilities, just faster, in a dark sphere.

```json
{ "type": "domain", "cooldownTicks": 600, "params": { "taunt": "&5&lDOMAIN EXPANSION" } }
```

**Short trial** for an early phase: small, brief, one slow attack.

```json
{
  "type": "domain",
  "cooldownTicks": 600,
  "params": {
    "radius": 12,
    "duration": 180,
    "domainSpeed": 0.3,
    "pushDamage": 2,
    "pullDamage": 2,
    "cooldown": 3000,
    "attacks": [
      { "type": "shockwave", "cooldown": 150, "params": { "damage": 6, "waves": 2, "maxRadius": 12 } }
    ]
  }
}
```

**Full ultimate** for the last phase or enrage: use the full example above, with a longer duration and blindness for extra pressure.

```json
{
  "type": "domain",
  "cooldownTicks": 600,
  "params": {
    "radius": 20,
    "duration": 360,
    "domainSpeed": 0.42,
    "pushDamage": 6,
    "pullDamage": 6,
    "blindness": true,
    "cooldown": 1800,
    "attacks": [
      { "type": "sonic_boom", "cooldown": 80, "params": { "damage": 24, "radius": 18, "coneAngle": 180, "chargeTime": 24 } },
      { "type": "slash_wave", "cooldown": 60, "params": { "damage": 14, "speed": 2.0, "range": 18 } }
    ]
  }
}
```

## Timeline

<!-- timeline: Domain 30 | cooldown=90 -->
![Timeline](images/domain-timeline.svg)

The cooldown in the picture is the default `cooldown` of `1800` real ticks (90 s). It starts when the domain ends, and the domain lasts `duration` (`300` is about 30 s) unless every trapped player is gone first.

## Details

- **Who is hit:** survival and adventure players. Trapped players are hurt if they stray, outsiders if they push in. Friendly-fire settings do not apply. The walls deal magic damage that ignores armor. Attacks in `attacks` deal their own damage.
- **Starts when:** the boss has a living target and the domain is not on its own cooldown. The boss keeps moving and fighting, faster (`domainSpeed`).
- **The sphere:** it is fixed where the boss stood when the domain began (the centre is 1 block above its feet). It does not follow the boss, and it looks the same from all sides: a rotating outer shell, an inner shell, an equator band, a floor ring, polar caps and floating particles.
- **Who is trapped:** every survival or adventure player inside the radius at the moment it starts. The list is fixed: nobody is added later, and players outside stay outsiders. If nobody is trapped, the domain still runs for its full `duration`.
- **Early end:** the domain ends when every trapped player has died, logged out or become a spectator. Creative players are ignored.
- **Darkness and Blindness:** applied to trapped players, first about 2 s after the domain starts and then refreshed every 2 s so there is no gap. They are removed when the domain ends.
- **Trapped players who stray** (`pullDamage`): a free band of 1.5 blocks outside the radius is allowed. Beyond it, every step the player is yanked back toward the centre hard (about 1.4 sideways, plus a lift) and takes `pullDamage`. Their normal hit immunity limits that to roughly twice a second.
- **Outsiders** (`pushDamage`): anyone who is not trapped and gets more than 0.5 blocks inside the wall is shoved outward every step. If they are more than 1.5 blocks inside, they also take `pushDamage` every 10 ticks (about 0.5 s).
- **The boss:** it gets `domainSpeed` for the domain, and is nudged back toward the centre when it gets farther than 85% of the radius from it. It can attack through the wall.
- **Cooldown:** `cooldown` starts when the domain ends and is stored on the boss under the name "domain", so two domain abilities on one boss share it. It does not start on the first use. The ability's own `cooldownTicks` does not delay any use. It only matters as the default for `cooldown`.
- **Sound:** the collapse sound can be turned off or its volume changed with `domainBreakSound` and `domainBreakVolume` in [Settings File](Settings-File). A resource pack can replace it at `assets/fiw_bosses/sounds/domain_break.ogg`.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Phases](Phases) · [Settings File](Settings-File) · [Rages and Enrage](Rages-and-Enrage)
