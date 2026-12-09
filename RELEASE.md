# MTA-STS · gerivan.me v1.2.0

**Release Date:** December 8th, 2026

Released on 	2026/11/27

Last updated 	2026/12/08

Live Gateway 	[mta-sts.gerivan.me](https://mta-sts.gerivan.me/)

Policy File 	[/.well-known/mta-sts.txt](https://mta-sts.gerivan.me/.well-known/mta-sts.txt)

Audited by 	[🛰️ DOMAIN X-RAY · url-status](https://url-status.gerivan.me/)

Publisher 	[gerivanc](https://github.com/gerivanc/)

Contact 	[ask@gerivan.me](mailto:ask@gerivan.me)

Changelog [Changelog](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/CHANGELOG.md)

Release Notes [RELEASE.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/RELEASE.md)

Reporting Issues	[Report a](https://github.com/gerivanc/mta-sts.gerivan.me/issues/new/choose)

---

## 📋 Overview
**🔐 MTA-STS · gerivan.me** v1.2.0 is now available! This is a **governance release**: the repository now has the same documentation set as the other projects in the portfolio (security policy, contribution guide, changelog, release notes, calculation methodology and issue templates). The policy served to mail servers, the DNS records and the gateway page are **unchanged** from v1.1.0.

---

## ✨ What's New
- **SECURITY.md**: private reporting by e-mail or GitHub security advisory, a scope table (policy, DNS, gateway page) and deployment best practices.
- **CONTRIBUTING.md**: repository layout, the `src/index.src.html` → `src/build.py` → `docs/index.html` workflow and a testing checklist.
- **CHANGELOG.md**: the project history since 2026-11-27, rebuilt from Git, with the policy `id` and mode of each version.
- **MTA-STSCALCULATION.md**: the policy `id` format, the `max_age` cache window, how senders match MX hosts, the TLS-RPT rule for moving to `enforce`, and the DOMAIN X-RAY arithmetic behind A+ · 99/100.
- **README.md**: links to every new document, an updated repository structure and an accurate description of the gateway page.
- **Issue templates**: bug report, general issue and a chooser with a private security link (blank issues disabled).

### 🔁 Unchanged from v1.1.0
- Policy: `version: STSv1` · `mode: testing` · `mx: mail.protonmail.ch` · `mx: mailsec.protonmail.ch` · `max_age: 86400`.
- DNS discovery `id`: `2026112701`.
- Gateway page, CSP hashes, fonts and icons.

---

## 📄 Current Policy

```text
version: STSv1
mode: testing
mx: mail.protonmail.ch
mx: mailsec.protonmail.ch
max_age: 86400
```

| Record | Host | Value |
|---|---|---|
| `TXT` | `_mta-sts.gerivan.me` | `v=STSv1; id=2026112701` |
| `CNAME` | `mta-sts.gerivan.me` | `gerivanc.github.io` |
| `TXT` | `_smtp._tls.gerivan.me` | `v=TLSRPTv1; rua=mailto:…@gerivan.me, mailto:…@gerivan.me` |

---

## 🔍 Verify the Release

```bash
dig +short TXT _mta-sts.gerivan.me                        # "v=STSv1; id=2026112701"
curl -s https://mta-sts.gerivan.me/.well-known/mta-sts.txt # the policy above
dig +short TXT _smtp._tls.gerivan.me                      # exactly one v=TLSRPTv1 record
dig +short MX gerivan.me                                  # must match the mx: lines
```

Or run a full scan in [DOMAIN X-RAY](https://url-status.gerivan.me/#NS/gerivan.me).

---

## 🚀 Release Checklist

Follow these steps for every release. Steps 1–4 apply **only when the policy changes**.

1. **Edit the policy** in `docs/.well-known/mta-sts.txt` (one `key: value` per line, `mx:` entries matching the real MX records).
2. **Bump the DNS `id`** of `_mta-sts.gerivan.me` at Porkbun, using today's date: `YYYYMMDDnn` (e.g. `2026121501`). Without a new `id`, senders keep the old policy cached until `max_age` expires.
3. **Wait for GitHub Pages** (`pages-build-deployment` green) and confirm with `curl` that the new file is live **before** relying on it.
4. **When moving to `enforce`**: only after several weeks of TLS-RPT reports with zero failures; release it as a **MAJOR** version (2.0.0).
5. **Gateway page changes**: edit `src/index.src.html`, run `python3 build.py` inside `src/`, open the page and check the browser console for CSP violations.
6. **Update the version** in `CHANGELOG.md` (new section + comparison link), `RELEASE.md` (title, dates, notes) and `SECURITY.md` (supported versions table).
7. **Push to `main`** and check that GitHub Actions is green.
8. **Create the GitHub Release** with the tag `vX.Y.Z` and the notes from this file.
9. **Scan again** with [DOMAIN X-RAY](https://url-status.gerivan.me/) and record the grade in `CHANGELOG.md` and in the README badge.
10. **Keep the local copy** of the repository identical to `main`.

---

## 📬 Feedback
Help us improve by reporting issues using our [issue template](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/.github/ISSUE_TEMPLATE/issue_template.md), or write to [ask@gerivan.me](mailto:ask@gerivan.me).

Thank you for supporting **MTA-STS · gerivan.me**! 🔐📨

---

#### Copyright © 2026 Gerivan Costa dos Santos
