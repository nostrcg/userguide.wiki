![Nostr words, decoded](https://raw.githubusercontent.com/wiki/nostrcg/userguide/images/hdr-Glossary.svg)

Nostr has a lot of jargon. You only need these six to get started.

## ⭐ The six you need

| Word | Meaning |
|---|---|
| **Nostr** | An open protocol (shared set of rules) for social apps, like email for social media. Nobody owns it. Short for *Notes and Other Stuff Transmitted by Relays*. |
| **Client** | An app you use to read and post: Primal, Damus, Amethyst and so on. Any client works with any account. |
| **Relay** | A server that stores and passes on posts. You use several at once, so no single one can silence you. |
| **npub** | Your **public key**, starting `npub1…`. Like a username. Share it freely. |
| **nsec** | Your **private key**, starting `nsec1…`. Like a password that can never be reset. Never share it. |
| **Zap** | A small tip in bitcoin, sent to a post or a profile. Optional. |

<details>
<summary><b>📖 Everything else (A–Z)</b></summary>

<br>

| Word | Meaning |
|---|---|
| **Blossom** | A standard for media servers that host your images and videos, so they aren't tied to one app. |
| **Bunker** | A *remote* signer. Your key stays in one place, and apps ask it for permission over the internet using a `bunker://…` link. |
| **Cashu / ecash** | Private digital tokens that some wallets use for small payments. A *nutzap* is a zap paid in ecash. |
| **Event** | The technical name for anything published on Nostr: a note, a like, a profile update, a follow list. |
| **GM / PV** | Common greetings. *GM* means good morning. *PV* (from *pura vida*) is a friendly Nostr hello. |
| **Kind** | A number that says what type an event is, e.g. kind 1 = short note, kind 0 = profile. A developer detail. |
| **Lightning address** | An email-style address (`you@wallet.com`) where people can send you zaps. |
| **ncryptsec** | Your nsec locked with a password, for safer backups. Starts `ncryptsec1…`. |
| **nevent / naddr / nprofile** | Shareable links to a specific post, article or profile. Paste one into any app, or open it at `njump.me/…`. |
| **NIP** | *Nostr Implementation Possibility*: a numbered spec such as NIP-05. Developers use these to agree on features; users can ignore them. |
| **NIP-05** | A readable handle like `alice@example.com` that points to your npub. Proves control of a domain, not identity. |
| **Note** | A post. Short posts are *notes*; long ones are *articles*. |
| **NWC** | *Nostr Wallet Connect*: links a wallet to a Nostr app so zapping takes one tap. |
| **Outbox model** | How modern apps find posts: your app publishes a small *relay list* saying which relays you write to, and readers fetch from there. Automatic. |
| **Pleb** | Friendly slang for an ordinary user. Everyone's a pleb. |
| **Purple pill** 💜 | Getting someone onto Nostr. Purple is Nostr's colour; the ostrich is its mascot. |
| **Repost / Quote** | Like a retweet / quote-tweet. |
| **Sats** | Satoshis, the smallest unit of bitcoin. 100,000,000 sats = 1 bitcoin. |
| **Signer** | An app or browser extension that holds your key and approves actions for other apps. |
| **Web of trust (WoT)** | Filtering based on who the people you follow follow. Used to hide spam. |

</details>

---

Missing a word? [Open an issue](https://github.com/nostrcg/userguide/issues).

**← [FAQ](FAQ)** &nbsp;·&nbsp; **Next: [Resources →](Resources)**
