A Discord webhook posts a message into one of your Discord channels every time a boss is killed for real. Use it to announce kills to your community. Posting happens in the background and never slows the server.

> [!TIP]
> Quickest start: create the webhook in Discord, paste its URL into `settings.json` under `webhooks.discord`, run `/boss reload`, then kill a test boss with a weapon, not `/boss kill`.

## Quick example

The global webhook, used for every boss:

```json
{
  "webhooks": { "discord": "https://discord.com/api/webhooks/ID/TOKEN" }
}
```

## Set it up

In Discord, open your channel settings, go to Integrations, create a webhook and copy its URL. Put it in `config/fiw_bosses/settings.json`, then run `/boss reload`:

```json
{
  "webhooks": { "discord": "https://discord.com/api/webhooks/ID/TOKEN" }
}
```

A boss can use its own channel, or opt out of the global one:

```json
{
  "id": "storm_sentinel",
  "webhook": { "discord": "https://discord.com/api/webhooks/ID/TOKEN" }
}
```

```json
{
  "id": "test_boss",
  "webhook": { "enabled": false }
}
```

## Examples

**One channel for all bosses.** The global line above, nothing else.

**World boss in its own channel.** Everyday bosses use the global webhook, the world boss posts into an announcements channel.

```json
{
  "id": "evening_titan",
  "webhook": { "discord": "https://discord.com/api/webhooks/ID/TOKEN" }
}
```

**Silence a test boss.** The global webhook stays on, this boss never posts.

```json
{ "id": "test_boss", "webhook": { "enabled": false } }
```

**Pause everything but keep the URL.** Useful for maintenance, for example when you test bosses all day.

```json
{ "webhooks": { "discord": "https://discord.com/api/webhooks/ID/TOKEN", "enabled": false } }
```

> [!WARNING]
> Never post a webhook URL in an issue, a screenshot or a log. Anyone who has it can post to your channel.

## Settings

| Setting | Where | Default | What it does |
|---------|-------|---------|--------------|
| `webhooks.discord` | `settings.json` | `""` | The URL used for every boss. Empty means none. |
| `webhooks.enabled` | `settings.json` | not set | `false` turns the global webhook off while keeping the URL. |
| `webhook.discord` | boss file | none | This boss's own URL. It is used instead of the global one. |
| `webhook.enabled` | boss file | not set | `false` means this boss never posts, even when `settings.json` has a URL. |

Which URL is used for a boss, in order:

1. `webhook.enabled` is `false` on the boss: nothing is posted.
2. The boss has its own `webhook.discord`: that is used, even if the global webhook is turned off.
3. Otherwise the global `webhooks.discord`, unless `webhooks.enabled` is `false` or the URL is empty.

The URL must start with `https://`. Anything else is ignored and a warning is logged (the URL itself is never logged).

## What is posted

One embed, sent as "FIW Bosses":

| Part | Content |
|------|---------|
| Title | The boss name, colour codes removed, followed by "defeated". |
| Colour | From the boss bar colour: pink, blue, red, green, yellow and white match. Purple and any other value use purple. |
| Killing blow | The player who landed it, or a dash when it was not a player. |
| Fight time | Like `2m 14s`. |
| Variant | Shown only when the boss had one. |
| Top damage | The top players with their damage and share, using the `topCount` of the [fight summary](Fight-Summary) (default 3). |
| Unique drops | Each `unique` loot item and the player who got it. Shown only when there were any. |
| Footer | "New fastest kill!" when the kill beat the record, see [Kill Records](Kill-Records). |

Player names have Discord markdown escaped, so `Big_Steve_` shows as typed. A field is cut at 1,024 characters.

## When it posts

It posts on every kill that counts: the boss died, the damage record is not empty, and it was not removed by an admin command. It does not depend on the fight summary being on. It is not sent for `/boss kill`, the stuck `despawn` action or idle despawn.

The post is one attempt with a 5 second connection limit and a 10 second request limit. There are no retries. If Discord is unreachable or answers with an error, a warning is logged and the kill is not posted later.

> [!NOTE]
> The post does not depend on the fight summary. You can have the Discord feed with the in-game summary off.

---

**Works on:** every version and loader. **See also:** [Settings File](Settings-File) · [Fight Summary](Fight-Summary) · [Kill Records](Kill-Records)
