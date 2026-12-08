<!-- role: Special | summary: Sends a random chat line from a list to nearby players. -->
![role: Special](https://img.shields.io/badge/role-Special-e5534b?style=flat-square) ![damage: none](https://img.shields.io/badge/damage-none-6e7781?style=flat-square) ![hits: players](https://img.shields.io/badge/hits-players-8250df?style=flat-square) ![timing: 0.1 s steps](https://img.shields.io/badge/timing-0.1%20s%20steps-2f81f7?style=flat-square) ![works on: every version](https://img.shields.io/badge/works%20on-every%20version-2da44e?style=flat-square)

The boss picks one line from your list and **sends it in chat** to players nearby, as `[Boss name] line`. Use it for voice lines, hints and lore while a fight is on.

<!-- diagram: circle radius=32 label="chat range" -->
![Hit area](images/random_message-area.svg)

> [!TIP]
> **How players beat it:** it does nothing to you, it is only chat. Read the lines: bosses often hint at what comes next.

## Settings

| Setting | Default | Good range | What it does |
|---------|---------|------------|--------------|
| `messages` | none (required) | 3 to 8 lines | List of text lines. One is picked at random each time. `&` colour codes work. With no lines (or the setting missing) the ability never fires. |
| `radius` | `32.0` | 24 to 48 | Players within this many blocks of the boss see the message. Smaller keeps chat clean in a big arena. No clamp, `0` or less reaches nobody. |

## Examples

**Default.** A few lines of voice.

```json
{
  "type": "random_message",
  "cooldownTicks": 200,
  "params": {
    "messages": [
      "&cYou will fall!",
      "&4&lNone survive!",
      "&6Fear me, mortal!"
    ]
  }
}
```

**Early phase:** a hint line, rarely.

```json
{
  "type": "random_message",
  "cooldownTicks": 400,
  "params": {
    "messages": [
      "&7Hmm, a challenger.",
      "&7Show me what you have."
    ],
    "radius": 24.0
  }
}
```

**Last phase:** frequent and loud.

```json
{
  "type": "random_message",
  "cooldownTicks": 120,
  "params": {
    "messages": [
      "&4&lENOUGH!",
      "&c&lYou will not leave this place!",
      "&4I will end you!"
    ],
    "radius": 40.0
  }
}
```

## Details

- Hits nothing and does no damage. Players within `radius` blocks get the message. It starts when the boss has a living target and `messages` is not empty.
- The line looks like `[Boss name] text`. If the boss has no custom name it shows `[Boss]`.
- It is instant and holds no locks, so it never interrupts anything.
- The same line can come up twice in a row.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `200` is about 20 s.
- This ability has no `taunt` setting, the `messages` list is its text. For dialogue tied to phases, see [Dialogue](Dialogue).

---

**Works on:** every version and loader. **See also:** [Abilities](Abilities) · [Dialogue](Dialogue) · [Text and Boss Bar](Text-and-Boss-Bar)
