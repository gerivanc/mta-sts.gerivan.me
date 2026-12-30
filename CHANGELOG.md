# Changelog

[![Keep a Changelog](https://img.shields.io/badge/Keep%20a%20Changelog-1.0.0-orange)](https://keepachangelog.com/en/1.0.0/)
[![Semantic Versioning](https://img.shields.io/badge/Semantic%20Versioning-2.0.0-blue)](https://semver.org/spec/v2.0.0.html)

All notable changes to the 🔐 **MTA-STS · gerivan.me** project are documented in this file. This project adheres to the [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) standard, which gives a structured, human-readable record of what was added, changed or fixed in each release. It also follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html) (MAJOR.MINOR.PATCH):

- **MAJOR**: a breaking change to the policy for senders, such as moving `mode` to `enforce` or replacing the mail provider in the `mx:` lines;
- **MINOR**: new features in the gateway page or new published files;
- **PATCH**: fixes and documentation.

> 🧭 Policy changes are also tracked by the DNS discovery `id` (`_mta-sts.gerivan.me`, format `YYYYMMDDnn`). Each entry below records the `id` in force.

---

## [Unreleased]

### Planned
- After a stable period in `enforce`, raise `max_age` to `604800` (7 days) and bump the DNS `id`.
- Remove the starter workflows `.github/workflows/blank.yml` and `manual.yml`, which only print sample messages.

---

## [2.0.0] - 2026-12-30

**Policy `id`:** `2026123001` · **Mode:** `enforce`

### Changed
- **Policy promoted from `testing` to `enforce`** in `docs/.well-known/mta-sts.txt`, after 33 days in `testing` (2026-11-27 → 2026-12-30) with the MX records of `gerivan.me` matching the `mx:` lines. Senders now **refuse** delivery when TLS, the certificate or the MX check fails, and report it through TLS-RPT. `max_age` stays at `86400` for now.
- DNS discovery record `_mta-sts.gerivan.me` moved to `v=STSv1; id=2026123001`, published only after the new policy file was live.
- Gateway page: policy mode chip, policy file and table, the **CURRENT** badge (now on ENFORCE), the flowchart scenario labels, the email defense pillar and the roadmap now show `enforce`; the Live check reports `ENFORCE · EXPECTED` and treats `testing` as a warning.
- `README.md`, `RELEASE.md`, `SECURITY.md` and `MTA-STSCALCULATION.md` describe `enforce` as the current mode.
- Footer of the page and README follow the ecosystem standard: @gerivanc is the Core, STRUCTURA its satellite; the "Code with purpose…" motto was removed.

### Added
- `/.well-known/security.txt` (RFC 9116), published on 2026-12-19.

---

## [1.2.0] - 2026-12-08

**Policy `id`:** `2026112701` (unchanged) · **Mode:** `testing`

### Added
- `SECURITY.md`: private reporting (e-mail and GitHub security advisories), scope table, supported versions, best practices and gateway page hardening.
- `CONTRIBUTING.md`: setup, repository layout, gateway page rules (`src/index.src.html` → `src/build.py` → `docs/index.html`) and testing checklist.
- `CHANGELOG.md`: this file, rebuilt from the Git history.
- `RELEASE.md`: release notes for 1.2.0 and the step-by-step checklist for publishing a policy change.
- `MTA-STSCALCULATION.md`: calculation methodology — policy `id` format, `max_age` cache window, MX matching, the TLS-RPT failure-rate rule for `enforce`, and how MTA-STS and TLS-RPT took `gerivan.me` to A+ · 99/100 in DOMAIN X-RAY.
- `README.md`: links to the new documents (calculation methodology, contributing, release notes, issues, security, changelog), updated repository structure, and the gateway page described as it is since 1.1.0 (hash-pinned CSP, live check, link to DOMAIN X-RAY instead of an automatic redirect).
- Issue templates in `.github/ISSUE_TEMPLATE/`: `bug_report.md`, `issue_template.md` and `config.yml` (blank issues disabled, private security link).

### Unchanged
- Policy file, DNS records and gateway page are identical to 1.1.0.

---

## [1.1.0] - 2026-11-29

**Policy `id`:** `2026112701` · **Mode:** `testing`

### Added
- New **gateway page** "MTA-STS · gerivan.me — Encrypted Mail Transport Gateway": animated encrypted-tunnel diagram, the STARTTLS downgrade story, how MTA-STS works, the domain's email defense stack, and a link to DOMAIN X-RAY.
- **Live check** (<kbd>R</kbd> to re-run): the page fetches its own policy file and queries `_mta-sts`, `_smtp._tls` and the MX records of `gerivan.me` through DNS-over-HTTPS (Cloudflare, with Google as fallback); it flags missing or duplicated records and MX hosts not listed in the policy, and masks TLS-RPT addresses.
- Cyber and light **themes**, with the choice saved in `localStorage`.
- `src/index.src.html` (page source) and `src/build.py`, which rebuilds `docs/index.html` and recomputes the CSP `sha256` hashes.
- **Self-hosted fonts** in `docs/fonts/`: Orbitron (400/700/900) and JetBrains Mono (400/600/700), with their SIL OFL license files.
- Icons and web app manifest: `favicon.svg`, `favicon.ico`, `favicon-96x96.png`, `apple-touch-icon.png`, `web-app-manifest-192x192.png`, `web-app-manifest-512x512.png`, `site.webmanifest`.

### Changed
- Content-Security-Policy moved from a script-free page to **hash-pinned** scripts and style: `default-src 'none'`, `connect-src` limited to `cloudflare-dns.com` and `dns.google`, `base-uri 'none'`, `form-action 'none'`, `upgrade-insecure-requests`.

---

## [1.0.0] - 2026-11-27

**Policy `id`:** `2026112701` · **Mode:** `testing`

### Added
- MTA-STS policy (RFC 8461) at `docs/.well-known/mta-sts.txt`: `version: STSv1`, `mode: testing`, `mx: mail.protonmail.ch`, `mx: mailsec.protonmail.ch`, `max_age: 86400`.
- DNS: `_mta-sts.gerivan.me` TXT `v=STSv1; id=2026112701`, `mta-sts.gerivan.me` CNAME to GitHub Pages, and a single merged TLS-RPT record (RFC 8460) at `_smtp._tls.gerivan.me`.
- GitHub Pages publishing from `docs/` with the custom domain `mta-sts.gerivan.me` (`CNAME`).
- First gateway page `docs/index.html` with a strict CSP and a meta refresh to [DOMAIN X-RAY](https://url-status.gerivan.me/).
- `README.md` with the full explanation of MTA-STS, TLS-RPT, field notes and roadmap; MIT `LICENSE`.

### Fixed
- `404` on the policy: the file was first created as a flat `well-knownmta-sts.txt`; it was moved to the `docs/.well-known/` folder.
- Jekyll ignoring the dot-folder: added `docs/.nojekyll`.
- Removed the extra Pages deployment workflow (`static.yml`); the site is published directly from `docs/`.

### Result
- DOMAIN X-RAY grade for `gerivan.me`: **A+ · 99/100** (only BIMI missing).

---

[Unreleased]: https://github.com/gerivanc/mta-sts.gerivan.me/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/gerivanc/mta-sts.gerivan.me/compare/v1.2.0...v2.0.0
[1.2.0]: https://github.com/gerivanc/mta-sts.gerivan.me/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/gerivanc/mta-sts.gerivan.me/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/gerivanc/mta-sts.gerivan.me/releases/tag/v1.0.0

---

#### Copyright © 2026 Gerivan Costa dos Santos
