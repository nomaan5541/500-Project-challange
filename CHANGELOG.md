# Changelog

All notable repository-level governance, licensing, and tooling changes are documented here.

## Unreleased

### Added
- Root `LICENSE` (MIT for original repository code, gallery, documentation, and tooling).
- `THIRD_PARTY_NOTICES.md` documenting upstream authors, CodePen sources, TemplateMo templates, and bundled MIT `three.js` license notices.
- `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, and `.github` issue/PR templates.
- Automated repository integrity checks via `scripts/verify_repo.py` and `.github/workflows/ci.yml`.
- Minimal `index.html` entrypoint for `244-Liquid-Metal-Button`.

### Changed
- Updated `README.md` to accurately describe original and attributed frontend studies and document the repository structure and licensing scope.
- Synchronized `README.md` and `index.html` with all 302 project directories on disk (including `301-Stopwatch` through `306-Umbral`).

### Removed
- Leftover sync artifact `util56.json`.
- `24-Birthday-Animation` and `194-Animated-Gaming-Website-GSAP`, which contained vendored proprietary/trial GreenSock (`All rights reserved`) files.
