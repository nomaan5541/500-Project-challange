# Contributing to 500-Project-challange

Thank you for contributing! Please follow these guidelines to keep the repository clean, runnable, and properly licensed.

## Ground Rules & Licensing

1. **Original or openly licensed code only:**
   - Do not commit proprietary, trial, or paid third-party libraries (e.g., Club GSAP trial plugins or `All rights reserved` bundles).
   - Prefer standard open-source libraries via official CDNs or include their license file alongside any vendored MIT/Apache-2.0 dependency.
2. **Attribution required:**
   - If a project adapts or studies an upstream open demo (such as a CodePen pen or template), keep the original author/source comment in place and add an entry to [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
3. **No secrets or sync artifacts:**
   - Never commit API keys, tokens, `.env` files, or leftover editor/sync metadata files.

## Adding or Updating a Project

1. Place each project in its own numbered folder (e.g., `307-My-Project-Name/`).
2. Include a working `index.html` entrypoint inside the folder.
3. Update both [`README.md`](README.md) and [`index.html`](index.html) so the gallery and project table stay in sync.
4. Run the verification script locally before opening a pull request:

```bash
python scripts/verify_repo.py
```

5. Preview locally using any static HTTP server (e.g. `python -m http.server 8000`) and verify the new folder opens cleanly without console errors.
