![A better Nostr, fast](https://raw.githubusercontent.com/wiki/nostrcg/userguide/images/hdr-Tips.svg)

Pick and choose. Each one takes a minute or two.

## 🌱 Make your feed great

- **Use follow packs.** Many apps show them during sign-up, and [following.space](https://following.space) has hundreds more. Follow a whole topic in one tap and unfollow anyone later.
- **Reply more than you post.** Thoughtful replies are the fastest way to get noticed and make friends.
- **Try other feeds.** Most apps have tabs beyond *Following*: trending, popular with your follows, topic feeds and relay feeds. Primal, Jumble and Coracle are especially good at this.
- **Use more than one app.** For example, Damus or Amethyst on your phone for scrolling, YakiHonne on your computer for writing, and 0xchat for private messages. Same account everywhere.

## 🧹 Muting, blocking & spam

Moderation on Nostr is lighter than on X, and it's more in your hands. Spend two minutes setting it up and your feed gets much calmer.

- **Mute a person:** open their profile → **⋯** → *Mute*. You won't see them anywhere in that app, and many apps share your mute list with your other Nostr apps too.
- **Mute words, hashtags or threads:** look in *Settings → Muted* (or *Content filters*).
- **Muting isn't blocking.** Posts are public, so a muted person can still see your posts and reply. You just won't see them.
- **Report:** use **⋯** → *Report* on a post or profile. Apps and relays use reports to filter spam and illegal content.
- **Turn on spam filtering:** look in settings for *web of trust* or *trusted network*. It hides accounts that nobody you follow is connected to.
- **Don't follow back strangers who zap you tiny amounts.** That's a common bot trick to get attention.
- **Still too much spam?** A paid relay such as [nostr.wine](https://nostr.wine) only accepts posts from members, so it's much cleaner.
- **Sensitive content:** some posts are marked NSFW. Most apps hide or blur them by default. Check your settings.

## ✅ Get a readable name

<a id="get-a-readable-name"></a>

A readable handle (techies call it **NIP-05**) turns `npub1x7q3…` into `you@example.com` and shows it next to your name in most apps.

- **Your own domain:** free if you already own one. Add a small file at `yourdomain.com/.well-known/nostr.json`, served with the header `Access-Control-Allow-Origin: *` so web apps can read it. This is the most durable option, because nobody can take it away.
- **[nostrplebs.com](https://nostrplebs.com):** paid, long-running provider.
- **[nostrcheck.me](https://nostrcheck.me):** free and paid options. Also hosts media.
- **[iris.to](https://iris.to):** claim a free `you@iris.to` (paid supporter tiers are optional).
- **[Primal Premium](https://primal.net):** paid. Gives you `you@primal.net`.

> [!NOTE]
> A readable handle only proves someone controls a domain, not who they are. Anyone can register `famousperson@somedomain.com`.

## 🖼️ Your photos and videos

Images you post live on media servers (the standard is called *Blossom*). Most apps pick one for you. Some let you add a backup server in *Settings → Media*, so your pictures survive if one shuts down.

## 🔗 Share yourself outside Nostr

- Anyone can open your profile in a normal browser at `https://njump.me/` followed by your npub or readable handle.
- Put your npub in your bio on other sites so people can find you.

## ⚡ Zap like a pro

- **Long-press** the ⚡ button to pick an amount and add a comment.
- Set a **default zap amount** in settings. 21 sats is the classic.
- Give your wallet connection a **spending budget** so a misbehaving app can't drain it. See [Zaps & Wallets](Zaps-and-Wallets).

## 🗄️ Relays: mostly leave them alone

Your app picks sensible relays, and modern apps find your friends' posts automatically. Only tinker if:

- **Your posts or messages don't show up elsewhere.** In *Settings → Relays*, check you have a **write/outbox** list (where your posts go) and a **DM inbox** list (where private messages reach you). Many apps set both up automatically. If either is empty, add a big public relay such as `wss://relay.damus.io`.
- **You want less spam.** A paid relay such as [nostr.wine](https://nostr.wine) only accepts posts from paying members.
- **You're curious.** Browse relays at [nostr.watch](https://nostr.watch).

Three to six relays is plenty. More just slows your app down.

## 🏷️ Hashtags worth knowing

| Tag | For |
|---|---|
| `#introductions` | Saying hi when you're new |
| `#asknostr` | Asking anything |
| `#nostr` | News and talk about Nostr itself |
| `#photography` `#art` `#music` `#books` | Finding your people |

---

**← [Apps](Clients)** &nbsp;·&nbsp; **Next: [Zaps & Wallets →](Zaps-and-Wallets)**
