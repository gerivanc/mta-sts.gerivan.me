# MTA-STS · gerivan.me v2.0.0

**Release Date:** December 30th, 2026

Released on 	2026/11/27

Last updated 	2026/12/30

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
**🔐 MTA-STS · gerivan.me** v2.0.0 closes the door: the policy moves from **`testing`** to **`enforce`**. Mail servers that honour MTA-STS now **refuse** to deliver to `@gerivan.me` when the connection is not encrypted, the certificate is not valid, or the MX host is not listed in the policy, and they report the failure through TLS-RPT. This is a **MAJOR** release because it changes what senders do with failures.

---

## ✨ What's New
- **`mode: enforce`** in `docs/.well-known/mta-sts.txt`, after 33 days in `testing` (2026-11-27 → 2026-12-30) with the MX records matching the policy.
- **New DNS `id`**: `_mta-sts.gerivan.me` → `v=STSv1; id=2026123001`, changed only after the new policy file was live.
- **Gateway page**: the CURRENT badge, the mode chip, the policy file and table, the flowchart labels, the defense pillar and the roadmap now show `enforce`; the Live check reports `ENFORCE · EXPECTED`.
- **Documentation**: README, SECURITY, MTA-STSCALCULATION and this file describe `enforce` as the current mode; the release checklist now changes the DNS `id` **after** the policy is live.
- **`/.well-known/security.txt`** (RFC 9116), published on 2026-12-19, and the ecosystem footer (@gerivanc Core · STRUCTURA satellite).

### 🔁 Unchanged
- `mx: mail.protonmail.ch` · `mx: mailsec.protonmail.ch` · `max_age: 86400` (raising it to `604800` is the next step).
- TLS-RPT record, CNAME and the gateway page CSP policy (only its hashes were recomputed).

---

## 📄 Current Policy

```text
version: STSv1
mode: enforce
mx: mail.protonmail.ch
mx: mailsec.protonmail.ch
max_age: 86400
```

| Record | Host | Value |
|---|---|---|
| `TXT` | `_mta-sts.gerivan.me` | `v=STSv1; id=2026123001` |
| `CNAME` | `mta-sts.gerivan.me` | `gerivanc.github.io` |
| `TXT` | `_smtp._tls.gerivan.me` | `v=TLSRPTv1; rua=mailto:…@gerivan.me, mailto:…@gerivan.me` |

---

## 🔍 Verify the Release

```bash
dig +short TXT _mta-sts.gerivan.me                        # "v=STSv1; id=2026123001"
curl -s https://mta-sts.gerivan.me/.well-known/mta-sts.txt # the policy above (mode: enforce)
dig +short TXT _smtp._tls.gerivan.me                      # exactly one v=TLSRPTv1 record
dig +short MX gerivan.me                                  # must match the mx: lines
```

Or run a full scan in [DOMAIN X-RAY](https://url-status.gerivan.me/#NS/gerivan.me).

---

## 🚀 Release Checklist

Follow these steps for every release. Steps 1–4 apply **only when the policy changes**.

1. **Edit the policy** in `docs/.well-known/mta-sts.txt` (one `key: value` per line, `mx:` entries matching the real MX records — in `enforce`, a missing MX means refused mail).
2. **Wait for GitHub Pages** (`pages-build-deployment` green) and confirm with `curl` that the new file is live.
3. **Only then bump the DNS `id`** of `_mta-sts.gerivan.me` at Porkbun, using today's date: `YYYYMMDDnn` (e.g. `2026123001`). Without a new `id`, senders keep the old policy cached until `max_age` expires; changing it before the file is live makes them cache the old file again.
4. **Mode changes** (`testing` ↔ `enforce`, or `none`) are released as a **MAJOR** version.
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
