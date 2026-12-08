<!-- role: Special | summary: Sends a random chat line from a list to nearby players. -->
The boss picks one line from your list and sends it in chat to players nearby, as `[Boss name] line`. Use it for voice lines, hints and lore while a fight is on.

**How players beat it:** It does nothing to you, it is only chat.

| | |
|---|---|
| Hits | Nothing. Players within `radius` blocks get the message. |
| Damage | None |
| Boss while casting | Keeps moving and fighting |
| Starts when | The boss has a living target and `messages` is not empty |

## Settings

| Setting | Default | What it does |
|---------|---------|--------------|
| `messages` | none (required) | List of text lines. One is picked at random each time. `&` colour codes work. With no lines (or the setting missing) the ability never fires. |
| `radius` | `32.0` | Players within this many blocks of the boss see the message. No clamp, `0` or less reaches nobody. |

## Example

```json
{ "type": "random_message", "cooldownTicks": 200, "params": { "messages": ["&cYou will fall!", "&4&lNone survive!", "&6Fear me, mortal!"], "radius": 40.0 } }
```

## Details

- The line looks like `[Boss name] text`. If the boss has no custom name it shows `[Boss]`.
- It is instant and holds no locks, so it never interrupts anything.
- The same line can come up twice in a row.
- `cooldownTicks` (default `60` when left out) counts every second tick, so `200` is about 20 s.
- This ability has no `taunt` setting, the `messages` list is its text. For dialogue tied to phases, see [Dialogue](Dialogue).

**Works on:** every version and loader.

**See also:** [Abilities](Abilities), [Dialogue](Dialogue), [Text and Boss Bar](Text-and-Boss-Bar)
