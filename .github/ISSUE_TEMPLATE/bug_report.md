---
name: Bug Report
about: Report a bug in the MTA-STS policy, its DNS records or the gateway page.
title: "[Bug] "
labels: bug
---

# 🔐 MTA-STS · gerivan.me - Bug Report

Thank you for reporting a bug in **MTA-STS · gerivan.me**! Please provide detailed information to help us diagnose and fix the issue. See [CONTRIBUTING.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/CONTRIBUTING.md) for guidelines.

---

## 📌 Bug Description
Describe the bug clearly. For example:
- "`https://mta-sts.gerivan.me/.well-known/mta-sts.txt` returns 404."
- "The Live check on the gateway page shows MX MISMATCH."
- "The browser console reports a Content-Security-Policy violation."

**Affected part** (choose one): [ ] Policy file · [ ] DNS records · [ ] Gateway page · [ ] Documentation

**Description**:
[Enter description here]

---

## 🔄 Steps to Reproduce
1. Open / run: `[URL or command]`.
2. Observe: `[Error, wrong value or screenshot]`.

**Steps**:
1. [Step 1]
2. [Step 2]
3. [Step 3]

---

## ✅ Expected Behavior
Describe what should happen. For example:
- "The policy file should return HTTP 200 with `version: STSv1` and the two Proton `mx:` lines."

**Expected Behavior**:
[Enter expected behavior here]

---

## 🖥️ Environment Details
For DNS or policy issues, paste the output of:
```bash
dig +short TXT _mta-sts.gerivan.me
dig +short TXT _smtp._tls.gerivan.me
dig +short MX gerivan.me
curl -si https://mta-sts.gerivan.me/.well-known/mta-sts.txt
```

- **Operating System**: [e.g., Windows 11, Ubuntu 24.04, Android 15]
- **Browser** (gateway page): [e.g., Firefox 133, Chrome 131]
- **Resolver / network** (DNS issues): [e.g., ISP resolver, 1.1.1.1, corporate network]
- **Date and time of the test (with time zone)**: [e.g., 2026-12-08 19:45 UTC-4]

---

## 📸 Screenshots or Logs
```bash
[Insert command output, console errors or screenshots here]
```

---

## 🔒 Security Note
For security vulnerabilities, report privately via [SECURITY.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/SECURITY.md).

---

**Upvote or comment** to prioritize this bug. Thank you! 🔐📨

---

#### Copyright © 2026 Gerivan Costa dos Santos
