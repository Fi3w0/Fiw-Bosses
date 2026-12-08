This page collects the rules that apply to every boss and are not set in any one config field: who a boss attacks, how abilities share the boss's attention, when it cannot be hurt, and what survives a restart. Read it when a boss does something you did not expect.

> [!TIP]
> Quickest check: boss does something odd? Read the section named after it here (targeting, ability order, invulnerable states, restarts). Most surprises are in one of those four.

## Quick example

Ability order is priority. Here the boss always lets `charge` finish before `slam` can interrupt it, because `charge` comes first in the list:

```json
{
  "abilities": [
    { "type": "charge", "cooldownTicks": 120 },
    { "type": "slam", "cooldownTicks": 100, "params": { "radius": 4, "damage": 8 } },
    { "type": "heal", "cooldownTicks": 400, "params": { "amount": 60.0 } }
  ]
}
```

`heal` locks nothing, so it can run beside the others.

## Targeting

- A boss only targets players. It picks the nearest player when it activates, and it also fights back against whoever hurts it.
- Every 5 to 15 seconds (a random time), a boss with more than one player around has a 40 percent chance to switch to a different random player. "Around" means survival or adventure players inside a box 48 blocks out from the boss.
- When a player other than its current target hurts it, there is a 35 percent chance it switches to that player. After a switch like that the timer for the next random roll is cut to about 2.5 s.
- Allies of the boss (same [faction](Factions), or its own minions) are not targeted in return unless `targetFactionAllies` is on.

## Movement

- Bosses default to `movement: "side"`: while the target is 2 to 7 blocks away the boss circles sideways and keeps closing in. `"vanilla"` turns the smart movement off. The modes are in [Movement](Movement).
- Smart movement is paused while an ability that locks movement is running, such as `beam`, `slam`, `arc_slash` or `charge`.
- A boss that is not yet active (waiting for a right-click, or in dialogue) does not move toward anyone.

## How abilities share the boss's attention

Abilities in a phase are goals, and their order in the `abilities` list is their priority: the first one has priority 1, the second 2, up to 5. Every ability from the 5th on shares priority 5. Basic melee has priority 6, below all abilities.

- Basic melee never interrupts an ability.
- An ability that locks the boss's movement or look can interrupt a **later** ability in the list that locks the same thing. Equal priorities (the 5th ability onward) do not interrupt each other.
- Abilities that lock nothing run alongside everything else: `shield`, `heal`, `summon_minions`, `pull`, `flames`, `freeze`, `swap`, `random_message` and `orbital`.
- So put the abilities you most want to finish first in the list.

The per ability pages say which ones lock the boss. Cooldown and timing numbers are explained on [Abilities](Abilities).

## When a boss cannot be hurt

- Before it is activated (a boss with `preFightDialogue` waits for a right-click), during the pre-fight lines and during the pre-death lines, no damage lands.
- While a [shield](Phases) is up the boss takes no damage until the pylons are destroyed.
- Explosions do not damage or push bosses.
- Damage with the generic kill type (`/kill`, `/boss kill`) always lands, whatever the state.

## Examples

**Put the signature attack first.** The ability that must never be interrupted goes first in the list. A minor attack goes last.

```json
{ "abilities": [ { "type": "beam", "cooldownTicks": 160 }, { "type": "melee_slash", "cooldownTicks": 60 } ] }
```

**Let a boss be wounded in its intro.** A boss with `preFightDialogue` cannot be hurt until a player right-clicks it, so players cannot snipe it from afar. See [Dialogue](Dialogue).

**Keep movement smart for a duelist, plain for a tank.** `side` (default) circles the target, `vanilla` charges straight in.

```json
{ "movement": "vanilla" }
```

**Remove a boss safely.** `/boss kill` gives no rewards or records. Use it for test bosses. For a real kill use a weapon or plain `/kill`.

## Rewards and records

- A boss pays out its loot, rewards and summary once, however it dies.
- `/boss kill` pays nothing, records nothing and posts no webhook. Shared-mode ground loot still drops. Plain `/kill` is a normal death for the boss, so the damage record is used for rewards.
- If the boss resets ([Arena Leash](Arena-Leash)) or heals to full on its own, the damage record is cleared and earlier damage earns nothing.
- Minions never take part in rewards. See [Raid Rewards](Raid-Rewards), [Fight Summary](Fight-Summary) and [Kill Records](Kill-Records).

## Saving and restarts

- Bosses and custom minions are saved with the world. The boss keeps its health, phase, variant, affixes, active rage, spawn point and damage record.
- A boss in its pre-fight dialogue goes back to waiting for a right-click after a restart. A boss in its pre-death dialogue goes back to the normal fight at 1 HP, so players can finish it, and its pre-death lines are not played again.
- Phases never go back up when the boss heals, with one exception: an admin can move a boss between phases with `/boss phase`.
- A boss never despawns by itself. These can remove one: idle despawn ([Idle](Idle)), the stuck `despawn` action ([Anti-Cheese](Anti-Cheese)) and the commands.
- The mod keeps its own list of living bosses (`data/spawns.json`), so a boss in an unloaded chunk still counts for [Spawn Limits](Spawn-Limits). A boss only acts while its chunk is loaded.
- A boss with more than the game's health cap (1024 in vanilla) still works: the boss bar and damage use the real number.

## Config changes on live bosses

`/boss reload` changes what is created or looked up afterwards. A boss that is already alive keeps the definition it was created with until it loads again. If you delete its file, it is removed the next time it loads, not at the moment of the reload. Details are in [Config Files](Config-Files).

Admin commands and the full list of settings live on [Commands](Commands) and [Boss Fields](Boss-Fields).

> [!WARNING]
> Deleting a boss file does not remove living bosses at once. They vanish the next time they load, so do not expect `/boss reload` to clear the arena.

> [!NOTE]
> Phases never go back up when the boss heals. Only `/boss phase` moves a boss to an earlier phase.

---

**Works on:** every version and loader. **See also:** [Phases](Phases) · [Movement](Movement) · [Abilities](Abilities) · [Anti-Cheese](Anti-Cheese)
