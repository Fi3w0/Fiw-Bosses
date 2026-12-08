<!-- role: Special | summary: The boss's ultimate: seals a dark sphere around nearby players and can run its own set of attacks inside it. -->
The domain is the boss's ultimate. It seals a sphere of dark particles around the spot where the boss stands, and the players inside are trapped in it. Outsiders cannot enter, and trapped players are dragged back if they try to leave. While it lasts, the boss moves faster and can run its own list of attacks (`attacks`). When it ends, a break sound plays and the boss goes back to its normal abilities.

**How players beat it:** Kill the boss, or survive until the time runs out. Stay inside the sphere and close together, and learn the attacks in the list. Players who were outside when it started cannot come in to help.

| | |
|---|---|
| Hits | Survival and adventure players. Trapped players are hurt if they stray, outsiders if they push in. Friendly-fire settings do not apply. |
| Damage | Magic, ignores armor (the `pushDamage` and `pullDamage` walls). Attacks in `attacks` deal their own damage. |
| Boss while casting | Keeps moving and fighting, faster (`domainSpeed`) |
| Starts when | The boss has a living target and the domain is not on its own cooldown |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `radius` | `15.0` | Sphere radius in blocks. Keep it well above 3. |
| `duration` | `300` | How long the domain lasts, about 30 s. `0` or less ends it after one step. |
| `domainSpeed` | `0.36` | The boss's movement speed inside the domain. A walking player is about 0.1 and a sprinting one about 0.13. |
| `pushDamage` | `3.0` | Magic damage to outsiders who push deep into the sphere. See Details. |
| `pullDamage` | `3.0` | Magic damage to trapped players who stray too far out. See Details. |
| `darkness` | `true` | Apply Darkness to trapped players for the whole domain. |
| `blindness` | `false` | Apply Blindness to trapped players for the whole domain. |
| `cooldown` | larger of the ability's `cooldownTicks` and `1800` | Wait before the boss can use the domain again, counted from when it ends. Real game ticks, so `1800` is 90 s. Stored on the boss, so it survives phase changes. See Details. |
| `taunt` | none | Chat line sent as `[Boss] text` when the domain starts. `&` colour codes work. It reaches players within `radius` + 32 blocks of the sphere centre (not 48). |
| `attacks` | `[]` | The attacks the boss uses inside the domain. See the next section. |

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

### How the attack timing works

- **First use:** each attack starts as soon as its own start rules are met, with no wait. At the start of the domain all attacks that can start do so.
- **Pause between uses:** after an attack ends, it waits `cooldown` steps, and then the attack's own cooldown, which is set to the same number, counts down again (true for almost every attack). So a `cooldown` of `N` makes a wait of about `4 x N` game ticks, or `N / 5` seconds. Use about a fifth of the seconds you want: for a pause of 10 s, write `50`. The default `40` gives about 8 s.
- **Several at once:** attacks do not block each other. Each entry runs its own timer, and two attacks can run at the same time. The movement and look locks that normally make one attack wait for another are not applied here. Attacks that stop the boss by zeroing its speed still do that while they run.
- **Speed:** the attacks are stepped on the same slow clock as the domain, so even `earthquake`, `doom_mark` and `bone_cage` (which normally count real ticks) run at half speed here, and their times are doubled.
- **When the domain ends:** any attack still running is stopped on the spot.
- **Entries must be objects:** an entry that is not a JSON object stops the domain from starting.

## Example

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
      { "type": "sonic_boom", "cooldown": 100, "params": { "damage": 20, "radius": 16, "coneAngle": 180, "chargeTime": 30 } },
      { "type": "slash_wave", "cooldown": 80, "params": { "damage": 12, "speed": 2.0, "range": 16 } },
      { "type": "shockwave", "cooldown": 120, "params": { "damage": 9, "waves": 3, "maxRadius": 15 } }
    ]
  }
}
```

## Details

- **The sphere:** it is fixed where the boss stood when the domain began (the centre is 1 block above its feet). It does not follow the boss, and it looks the same from all sides: a rotating outer shell, an inner shell, an equator band, a floor ring, polar caps and floating particles.
- **Who is trapped:** every survival or adventure player inside the radius at the moment it starts. The list is fixed: nobody is added later, and players outside stay outsiders. If nobody is trapped, the domain still runs for its full `duration`.
- **Early end:** the domain ends when every trapped player has died, logged out or become a spectator. Creative players are ignored.
- **Darkness and Blindness:** applied to trapped players, first about 2 s after the domain starts and then refreshed every 2 s so there is no gap. They are removed when the domain ends.
- **Trapped players who stray** (`pullDamage`): a free band of 1.5 blocks outside the radius is allowed. Beyond it, every step the player is yanked back toward the centre hard (about 1.4 sideways, plus a lift) and takes `pullDamage`. Their normal hit immunity limits that to roughly twice a second.
- **Outsiders** (`pushDamage`): anyone who is not trapped and gets more than 0.5 blocks inside the wall is shoved outward every step. If they are more than 1.5 blocks inside, they also take `pushDamage` every 10 ticks (about 0.5 s).
- **The boss:** it gets `domainSpeed` for the domain, and is nudged back toward the centre when it gets farther than 85% of the radius from it. It can attack through the wall.
- **Cooldown:** `cooldown` starts when the domain ends and is stored on the boss under the name "domain", so two domain abilities on one boss share it. It does not start on the first use. The ability's own `cooldownTicks` does not delay any use. It only matters as the default for `cooldown`.
- **Sound:** the collapse sound can be turned off or its volume changed with `domainBreakSound` and `domainBreakVolume` in [Settings File](Settings-File). A resource pack can replace it at `assets/fiw_bosses/sounds/domain_break.ogg`.

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Phases](Phases), [Settings File](Settings-File), [Rages and Enrage](Rages-and-Enrage)
