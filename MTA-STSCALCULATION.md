# 🔐 MTA-STS · gerivan.me · Calculation Methodology

This document explains the numbers behind the MTA-STS deployment of `gerivan.me`: how the policy `id` is built, how long senders keep the policy (`max_age`), how a sender decides whether a mail server is allowed, when the policy can move from `testing` to `enforce`, and how much MTA-STS and TLS-RPT add to the security grade measured by [**🛰️ DOMAIN X-RAY · url-status**](https://url-status.gerivan.me/).

References: [RFC 8461 (MTA-STS)](https://datatracker.ietf.org/doc/html/rfc8461) · [RFC 8460 (TLS-RPT)](https://datatracker.ietf.org/doc/html/rfc8460).

---

## 1️⃣ The Policy `id`

The TXT record `_mta-sts.gerivan.me` carries an `id` that tells senders whether the policy changed. RFC 8461 §3.1 allows **1 to 32 letters and digits**; any change of value means "download the policy again".

This project uses a date stamp plus a daily counter:

```text
id = YYYYMMDD + nn          (nn = 01, 02, … for each change on the same day)

2026112701  →  2026-11-27, first revision of the day   (mode: testing)
2026123001  →  2026-12-30, first revision of the day   (mode: enforce · current)
```

| Property | Value |
|---|---|
| Length | 10 characters (limit: 32) |
| Changes per day | up to 99 |
| Rule | the `id` must change **every time** `mta-sts.txt` changes, and only **after** the new file is live |

> ⚠️ If the file changes but the `id` does not, senders that already know the policy keep the old version until their cache expires (see `max_age` below).

---

## 2️⃣ The Cache Window: `max_age`

After a sender fetches the policy, it keeps it for `max_age` seconds. RFC 8461 §3.2 caps the value at **31,557,600 s (about one year)**.

```text
current : max_age = 86400    →  86400 / 3600 = 24 hours
planned : max_age = 604800   →  604800 / 86400 = 7 days
```

The cache window works in both directions:

| Effect | With 86400 (24 h) | With 604800 (7 days) |
|---|---|---|
| **Protection**: how long a known policy survives an attacker who blocks or forges DNS / the policy host | up to 24 h | up to 7 days |
| **Change delay**: worst case for a sender that misses the new `id` to keep using an old policy | up to 24 h | up to 7 days |

A short value is safer while the policy is in `testing` or has just moved to `enforce` (the case of `gerivan.me` since 2026-12-30); a longer one gives stronger protection once `enforce` is stable.

---

## 3️⃣ How a Sender Applies the Policy

For each delivery to `@gerivan.me`, a compliant sender checks the MX host it is about to use:

```text
allowed = (MX host matches an "mx:" line of the policy)
        AND (MX host offers STARTTLS)
        AND (MX certificate is valid and matches the host name)
```

- **Matching** is by exact host name, or by a wildcard such as `*.example.com`, which covers exactly one label on the left (RFC 8461 §4.1).
- The current policy lists `mail.protonmail.ch` and `mailsec.protonmail.ch`, which must match the MX records of `gerivan.me`.

| `allowed` | `mode: testing` (2026-11-27 → 2026-12-30) | `mode: enforce` (current) |
|---|---|---|
| true | deliver over TLS | deliver over TLS |
| false | deliver anyway, **report** via TLS-RPT | **do not deliver** to that host, report via TLS-RPT |

---

## 4️⃣ From `testing` to `enforce`: the TLS-RPT Decision

TLS-RPT reports arrive as JSON, usually one per sending organisation per day. Each report counts successful and failed TLS sessions. The figure to watch is the **failure rate**:

```text
failure rate = failed sessions / (successful sessions + failed sessions) × 100
```

The rule this project follows before moving to `enforce`:

1. collect reports for **at least 4 weeks**;
2. the failure rate must be **0%** for the two Proton MX hosts (any failure is investigated first: certificate, MX list, STARTTLS);
3. then publish `mode: enforce`, bump the `id` and, after another stable period, raise `max_age` to `604800`.

The move to `enforce` changes what senders do with failures, so it is released as a **MAJOR** version (2.0.0).

**Applied to gerivan.me:** the policy stayed in `testing` for **33 days** (2026-11-27 → 2026-12-30), the MX records matched the `mx:` lines, and `mode: enforce` went live on **2026-12-30** with `id=2026123001` ([v2.0.0](https://github.com/gerivanc/mta-sts.gerivan.me/releases/tag/v2.0.0)). The next step is raising `max_age` to `604800`.

---

## 5️⃣ Contribution to the DOMAIN X-RAY Grade

DOMAIN X-RAY grades a domain with a weighted average of its checks (full scoring method in the [DOMAIN X-RAY repository](https://github.com/gerivanc/url-status)):

```text
score = round( Σ(w × v) / Σ(w) × 100 )
```

The two checks published from this repository apply only to domains that receive mail:

| Check | Query | Passes when | Weight `w` | Value `v` |
|---|---|---|---|---|
| **MTA-STS** | `_mta-sts.<domain>` TXT | a record starts with `v=STSv1` | **0.6** | 1 enabled · 0.3 not set |
| **TLS-RPT** | `_smtp._tls.<domain>` TXT | a record starts with `v=TLSRPTv1` | **0.4** | 1 enabled · 0.3 not set |

### The arithmetic for gerivan.me

Checks that apply to `gerivan.me` (apex domain with website and mail):

| Category | Checks (weight) | Subtotal |
|---|---|---|
| DNS | NS redundancy (1.5) · NS diversity (0.6) · DNSSEC (2) · CAA (1) | 5.1 |
| Web | IPv6 (0.5) · HTTPS (2) · `www` host (0.5) | 3.0 |
| Registry | Expiry (1.5) · Transfer lock (1) | 2.5 |
| Email | SPF (2) · DMARC (2) · DKIM (1.5) · **MTA-STS (0.6)** · **TLS-RPT (0.4)** · BIMI (0.2) | 6.7 |
| Attack surface | Subdomain takeover (2.5) | 2.5 |
| **Total** | `Σw` | **19.8** |

*(HTTP/3, weight 0.25, is counted only when an HTTPS record advertises it, so it is left out here.)*

```text
Before this repository
  MTA-STS not set : 0.6 × (1 − 0.3) = 0.42
  TLS-RPT not set : 0.4 × (1 − 0.3) = 0.28
  BIMI    not set : 0.2 × (1 − 0.5) = 0.10
                                      0.80  →  0.80 / 19.8 × 100 ≈ 4.0 points lost

After this repository (v1.0.0, 2026-11-27)
  BIMI    not set : 0.2 × (1 − 0.5) = 0.10  →  0.10 / 19.8 × 100 ≈ 0.5 point lost
  score = round( (19.8 − 0.10) / 19.8 × 100 ) = round(99.49) = 99   →   A+
```

MTA-STS and TLS-RPT together are worth **≈ 3.5 points** (0.70 / 19.8). The last half point is **BIMI**, which most inbox providers only display with a Verified Mark Certificate (a registered trademark is required), so it is optional for a personal domain.

| Step | Grade | What changed |
|---|---|---|
| Initial scan | C · 70/100 | Typo in DMARC, 1024-bit DKIM key, no DNSSEC, no CAA, no MTA-STS |
| Hardening | A · 93/100 | DMARC `p=reject`, SPF `-all`, DNSSEC on, CAA restricted, DKIM cleaned |
| Fortress | A+ · 95/100 | 0 warnings, 0 critical |
| **This repository** | **A+ · 99/100** | **MTA-STS + TLS-RPT published** |
| Optional | A+ · 100/100 | BIMI |

### ⚠️ What the grade does *not* measure

The grade reads only the DNS discovery records. It does not download `/.well-known/mta-sts.txt`, so `mode: testing` and `mode: enforce` get the **same score**, and a missing file or a wrong `mx:` line is **not** detected. Sections 1–4 above, the [verification steps in RELEASE.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/RELEASE.md#-verify-the-release) and the gateway page's Live check cover that gap.

---

## 6️⃣ The Gateway Live Check

The gateway page at [mta-sts.gerivan.me](https://mta-sts.gerivan.me/) runs its own check in the browser (press <kbd>R</kbd> to run it again):

1. fetches `/.well-known/mta-sts.txt` from its own origin and reads `mode` and the `mx:` lines;
2. reads `_mta-sts.gerivan.me` over DNS-over-HTTPS and requires **exactly one** `v=STSv1` record (two or more are flagged as *ambiguous*), then shows its `id`;
3. reads `_smtp._tls.gerivan.me` and requires **exactly one** `v=TLSRPTv1` record, shown with the addresses masked (`mailto:…@`);
4. reads the MX records of `gerivan.me` and reports **MATCH** only when every MX host is listed in the policy.

DNS-over-HTTPS goes to `cloudflare-dns.com`, with `dns.google` as fallback; these are the only external hosts its CSP allows.

---

#### Copyright © 2026 Gerivan Costa dos Santos
