# Contributing to MTA-STS · gerivan.me

Thank you for your interest in contributing to **MTA-STS · gerivan.me**! This guide outlines how to contribute. Whether you're fixing a typo, improving the gateway page, or pointing out a problem in the policy, your contributions are welcome!

> 📌 **Note:** the policy file and the DNS records protect a real, personal mail domain. Changes to `docs/.well-known/mta-sts.txt` are made only by the maintainer. Suggestions about the policy are very welcome as issues.

---

## 📌 Getting Started

1. **Read the Documentation**:
   - Review the [README.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/README.md) for an overview of MTA-STS, TLS-RPT and this deployment.
   - Check the [MTA-STSCALCULATION.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/MTA-STSCALCULATION.md) for the policy `id`, `max_age`, MX matching and the DOMAIN X-RAY grade calculations.
   - See the [RELEASE.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/RELEASE.md) for version-specific details and the release checklist.

2. **Set Up Your Environment**:
   - Clone the repository:
     ```bash
     git clone https://github.com/gerivanc/mta-sts.gerivan.me.git
     cd mta-sts.gerivan.me
     ```
   - You only need **Python 3** (standard library only, for `src/build.py`), a browser and, optionally, `dig` and `curl` to verify DNS and the policy:
     ```bash
     sudo apt-get install python3 dnsutils curl  # On Debian/Ubuntu
     ```

3. **Understand the Layout**:
   - `docs/` is the **GitHub Pages publishing source**: everything there is public at `https://mta-sts.gerivan.me/`.
   - `docs/.well-known/mta-sts.txt` is **the policy** read by mail servers.
   - `docs/.nojekyll` must stay: without it, Jekyll ignores the `.well-known` folder and the policy returns `404`.
   - `src/index.src.html` is the **source** of the gateway page; `src/build.py` turns it into `docs/index.html`.

---

## 🛰️ Gateway Page Guidelines

- **Never edit `docs/index.html` directly.** Edit `src/index.src.html` and rebuild:
  ```bash
  cd src
  python3 build.py
  ```
  The script recomputes the `sha256` hashes of the two inline `<script>` blocks and the single `<style>` block and writes them into the Content-Security-Policy. It stops if it finds a third script/style block or an inline `style=""` attribute.
- **Keep the CSP strict**: no new external hosts. The only allowed `connect-src` endpoints are the DNS-over-HTTPS resolvers `cloudflare-dns.com` and `dns.google` used by the *Live check*.
- Fonts and icons are **self-hosted** in `docs/` (SIL Open Font License files included). Do not add Google Fonts, CDNs, analytics or trackers.
- Follow the portfolio's cyber visual identity (dark `#0d001a` background, cyan / magenta / yellow neon, Orbitron + JetBrains Mono) and keep both themes (cyber and light) working.
- Preview locally:
  ```bash
  python3 -m http.server 8000 --directory docs
  # open http://localhost:8000/
  ```
- Write all code comments and documentation in English.

---

## 🤝 How to Contribute

1. **Fork the Repository**:
   - Fork the project on GitHub: [mta-sts.gerivan.me](https://github.com/gerivanc/mta-sts.gerivan.me/).
   - Clone your fork:
     ```bash
     git clone https://github.com/<your-username>/mta-sts.gerivan.me.git
     ```

2. **Create a Branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Changes**:
   - Gateway page: `src/index.src.html` (then `python3 src/build.py`).
   - Documentation: `README.md`, `MTA-STSCALCULATION.md` and the other Markdown files.

4. **Test Your Changes**:
   - Open the page locally and check the browser console: **no errors and no CSP violations**.
   - Check both themes, a phone-sized window and the *Live check* section.
   - Confirm the policy is still served as plain text:
     ```bash
     curl -s http://localhost:8000/.well-known/mta-sts.txt
     ```
   - Validate the policy syntax against [RFC 8461 §3.2](https://datatracker.ietf.org/doc/html/rfc8461#section-3.2): `version`, `mode`, one or more `mx`, and `max_age`, one `key: value` per line.

5. **Commit and Push**:
   ```bash
   git commit -m "Gateway: describe your change"
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request**:
   - Create a pull request from your branch to `main`.
   - Reference any related issues (e.g., "Fixes #12").
   - Include a screenshot when the page changes visually.

---

## 🐛 Reporting Bugs

- Use the [Bug Report template](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/.github/ISSUE_TEMPLATE/bug_report.md).
- Include the URL, what you expected, what happened, and your browser — or, for DNS / policy issues, the output of `dig` and `curl`.

---

## 💡 Suggesting Features

- Use the [Issue Report template](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/.github/ISSUE_TEMPLATE/issue_template.md) for improvements to the page, the documentation or the policy roadmap.

---

## 🔒 Security Vulnerabilities

- For security issues, follow [SECURITY.md](https://github.com/gerivanc/mta-sts.gerivan.me/blob/main/SECURITY.md) to report privately.
- Do not disclose security vulnerabilities publicly until they are resolved.

---

## 📬 Contact

For questions or support, reach out to the maintainer at [ask@gerivan.me](mailto:ask@gerivan.me).

Thank you for helping improve **MTA-STS · gerivan.me**! 🔐📨

---

#### Copyright © 2026 Gerivan Costa dos Santos
