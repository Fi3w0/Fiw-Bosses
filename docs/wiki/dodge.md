<!-- role: Mobility | summary: When hurt, the boss may sidestep in a puff of smoke. -->
![role: Mobility](https://img.shields.io/badge/role-Mobility-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: the boss](https://img.shields.io/badge/affects-the%20boss-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

After the boss takes damage it has a chance to **leap sideways** with a smoke afterimage. It makes the boss harder to pin down in melee, and it breaks up a player's combo.

<!-- diagram: dash count=1 label="sidestep" -->
![Hit area](images/dodge-area.svg)

> [!TIP]
> **How players beat it:** the dodge happens after the hit lands, so it does not avoid damage. Keep attacking, or use wide area hits and ranged abilities that still reach the boss after the hop.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `chance` | `0.3` | 0.2 to 0.7 | Chance to dodge after each health drop. Clamped to `0` to `1`. `0` never dodges, `1` always dodges when off cooldown. |
| `distance` | `3.0` | 2 to 5 | Only used to pick a spot to test for solid ground, to the left or right of the boss. The hop itself is a fixed push, see Details. No clamp. |
| `taunt` | none |  | Chat line sent as `[Boss] text` to players within 48 blocks, only when a dodge actually happens. `&` colour codes work. |

## Examples

**Default, with a taunt.** Dodges now and then.

```json
{"type": "dodge", "cooldownTicks": 60, "params": {"taunt": "&5Missed."}}
```

**Early phase:** rare and with a long gap.

```json
{"type": "dodge", "cooldownTicks": 80, "params": {"chance": 0.2}}
```

**Last phase:** frequent and quick to come back.

```json
{
  "type": "dodge",
  "cooldownTicks": 25,
  "params": {
    "chance": 0.65,
    "distance": 3.5,
    "taunt": "&5Too slow."
  }
}
```

## Details

- Hits nothing and does no damage. Starts when the boss lost health since the last check, the cooldown is over, and a random roll under `chance` succeeds.
- Left or right is picked at random each time.
- The hop is always the same: a sideways push of 0.9 and a small lift. `distance` does not change how far the boss goes. It only decides which block is checked for ground.
- If there is no solid block under the checked spot (a ledge or a hole), the boss does not dodge and no taunt is sent, but the cooldown still starts.
- Any health loss triggers the roll, from any source. Healing does not. It is checked every step while the ability is off cooldown.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `25` is about 2.5 s.

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [teleport](teleport) · [charge](charge)
