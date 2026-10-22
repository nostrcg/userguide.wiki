![First post in 10 minutes](https://raw.githubusercontent.com/wiki/nostrcg/userguide/images/hdr-Getting_Started.svg)

No email, no phone number, no ID. Just an app and about **10 minutes**.

**The one idea you need:** your account is a **key** that *you* hold. Any Nostr app can open it, so you can switch apps whenever you like and keep your name, posts and followers.

<p align="center"><img src="https://raw.githubusercontent.com/wiki/nostrcg/userguide/images/how-it-works.svg" width="440" alt="How Nostr works: your key signs posts in any app; the app sends them to several relays; your followers read them from those relays in whatever app they like."></p>

## Step 1 · Get an app

| On… | Pick either one (the same account works in both) |
|---|---|
| 🍎 iPhone | [**Damus**](https://apps.apple.com/app/damus/id1628663131) or [**Primal**](https://apps.apple.com/app/primal/id1673134518) |
| 🤖 Android | [**Amethyst**](https://play.google.com/store/apps/details?id=com.vitorpamplona.amethyst) or [**Primal**](https://play.google.com/store/apps/details?id=net.primal.android) |
| 🌐 Computer | [**jumble.social**](https://jumble.social) or [**primal.net**](https://primal.net), right in your browser |

More choices, such as Ditto, YakiHonne and Nostur, are on the [Apps](Clients) page. They all work with the same account.

## Step 2 · Create your account

Tap **Create account**, pick a name and a picture, and you're in. Behind the scenes, the app has made your two keys:

- **npub** (public key): like your **username**. Share it freely.
- **nsec** (private key): like your **password**, except it can **never be reset**. Keep it secret.

<sub>Optional, for extra safety: create your key at <a href="https://nstart.me">nstart.me</a> instead. It walks you through a safe backup, then you log into your app with it.</sub>

## Step 3 · Save your key (2 minutes)

This is the one step you can't skip. In the app, open **Settings → Keys** (sometimes *Account* or *Backup*), copy your **nsec**, and save it in **two places**:

1. A **password manager** (Bitwarden, 1Password, Proton Pass, your phone's built-in one…)
2. **On paper**, kept somewhere safe

If your app also offers an *encrypted backup* (starts `ncryptsec1…`), save it too, but keep your plain nsec backup: some apps, including Primal and Damus, can't log in with the encrypted one yet. [See Keys & Security](Keys-and-Security#-back-up-your-key).

> [!CAUTION]
> **Never log out (or "sign out"), delete the app or reset your phone until you've saved your nsec.** If you pasted your key into the app, logging out erases it from that device, and nobody can recover it for you, not the app and not us. [More on keeping your key safe →](Keys-and-Security)

## Step 4 · Fill in your profile

In **Edit profile**, add:

- **A picture and a short bio.** Accounts without a picture look like spam bots, and fewer people follow them back.
- **A Lightning address** *(optional)* so people can send you tips → [Zaps & Wallets](Zaps-and-Wallets)
- **A readable handle** *(optional)* like `you@example.com` (techies call this NIP-05) → [Tips](Tips#get-a-readable-name)

## Step 5 · Follow at least 20 people

An empty feed is the #1 reason people give up. Fix it fast:

- **Follow a pack.** [following.space](https://following.space) has ready-made lists by topic: art, photography, tech, music, books, countries and more. One tap follows the whole list.
- **Accept your app's suggestions** during sign-up.
- **Search for things you love**, such as `#photography`, `#books`, `#gardening` or `#music`.
- **Bring your friends.** Search their name, look for an `npub…` in their X, Bluesky or Instagram bio, or just ask them for it. Post *your* npub on your old accounts so people can find you.

## Step 6 · Say hello 👋

Write a first post introducing yourself and add **`#introductions`**. People really do welcome newcomers, and some will send a small tip to say hi. Have a question? Add **`#asknostr`**.

## What it's like

- **No algorithm by default.** The people you follow *are* your feed, in time order. It's quiet until you follow 20–50 people.
- **Strangers reply.** That's normal and usually friendly. Nostr is small enough that conversations turn into friendships.
- **Lots of ⚡ numbers.** Those are tips, used like applause. You can ignore them completely.
- **A strong bitcoin crowd.** You'll see plenty of bitcoin talk and "GM" (good morning) posts. You don't have to join in: follow what you like and mute what you don't.
- **Some rough edges.** Every app is built by a small team. If something's broken, try another app with the same account.

## Using a second app or device

Your account works everywhere. In the new app, choose **Log in** (not *Create account*), then pick the safest option it offers:

1. **Log in with a signer** (Amber on Android, a browser extension on a computer). Best, because the app never sees your key.
2. **Paste your nsec.** Fine in well-known apps, or well-known sites like jumble.social or primal.net that you typed in yourself. Never on a site someone sent you a link to.

Using several devices? A signer is the tidiest way. Your key lives in one place, and you can switch off any single app later. [What's a signer?](Keys-and-Security#use-a-signer)

## ✅ First-week checklist

- [ ] nsec saved in **two** places
- [ ] Picture, name and bio set
- [ ] Following 20+ accounts
- [ ] Posted an `#introductions` note
- [ ] Replied to 5 posts (replies get you noticed far more than posts)
- [ ] Logged in on a second device or app with your saved key
- [ ] *(Optional)* Sent your first zap

---

**← [Home](Home)** &nbsp;·&nbsp; **Next: [Keys & Security →](Keys-and-Security)**
