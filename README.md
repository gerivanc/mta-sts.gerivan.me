<div align="center">

# 🔐 MTA-STS · gerivan.me

### *The invisible gatekeeper that forces every email headed for `@gerivan.me` to travel inside an encrypted tunnel.*

[![Protocol](https://img.shields.io/badge/Protocol-MTA--STS%20(RFC%208461)-00ffff?style=for-the-badge&labelColor=0d001a)](https://datatracker.ietf.org/doc/html/rfc8461)
[![Reporting](https://img.shields.io/badge/Reporting-TLS--RPT%20(RFC%208460)-ffcc00?style=for-the-badge&labelColor=0d001a)](https://datatracker.ietf.org/doc/html/rfc8460)
[![Policy](https://img.shields.io/badge/Policy%20Mode-enforce-00ff9d?style=for-the-badge&labelColor=0d001a)](#-the-policy-file)
[![License: MIT](https://img.shields.io/badge/License-MIT-ffcc00?style=for-the-badge&labelColor=0d001a)](LICENSE)
[![Hosted on](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-00ffff?style=for-the-badge&logo=github&labelColor=0d001a)](https://mta-sts.gerivan.me/)
[![Domain X-Ray](https://img.shields.io/badge/Domain%20X--Ray-A%2B%20·%2099%2F100-00ff9d?style=for-the-badge&labelColor=0d001a)](https://url-status.gerivan.me/)

```
 ███╗   ███╗████████╗ █████╗       ███████╗████████╗███████╗
 ████╗ ████║╚══██╔══╝██╔══██╗      ██╔════╝╚══██╔══╝██╔════╝
 ██╔████╔██║   ██║   ███████║█████╗███████╗   ██║   ███████╗
 ██║╚██╔╝██║   ██║   ██╔══██║╚════╝╚════██║   ██║   ╚════██║
 ██║ ╚═╝ ██║   ██║   ██║  ██║      ███████║   ██║   ███████║
 ╚═╝     ╚═╝   ╚═╝   ╚═╝  ╚═╝      ╚══════╝   ╚═╝   ╚══════╝
        Mail Transfer Agent · Strict Transport Security
```

**🌐 Live policy endpoint:** [`https://mta-sts.gerivan.me/.well-known/mta-sts.txt`](https://mta-sts.gerivan.me/.well-known/mta-sts.txt)

**🛰️ Part of the portfolio:** [**DOMAIN X-RAY · url-status**](https://url-status.gerivan.me/) · [Source code](https://github.com/gerivanc/url-status)

</div>

---

## 📡 Table of Contents

1. [What lives in this repository](#-what-lives-in-this-repository)
2. [The problem: email was born in plain text](#-the-problem-email-was-born-in-plain-text)
3. [The attack MTA-STS stops: the STARTTLS downgrade](#-the-attack-mta-sts-stops-the-starttls-downgrade)
4. [How MTA-STS works, step by step](#-how-mta-sts-works-step-by-step)
5. [The policy file](#-the-policy-file)
6. [The DNS records behind it](#-the-dns-records-behind-it)
7. [TLS-RPT: the reporting channel](#-tls-rpt-the-reporting-channel)
8. [Why this matters for email security](#-why-this-matters-for-email-security)
9. [Why this matters for Information Technology as a whole](#-why-this-matters-for-information-technology-as-a-whole)
10. [The complete email defense stack of gerivan.me](#-the-complete-email-defense-stack-of-gerivanme)
11. [The journey: from grade C to A+](#-the-journey-from-grade-c-to-a)
12. [Repository structure](#-repository-structure)
13. [Field notes: lessons learned on GitHub Pages](#-field-notes-lessons-learned-on-github-pages)
14. [How to verify it yourself](#-how-to-verify-it-yourself)
15. [Roadmap](#-roadmap)
16. [🛰️ DOMAIN X-RAY · url-status](#️-domain-x-ray--url-status)
17. [📊 MTA-STS Calculation Methodology](#-mta-sts-calculation-methodology)
18. [🤝 Contributing](#-contributing)
19. [📝 Release Notes](#-release-notes)
20. [📢 Reporting Issues](#-reporting-issues)
21. [🛡️ Security](#️-security)
22. [📅 Changelog](#-changelog)
23. [References](#-references)
24. [License & author](#-license--author)

---

## 📦 What lives in this repository

This repository has a single, important job: it publishes the **MTA-STS policy** for the domain **`gerivan.me`**.

The policy is a small text file. Mail servers anywhere in the world (Gmail, Outlook/Microsoft 365, Proton and many others) read it before they deliver a message to `@gerivan.me`. In a few lines it tells them three things:

> 🛡️ *"When you deliver mail to me, use **TLS encryption**. Connect **only** to these approved mail servers. They must present a **valid certificate**. Remember this rule for a set period of time."*

The repository also contains a small **gateway page** (`index.html`). Anyone who opens [`https://mta-sts.gerivan.me/`](https://mta-sts.gerivan.me/) in a browser sees a cyber-styled page that tells the story behind the policy and checks it live, instead of an empty 404, with links to the [**🛰️ DOMAIN X-RAY · url-status**](https://url-status.gerivan.me/) dashboard (<kbd>Shift</kbd>+<kbd>X</kbd>). That dashboard is the tool that audited this domain and helped drive its security grade to **A+**.

---

## 📜 The problem: email was born in plain text

SMTP (*Simple Mail Transfer Protocol*), the protocol that moves email between servers, was standardized in **1982**. The internet was then a small, trusted network of universities and research centers. Encryption was not part of the design.

Encryption came later as an add-on called **STARTTLS** (RFC 3207, 2002). It lets two mail servers that start a plain-text conversation agree to "upgrade" the connection to an encrypted one. STARTTLS is **opportunistic**:

| Behavior | What it means in practice |
|---|---|
| 🤝 *"Do you support encryption?"* | The sending server asks. If the receiver says yes, they encrypt. |
| 🤷 *"No? Fine, I'll send it in plain text."* | If the receiver doesn't advertise STARTTLS, the sender **silently falls back** to clear text. |
| 🪪 *"Your certificate is expired/self-signed/for another domain? No problem."* | Most servers **don't validate** certificates on server-to-server SMTP, so any certificate is accepted. |

On a hostile network, opportunistic encryption gives very little protection. Anyone positioned between two mail servers can make the encryption disappear, and **neither side will notice**.

---

## ☠️ The attack MTA-STS stops: the STARTTLS downgrade

Picture a message travelling from a sender's provider to `@gerivan.me`. An attacker sits on the path: a compromised router, a malicious Wi-Fi hotspot inside a data center network, a rogue ISP, a hijacked BGP route, or a poisoned DNS answer.

```mermaid
sequenceDiagram
    autonumber
    participant S as 📤 Sending server
    participant A as 🦹 Attacker (Man-in-the-Middle)
    participant R as 📥 gerivan.me MX (Proton)

    S->>A: EHLO (connects to what it believes is the MX)
    A->>R: EHLO (relays the conversation)
    R-->>A: 250-STARTTLS (encryption offered)
    Note over A: The attacker STRIPS the STARTTLS line
    A-->>S: 250 OK (no encryption offered)
    S->>A: MAIL FROM / RCPT TO / DATA (in PLAIN TEXT)
    Note over A: 📖 Reads, copies or alters the message
    A->>R: Forwards the message so nobody suspects anything
```

This is a **STARTTLS downgrade attack**, also called *STRIPTLS*. The attacker can also redirect delivery to a **fake mail server** with a forged certificate. Because classic SMTP doesn't check certificates, the sender accepts it.

In both cases the result is the same:

- 🔓 **Confidentiality broken**: contracts, passwords, recovery links, invoices and personal data are read in transit.
- ✏️ **Integrity broken**: content, links or attachments can be **modified** before they reach the recipient.
- 👻 **No trace**: from the sender's and receiver's point of view, delivery "worked".

**MTA-STS exists to close this gap.**

---

## ⚙️ How MTA-STS works, step by step

MTA-STS, defined in **RFC 8461 (2018)**, applies to email the same idea that **HSTS** applies to websites. The domain publishes a firm statement: *"I always support TLS. Never accept anything less from me."*

The design rests on **two independent channels**, DNS and HTTPS. To defeat it, an attacker would have to compromise both, including breaking a publicly trusted web certificate.

```mermaid
flowchart TD
    A[📤 Sending server wants to deliver to user@gerivan.me] --> B{🔎 DNS lookup:<br/>_mta-sts.gerivan.me TXT}
    B -- "v=STSv1; id=..." found --> C[🌐 HTTPS fetch:<br/>mta-sts.gerivan.me/.well-known/mta-sts.txt]
    B -- not found --> Z[📨 Legacy opportunistic delivery]
    C --> D{🔐 Is the HTTPS certificate valid?}
    D -- no --> Z
    D -- yes --> E[📜 Policy cached for max_age seconds]
    E --> F{📬 Does the MX match an allowed 'mx:' entry<br/>AND present a valid TLS certificate?}
    F -- yes --> G[✅ Deliver over encrypted TLS]
    F -- no, mode: enforce --> H[⛔ Refuse delivery · send TLS-RPT report]
    F -- no, mode: testing --> I[⚠️ Deliver anyway · send TLS-RPT report]

    style G fill:#003d33,stroke:#00ffff,color:#e0ffff
    style H fill:#3d0014,stroke:#ff00aa,color:#e0ffff
    style I fill:#3d3300,stroke:#ffcc00,color:#e0ffff
```

1. **Discovery (DNS):** the sender looks up the TXT record `_mta-sts.gerivan.me`. Finding `v=STSv1` tells it that a policy exists. The `id` value tells it whether the policy has changed since the last visit.
2. **Retrieval (HTTPS):** the sender downloads the policy from `https://mta-sts.gerivan.me/.well-known/mta-sts.txt`. This request is protected by an ordinary, **publicly trusted web certificate**, which is what makes the policy hard to forge.
3. **Caching:** the policy is remembered for `max_age` seconds. A later attack on DNS can't erase a policy the sender already knows. This is the **Trust On First Use (TOFU)** principle.
4. **Enforcement:** for each delivery, the sender checks that the destination MX is **listed** in the policy, that it **supports TLS**, and that it presents a **valid certificate** matching its hostname.
5. **Reporting:** any failure is reported through **TLS-RPT** (RFC 8460), so the domain owner learns about problems or attacks instead of guessing.

---

## 📄 The policy file

Published at [`/.well-known/mta-sts.txt`](https://mta-sts.gerivan.me/.well-known/mta-sts.txt):

```text
version: STSv1
mode: enforce
mx: mail.protonmail.ch
mx: mailsec.protonmail.ch
max_age: 86400
```

| Field | Value | Meaning |
|---|---|---|
| `version` | `STSv1` | The only MTA-STS version defined so far. |
| `mode` | `enforce` | Senders **refuse** delivery when TLS, the certificate or the MX check fails, and report it. Active since **2026-12-30**, after 33 days in `testing` with the DNS and MX records matching the policy. |
| `mx` | `mail.protonmail.ch` | Primary mail exchanger authorized for `@gerivan.me` (Proton Mail). |
| `mx` | `mailsec.protonmail.ch` | Secondary/backup mail exchanger (Proton Mail). |
| `max_age` | `86400` | Senders cache this policy for **24 hours** (86,400 seconds). |

### 🎚️ The three modes

| Mode | Behavior | When to use |
|---|---|---|
| `none` | Policy withdrawn. Senders forget it. | Retiring MTA-STS cleanly. |
| `testing` | Deliver even on failure, but **report** it via TLS-RPT. | Observation phase: confirm nothing legitimate breaks (used here from 2026-11-27 to 2026-12-30). |
| `enforce` ← **current** | **Refuse** delivery if TLS or certificate validation fails. | Full protection against downgrade and MITM attacks. |

---

## 🧭 The DNS records behind it

Configured at the DNS provider (Porkbun) for `gerivan.me`:

| Type | Host | Value | Purpose |
|---|---|---|---|
| `TXT` | `_mta-sts.gerivan.me` | `v=STSv1; id=2026123001` | **Discovery record**: announces that a policy exists. The `id` must change every time the policy file changes, which tells senders to download it again. |
| `CNAME` | `mta-sts.gerivan.me` | `gerivanc.github.io` | Points the policy host to **GitHub Pages**, which serves the file over HTTPS. |
| `TXT` | `_smtp._tls.gerivan.me` | `v=TLSRPTv1; rua=mailto:…@gerivan.me, mailto:…@gerivan.me` | **TLS-RPT**: where to send daily reports about TLS delivery successes and failures. |

> 💡 **Tip:** the `id` field accepts up to 32 alphanumeric characters. Using a **date stamp** (`YYYYMMDDnn`) makes each policy revision easy to track and audit.

---

## 📊 TLS-RPT: the reporting channel

MTA-STS without reporting would be like a smoke detector with no alarm. **TLS-RPT (SMTP TLS Reporting, RFC 8460)** is the feedback loop. Participating senders (Google and Microsoft among them) send daily **JSON reports** that list:

- ✅ how many sessions were successfully encrypted;
- ❌ how many failed, and **why** (expired certificate, hostname mismatch, MX not in policy, STARTTLS not offered…);
- 🌍 which sending infrastructure saw the problem.

These reports make the move from `testing` to `enforce` a **decision based on evidence**: when the reports show zero failures for some weeks, the door can be locked. For `gerivan.me`, that door was locked on **2026-12-30**.

> ⚠️ **One record only.** The TLS-RPT TXT record must exist **once** per name. Two separate `_smtp._tls` TXT records are ambiguous, and receivers may ignore them. Several report addresses go **inside a single record**, separated by commas, each with its own `mailto:` prefix.

---

## 🛡️ Why this matters for email security

Email is still the **number one attack vector** on the internet. It carries phishing, business email compromise (BEC), credential theft and malware delivery. Most email defenses focus on **who** is sending. MTA-STS protects **the road itself**.

| Layer | Question answered | Protocol |
|---|---|---|
| 🪪 **Identity of the sending server** | *"Is this server allowed to send for this domain?"* | **SPF** |
| ✍️ **Integrity of the message** | *"Was this message signed by the domain and left untouched?"* | **DKIM** |
| ⚖️ **Domain policy** | *"What should happen to mail that fails SPF/DKIM?"* | **DMARC** |
| 🧵 **Chain of custody through forwarders** | *"Were the authentication results preserved across relays?"* | **ARC** |
| 🎨 **Brand trust in the inbox** | *"Can the inbox display the verified brand logo?"* | **BIMI** |
| 🚇 **Confidentiality in transit** | *"Will the message travel encrypted, to the right server, every time?"* | **MTA-STS + TLS-RPT** ← *this repo* |

Without MTA-STS, a domain can have perfect SPF, DKIM and DMARC and **still have its inbound mail read in transit**. Those three protocols authenticate the message. They don't encrypt the connection it travels on. MTA-STS fills that gap.

Concretely, MTA-STS:

- 🔒 **Makes TLS mandatory** for inbound mail instead of optional;
- 🪪 **Requires certificate validation**, so impostor mail servers can't take delivery;
- 🧭 **Pins the authorized MX hosts**, defeating DNS spoofing that redirects mail elsewhere;
- 🧠 **Remembers the rule** through caching, so it survives temporary DNS attacks;
- 📈 **Turns invisible failures into visible data** through TLS-RPT.

---

## 🖥️ Why this matters for Information Technology as a whole

MTA-STS is more than an email setting. It applies principles that run through modern IT and information security.

### 🧱 1. Defense in depth
No single control is enough. MTA-STS adds a **transport layer** to the identity layer (SPF/DKIM/DMARC) and the infrastructure layer (DNSSEC, CAA). If one layer fails, the others still hold.

### 🚫 2. Zero Trust networking
*"Never trust, always verify."* MTA-STS replaces the 1980s assumption that the network is friendly with **explicit verification** of every connection: TLS required, certificate checked, destination authorized.

### 🔗 3. Cross-protocol trust anchoring
The design deliberately ties **DNS** (discovery) to the **Web PKI** (HTTPS certificate). This is a good example of using an existing, well-audited trust system to secure an older protocol, without requiring DNSSEC everywhere.

### 📏 4. Policy as code, versioned and auditable
The policy lives in a **Git repository**. Every change has a commit, a timestamp, an author and a diff. This is **governance and traceability**, the same discipline required by records management, ISO/IEC 27001 controls and internal audit.

### 📊 5. Observability and data-driven decisions
TLS-RPT turns security into **measurable telemetry**. The move from `testing` to `enforce` follows the same cycle used across IT operations: *observe → measure → decide → enforce*.

### ⚖️ 6. Compliance and data protection
Laws such as Brazil's **LGPD** and Europe's **GDPR** require appropriate technical measures to protect personal data, **including data in transit**. Encrypting email transport is one of those measures. It also follows guidance such as **NIST SP 800-177 Rev. 1 (Trustworthy Email)**, which covers SMTP transport security.

### 💸 7. Maximum protection at near-zero cost
This entire control runs on a **free GitHub Pages site**, two DNS records and one five-line text file. It shows that strong security doesn't always need an expensive appliance. Often it needs **knowledge, method and persistence**.

---

## 🏰 The complete email defense stack of gerivan.me

```
                 ┌──────────────────────────────────────────────┐
                 │            🏰  gerivan.me  FORTRESS           │
                 └──────────────────────────────────────────────┘
   ┌──────────────┬──────────────┬──────────────┬──────────────┬──────────────┐
   │     SPF      │     DKIM     │    DMARC     │   MTA-STS    │   TLS-RPT    │
   │    -all      │   Proton     │  p=reject    │  STSv1 /     │  daily JSON  │
   │  hard fail   │  selectors   │  spoofing    │  TLS forced  │  telemetry   │
   │              │ (weak key    │  rejected    │  MX pinned   │              │
   │              │   removed)   │              │              │              │
   ├──────────────┴──────────────┴──────────────┴──────────────┴──────────────┤
   │   DNSSEC (signed zone)   ·   CAA (Let's Encrypt only)   ·   HTTPS forced    │
   └─────────────────────────────────────────────────────────────────────────┘
```

| Control | Status | Defends against |
|---|---|---|
| **SPF** `-all` | ✅ Hardened | Unauthorized servers sending as `@gerivan.me` |
| **DKIM** (Proton) | ✅ Active, weak 1024-bit key removed | Message tampering and forgery |
| **DMARC** `p=reject` | ✅ Maximum policy | Domain spoofing and phishing in my name |
| **MTA-STS** | ✅ Enforced (`enforce`) | STARTTLS downgrade, MITM, rogue MX |
| **TLS-RPT** | ✅ Unified single record | Silent transport failures |
| **DNSSEC** | ✅ Chain validated | DNS cache poisoning and forged answers |
| **CAA** | ✅ Restricted to Let's Encrypt | Unauthorized certificate issuance |

---

## 📈 The journey: from grade C to A+

This repository is the final step of a domain hardening effort, audited end to end by **[🛰️ DOMAIN X-RAY · url-status](https://url-status.gerivan.me/)**:

```
 C ·  70/100  ██████████████░░░░░░  Initial scan: typo in DMARC, 1024-bit DKIM key, no DNSSEC, no CAA, no MTA-STS
 A ·  93/100  ██████████████████▋░  DMARC fixed to p=reject, SPF -all, DNSSEC on, CAA restricted, DKIM cleaned
 A+·  95/100  ███████████████████░  "Fortress-grade configuration": 0 warnings, 0 critical
 A+·  99/100  ███████████████████▊  MTA-STS + TLS-RPT published from this repository ← 🚀
```

The last point, to reach 100/100, would be **BIMI**. That requires a registered trademark and a verified mark certificate, which is optional for a personal domain.

---

## 🗂️ Repository structure

```
mta-sts.gerivan.me/
├── .github/
│   ├── ISSUE_TEMPLATE/         # Bug report, general issue and template chooser
│   └── workflows/              # Repository automation
├── docs/                       # 📢 GitHub Pages publishing source
│   ├── .nojekyll               # Disables Jekyll so ".well-known" is NOT ignored
│   ├── .well-known/
│   │   └── mta-sts.txt         # 🔐 THE policy read by mail servers worldwide
│   ├── fonts/                  # Self-hosted Orbitron + JetBrains Mono (SIL OFL)
│   ├── CNAME                   # Custom domain: mta-sts.gerivan.me
│   ├── index.html              # 🛰️ Gateway page (generated, do not edit)
│   └── site.webmanifest        # Web app manifest + icons
├── src/
│   ├── index.src.html          # Gateway page source (edit this one)
│   └── build.py                # Rebuilds docs/index.html and its CSP hashes
├── CHANGELOG.md                # History of changes (Keep a Changelog + SemVer)
├── CONTRIBUTING.md             # How to contribute
├── LICENSE                     # MIT License
├── MTA-STSCALCULATION.md       # Calculation methodology (id, max_age, X-Ray grade)
├── README.md                   # You are here
├── RELEASE.md                  # Release notes and release checklist
└── SECURITY.md                 # Security policy and private reporting
```

### 🛰️ The gateway page (`docs/index.html`)
Opening the root of the subdomain shows a page in the **cyber visual identity** of the portfolio: dark background, cyan neon, Orbitron and JetBrains Mono fonts, with cyber and light themes. It explains the attack MTA-STS stops, runs a **Live check** of the policy, the `_mta-sts` and `_smtp._tls` records and the MX hosts, and links to the DOMAIN X-RAY dashboard.

It keeps a **strict, hash-pinned Content Security Policy**: `default-src 'none'`, scripts and styles allowed only by their `sha256` hash, `connect-src` limited to the page itself and the DNS-over-HTTPS resolvers `cloudflare-dns.com` and `dns.google`, `base-uri 'none'` and `form-action 'none'`. Fonts and icons are self-hosted; there are no analytics, cookies or CDNs. The page is generated from `src/index.src.html` by `src/build.py`, which recomputes the hashes.

---

## 🧪 Field notes: lessons learned on GitHub Pages

Publishing a file inside a **dot-folder** on GitHub Pages has pitfalls. These notes may save another engineer an afternoon:

| # | Symptom | Root cause | Fix |
|---|---|---|---|
| 1 | `404` on `/.well-known/mta-sts.txt` | Pages was publishing from `/docs`, but `.well-known/` was at the **repository root**. | Keep the publishing source and the file in the **same tree**: `docs/.well-known/mta-sts.txt`. |
| 2 | Folder silently missing from the published site | **Jekyll ignores folders that start with a dot.** | Add an empty **`.nojekyll`** file at the root of the publishing source (`docs/`). |
| 3 | Still `404` after the fixes | The file had been created as `well-knownmta-sts.txt` (**one flat file**, no folder). | In GitHub, *Add file → Create new file* and type **`.well-known/mta-sts.txt`**. The slash creates the folder. |
| 4 | TLS-RPT not recognized | **Two TXT records** existed for `_smtp._tls`. | Merge them into **one** record with comma-separated `mailto:` addresses. |
| 5 | Policy changes not picked up | The DNS `id` stayed the same. | **Bump the `id`** in `_mta-sts` every time `mta-sts.txt` changes. |
| 6 | Visitors land on a bare `404` at the subdomain root | Nothing was published at `/`. | Add a secure `index.html` gateway (see above). |

---

## 🔍 How to verify it yourself

**1. Discovery record (DNS):**
```bash
dig +short TXT _mta-sts.gerivan.me
# "v=STSv1; id=2026123001"
```

**2. Policy file (HTTPS):**
```bash
curl -s https://mta-sts.gerivan.me/.well-known/mta-sts.txt
# version: STSv1
# mode: enforce
# mx: mail.protonmail.ch
# mx: mailsec.protonmail.ch
# max_age: 86400
```

**3. Reporting record (TLS-RPT):**
```bash
dig +short TXT _smtp._tls.gerivan.me
```

**4. MX hosts match the policy:**
```bash
dig +short MX gerivan.me
```

**5. Full audit with a single click:**
👉 Run a complete scan in **[🛰️ DOMAIN X-RAY · url-status](https://url-status.gerivan.me/)**. It checks SPF, DKIM, DMARC, MTA-STS, TLS-RPT, DNSSEC, CAA, BIMI, subdomains and more, and returns a security grade.

---

## 🗺️ Roadmap

- [x] Publish the MTA-STS policy in `testing` mode
- [x] Unify the TLS-RPT record for multiple mailboxes
- [x] Secure gateway page with strict CSP, live check and link to DOMAIN X-RAY
- [x] Observe the policy in `testing` for several weeks (33 days: 2026-11-27 → 2026-12-30)
- [x] Promote the policy to **`mode: enforce`** and bump the DNS `id` (2026-12-30)
- [ ] Raise `max_age` to **604800** (1 week) or more for stronger caching protection
- [ ] Evaluate **BIMI** for the last point to 100/100

---

## 🛰️ DOMAIN X-RAY · url-status

<div align="center">

| | |
|:---:|:---|
| 🛰️ | **[DOMAIN X-RAY · url-status](https://url-status.gerivan.me/)**: the live dashboard |
| 💻 | **[github.com/gerivanc/url-status](https://github.com/gerivanc/url-status)**: the source code |
| 🔐 | **[mta-sts.gerivan.me](https://mta-sts.gerivan.me/)**: this policy host and its gateway page |

</div>

**DOMAIN X-RAY** is the domain intelligence tool in my portfolio. You type a domain or subdomain, and it X-rays it in real time: DNS resolution, reachability, email authentication (SPF/DKIM/DMARC), transport security (MTA-STS/TLS-RPT), DNSSEC validation, CAA, subdomain exposure, with a final security grade.

It is the tool that found every gap in `gerivan.me` and measured every fix, all the way to **A+**. This repository exists because DOMAIN X-RAY pointed out that MTA-STS was missing.

> 🧭 *Audit with DOMAIN X-RAY → fix → scan again. Security you can measure.*

---

## 📊 MTA-STS Calculation Methodology

The numbers behind this deployment:
1. the policy `id` (`YYYYMMDDnn`, changed every time the policy file changes);
2. the `max_age` cache window (24 hours today, 7 days planned);
3. how a sender matches the MX hosts and what each `mode` does on failure;
4. the TLS-RPT failure-rate rule for moving from `testing` to `enforce`;
5. how MTA-STS and TLS-RPT add ≈ 3.5 points to the DOMAIN X-RAY grade, up to **A+ · 99/100**.

See the [MTA-STSCALCULATION.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/MTA-STSCALCULATION.md) for details.

---

## 🤝 Contributing
Contributions are welcome! Please follow the guidelines in [CONTRIBUTING.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/CONTRIBUTING.md).

---

## 📝 Release Notes
See the [RELEASE.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/RELEASE.md) for the current release notes and the checklist for publishing a policy change.

---

## 📢 Reporting Issues
To report a bug, suggest an improvement or ask a question:
1. Go to the [Issues tab](https://github.com/gerivanc/mta-sts.gerivan.me/issues).
2. Click **New issue**.
3. Choose [**Bug Report**](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/.github/ISSUE_TEMPLATE/bug_report.md) or [**General Issue**](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/.github/ISSUE_TEMPLATE/issue_template.md).

---

## 🛡️ Security
For security vulnerabilities, follow the process in [SECURITY.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/SECURITY.md) instead of opening a public issue.

---

## 📅 Changelog
See the [CHANGELOG.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/CHANGELOG.md) for a detailed history of changes to this project.

---

## 📚 References

- **RFC 8461**: SMTP MTA Strict Transport Security (MTA-STS) · <https://datatracker.ietf.org/doc/html/rfc8461>
- **RFC 8460**: SMTP TLS Reporting (TLS-RPT) · <https://datatracker.ietf.org/doc/html/rfc8460>
- **RFC 3207**: SMTP Service Extension for Secure SMTP over TLS (STARTTLS) · <https://datatracker.ietf.org/doc/html/rfc3207>
- **RFC 6797**: HTTP Strict Transport Security (HSTS), the web counterpart that inspired MTA-STS · <https://datatracker.ietf.org/doc/html/rfc6797>
- **NIST SP 800-177 Rev. 1**: Trustworthy Email · <https://csrc.nist.gov/pubs/sp/800/177/r1/final>
- **GitHub Docs**: Configuring a publishing source for GitHub Pages · <https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site>

---

## 📝 License & author

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for the full text.

<div align="center">

**Gerivan Costa dos Santos**
*Librarian · Cybersecurity author & developer · Python · C++ · Java*

[🌐 gerivan.me](https://gerivan.me/) · [🛰️ DOMAIN X-RAY](https://url-status.gerivan.me/) · [💻 GitHub @gerivanc](https://github.com/gerivanc)

🛰️ This project [gerivan.me](https://gerivan.me/) · [@gerivanc](https://github.com/gerivanc) is the Core of the Ecosystem · [STRUCTURA](https://structura01.github.io/structura/index.html) · [@structura01](https://github.com/structura01) is its Satellite in orbit

**© 2026 STRUCTURA · GERIVAN COSTA DOS SANTOS · All rights reserved** · *Secured by MTA-STS & TLS-RPT* 🔐

</div>
