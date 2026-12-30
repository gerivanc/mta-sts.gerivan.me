# Security Policy for MTA-STS · gerivan.me

We take security seriously in the **MTA-STS · gerivan.me** project. This repository publishes the policy that forces every email headed for `@gerivan.me` to travel over verified TLS, so a flaw here can weaken the mail transport security of the whole domain. This document explains how to report vulnerabilities and how they are handled.

---

## 🔒 Reporting a Vulnerability

If you discover a security vulnerability in **MTA-STS · gerivan.me**, please report it privately to ensure responsible disclosure. Do not create a public issue for security-related matters.

- **How to Report**:
  - Email the maintainer at [ask@gerivan.me](mailto:ask@gerivan.me) with a detailed description of the vulnerability, or open a [private security advisory](https://github.com/gerivanc/mta-sts.gerivan.me/security/advisories/new) on GitHub.
  - Include steps to reproduce, potential impact, and any suggested fixes (for DNS or policy problems, the output of `dig` / `curl` is the best evidence).
  - Use the subject line: `[Security Vulnerability] MTA-STS gerivan.me`.

- **What to Expect**:
  - We will acknowledge receipt of your report within 48 hours.
  - We will investigate and provide updates on the resolution process.
  - If the vulnerability is confirmed, we will fix it and publish a new release as soon as possible.
  - We will credit you (if desired) in the release notes or changelog, unless you prefer to remain anonymous.

---

## 🎯 Scope

| In scope | Out of scope |
|---|---|
| The policy file [`/.well-known/mta-sts.txt`](https://mta-sts.gerivan.me/.well-known/mta-sts.txt) (wrong `mx`, wrong `mode`, malformed syntax, stale content) | The Proton Mail infrastructure behind `mail.protonmail.ch` / `mailsec.protonmail.ch` (report to [Proton](https://proton.me/security)) |
| The DNS records that support it: `_mta-sts` (TXT), `mta-sts` (CNAME), `_smtp._tls` (TLS-RPT) | GitHub Pages itself and its TLS termination (report to [GitHub](https://bounty.github.com/)) |
| The gateway page [`docs/index.html`](https://mta-sts.gerivan.me/) and its build script `src/build.py` (CSP bypass, XSS, injected content, unsafe third-party requests) | Denial-of-service or volumetric testing against the site or the mail servers |
| Anything that lets a third party change what senders receive from `mta-sts.gerivan.me` | Social engineering of the maintainer |

> ⚠️ Please do **not** send test messages that try to downgrade or intercept real mail to `@gerivan.me`. A description of the weakness is enough.

---

## 🛡️ Supported Versions

The following versions of **MTA-STS · gerivan.me** are currently supported with security updates:

| Version | Supported          | End-of-Life Date          |
|---------|--------------------|---------------------------|
| 2.0.0   | :white_check_mark: | TBD (Est. December 2027)  |
| 1.2.0   | :x:                | Superseded by 2.0.0 — the policy moved from `testing` to `enforce` |
| 1.1.0   | :x:                | Superseded by 1.2.0 |
| < 1.1.0 | :x:                | -                         |

Only the **live site** matters in practice: [mta-sts.gerivan.me](https://mta-sts.gerivan.me/) always serves the `main` branch, and mail servers always fetch the current policy. Version 1.0.0 (the first gateway page, with a plain meta refresh) is no longer served.

---

## 📊 Security Best Practices

To keep the MTA-STS deployment of `gerivan.me` (or your own) safe:
- **Bump the DNS `id`** in `_mta-sts.gerivan.me` every time `mta-sts.txt` changes. Without a new `id`, senders keep the cached policy until `max_age` expires.
- **Keep the `mx:` lines in sync with the real MX records.** In `enforce` mode, a mail host missing from the policy will have its mail refused.
- **Use `testing` only as an observation phase** (here: 33 days, 2026-11-27 → 2026-12-30), then move to `enforce` — the current mode of `gerivan.me` since 2026-12-30 — and later raise `max_age` (604800 or more). In `enforce`, a mistake in the `mx:` lines blocks real mail, so check them against `dig MX` before every change.
- **Publish only one TLS-RPT record** (`_smtp._tls`), with several `mailto:` addresses separated by commas.
- **Edit `src/index.src.html`, never `docs/index.html`**, and rebuild with `python3 src/build.py`, so the CSP `sha256` hashes always match the inline code.
- Keep the domain protected by **DNSSEC** and **CAA**, and protect the registrar, DNS and GitHub accounts with **FIDO2 security keys or 2FA**: whoever controls them controls the policy.

---

## 🌐 Gateway Page Hardening (since 1.1.0)

- **Hash-pinned Content-Security-Policy**: `default-src 'none'`; scripts and styles are allowed only by their `sha256` hash, computed by `src/build.py`. No inline `style=""` attributes, `base-uri 'none'`, `form-action 'none'` and `upgrade-insecure-requests`.
- **Only two external endpoints**: the *Live check* queries public DNS-over-HTTPS resolvers (`cloudflare-dns.com` and `dns.google`) directly from your browser. Nothing else leaves the page — no analytics, no cookies, no CDNs.
- **Self-hosted fonts** (Orbitron and JetBrains Mono, SIL Open Font License) in `docs/fonts/`.
- **Report addresses are masked**: TLS-RPT `mailto:` addresses shown by the live check are displayed as `mailto:…@`.
- The only data stored in the browser is the theme preference (`localStorage`).
- **Security contact file**: [`/.well-known/security.txt`](https://mta-sts.gerivan.me/.well-known/security.txt) (RFC 9116) points to this policy.

---

## 📬 Contact

For questions or further assistance, reach out to [ask@gerivan.me](mailto:ask@gerivan.me).

Thank you for helping keep **MTA-STS · gerivan.me** secure! 🔐📨

---

#### Copyright © 2026 Gerivan Costa dos Santos
