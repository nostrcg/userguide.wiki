![Quick, plain answers](https://raw.githubusercontent.com/wiki/nostrcg/userguide/images/hdr-FAQ.svg)

> [!TIP]
> **The three answers people need most:** Nostr is free and nobody owns it. You don't need bitcoin. And never give anyone your nsec.

Click any question below to open it.

## 🌱 The basics

<details>
<summary><b>Is Nostr free? Who owns it?</b></summary>

<br>

It's free, and nobody owns it. Nostr is an open protocol, like email or the web: a set of rules that anyone can build apps and servers for. There's no Nostr company, no CEO and no shareholders. Most apps are free. Some apps are run by companies that sell optional extras, such as bigger uploads, premium names or a paid relay with less spam.

</details>

<details>
<summary><b>Is Nostr a cryptocurrency? Do I need bitcoin?</b></summary>

<br>

No and no. Nostr has no coin or token. Many users like bitcoin and use it for optional tips called [zaps](Zaps-and-Wallets), which is why you'll see a lot of ⚡. You can ignore all of that. **Be very suspicious of anything selling a "Nostr token". It's a scam.**

</details>

<details>
<summary><b>How is this different from Bluesky, Mastodon or X?</b></summary>

<br>

| | X / Threads | Mastodon | Bluesky | **Nostr** |
|---|---|---|---|---|
| Your account lives… | On the company's servers | On one server you pick | On a server you can move | **In a key you hold** |
| Switch apps, keep followers? | No | Partly | Yes | **Yes** |
| Needs phone or email? | Yes | Email | Email | **No** |

The trade-off: on Nostr, *you* are responsible for your key. See [Keys & Security](Keys-and-Security).

</details>

<details>
<summary><b>Can I follow people on Mastodon or Bluesky?</b></summary>

<br>

**Mastodon and the fediverse: yes**, through [Mostr](https://mostr.pub). Fediverse accounts show up as Nostr profiles you can follow and reply to. Some Mastodon servers block the bridge, so not every account will appear. **Bluesky: not right now.** There's no maintained bridge, and Bridgy Fed lists Nostr only as a possible future network.

</details>

<details>
<summary><b>What happens if my app shuts down?</b></summary>

<br>

Nothing bad. Your account isn't stored in the app. Open a different app, log in with your key, and carry on. This has already happened many times: plenty of early Nostr apps have closed, and people who had saved their key simply moved to another app. Money in an app's built-in wallet is a separate matter. If an app announces it's closing, withdraw your balance.

</details>

## 📱 Using Nostr

<details>
<summary><b>Can I use the same account on my phone and my computer?</b></summary>

<br>

Yes, and it's one of Nostr's best features. Log into any app with the same key, or better, the same [signer](Keys-and-Security#use-a-signer), and your profile, followers and posts are all there.

</details>

<details>
<summary><b>How do I find people to follow, or my friends?</b></summary>

<br>

- Accept your app's suggestions during sign-up. Many offer **follow packs**, ready-made lists of people by topic.
- Search hashtags such as `#introductions`, `#asknostr`, `#photography` or `#music`.
- Ask friends for their **npub** and paste it into search. Look for an `npub…` in their X, Bluesky or Instagram bio.
- Post an introduction with `#introductions`. People really do say hello.

</details>

<details>
<summary><b>Why does a post look different, or go missing, in different apps?</b></summary>

<br>

Each app talks to its own mix of relays and has its own spam filters, so apps don't always see exactly the same things. If something's missing, try another app, or open it on [njump.me](https://njump.me).

</details>

<details>
<summary><b>Can I change my name? Or my key?</b></summary>

<br>

Your **display name, handle, picture and bio** can change any time. Your **key (npub)** can't. It's permanent, like a bank account number, and the only way to "change" it is to start a new account.

</details>

<details>
<summary><b>Can I delete a post, or my whole account?</b></summary>

<br>

Apps send a *deletion request* (NIP-09). Most apps and relays honour it, but relays are run by many different people and someone may already have a copy, so treat every post as permanent.

To leave: clear your profile, post a goodbye, and stop using the key. Some apps can also send a *request to vanish* (NIP-62), which asks relays to drop everything from your key. Only relays that support it will comply, and copies may still survive, as they can anywhere on the public internet.

</details>

<details>
<summary><b>Is it safe to log out?</b></summary>

<br>

**Only if you've saved your nsec.** If you pasted your key into the app, logging out erases it from that device. Back it up first, and test the backup in a second app. See [Keys & Security](Keys-and-Security).

</details>

<details>
<summary><b>What does <code>name@domain</code> next to someone's name mean?</b></summary>

<br>

It's a readable handle (NIP-05). It proves the account controls that web domain. It does **not** prove who someone is, because anyone can buy a domain. [Get your own →](Tips#get-a-readable-name)

</details>

<details>
<summary><b>What's a relay? Do I need to pick one?</b></summary>

<br>

Relays are the servers that store and pass on posts. Your app picks good defaults, and for most people that's all you need. [More in Tips →](Tips#%EF%B8%8F-relays-mostly-leave-them-alone)

</details>

## 🛡️ Safety

<details>
<summary><b>Is there moderation? What about spam and abuse?</b></summary>

<br>

Yes, just not from one central company:

- **You** can mute people, words and threads.
- **Apps** filter spam, often using your *web of trust* (who your follows follow).
- **Relays** can refuse content they don't want.

It's lighter than on X, so set up your filters early. [How →](Tips#-muting-blocking--spam)

</details>

<details>
<summary><b>Are my DMs private? Why didn't my message arrive?</b></summary>

<br>

It depends on the app, and **apps using different message standards may not see each other's messages.**

- **Modern private messages (NIP-17):** Amethyst, 0xchat, Keychat, Coracle and Flotilla. Damus is switching over in its next update. Relays can't see what you wrote or who sent it.
- **Older DMs (NIP-04):** Primal still uses these as of October 2026. The content is encrypted, but anyone can see *who* messaged *whom*, and when. Newer apps may hide these older messages by default.

If a message seems to vanish, ask the other person which app they use. For anything sensitive, use a NIP-17 app or [White Noise](https://whitenoise.chat) (still in beta).

</details>

<details>
<summary><b>Someone asked for my nsec. Should I give it?</b></summary>

<br>

**Never.** No real app, person or "support team" needs it. It's always a scam.

</details>

---

Still stuck? Ask on Nostr with **#asknostr**, or [open an issue](https://github.com/nostrcg/userguide/issues).

**← [Zaps & Wallets](Zaps-and-Wallets)** &nbsp;·&nbsp; **Next: [Glossary →](Glossary)**
