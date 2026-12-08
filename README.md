# ROSTAN | رُستن — v0.1.1

A Persian-first, right-to-left, static brand website for Rostan, a Tehran-based family microgreens business. Design: Nordic Botanical × Urban Vitality. No database, package manager, external runtime APIs, paid subscriptions or hosting configuration are required for local development.

## Run locally (macOS, Linux)

Requires Python 3.9+ (standard library only). `make` is optional.

```bash
cd rostan-website
python3 --version
make test
make preview
```

Open http://127.0.0.1:8000. Stop the local server with Ctrl+C. If port 8000 is occupied, run `python3 -m http.server 8001 --bind 127.0.0.1 --directory dist` after building.

Without Make:

```bash
python3 scripts/build.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

No npm, pip install, virtual environment or API credentials needed. The generated `dist/` folder is the deployable website; do not edit it manually. Run `make build` after edits, then refresh your browser.

## Project structure

```text
content/site.json        Formspree endpoint and product group catalogue
templates/index.html     Persian page structure and editorial content
assets/style.css         Responsive design tokens and styling
assets/app.js            Mobile menu, product filters and Formspree contact form
assets/images/           Optimised logo and catalogue image crops
scripts/build.py         Standard-library static generator
tests/test_site.py       Build and publication regression tests
.github/workflows/       Validation-only CI, no deployment
 docs/                   Content provenance and review checklist
```

## Contact form

The form sends messages to Formspree using an HTTPS POST and displays Persian status messages. The destination email is configured in the Formspree dashboard, not in this website. The visitor must provide a reply contact. No email draft or copy button remains.

1. Sign in at https://formspree.io/ and create a new form named `Rostan Contact` (do not reuse the portfolio form).
2. Configure and verify the Rostan recipient email and email notification settings. The Integration tab provides the form endpoint, e.g. `https://formspree.io/f/YOUR_FORM_ID` (example only).
3. Set `formspree_endpoint` in `content/site.json` to the actual endpoint. This public URL is not an API key. Never put API keys or passwords in this repository.
4. Run `make test` and `make build`, refresh the preview, and submit a harmless test message. Verify the Formspree submission and email notification. Check any domain/spam restrictions and test from Tehran before publication.

The default endpoint is empty: no request is sent and the preview shows that submission is not enabled. Failed or unconfirmed requests preserve the typed message; the form resets only after Formspree confirms acceptance. Acceptance is not proof of inbox delivery. Review the provider's eligibility, privacy and retention requirements before activation. A short Persian processing notice is included; add an approved privacy notice before launch.

## Change content / theme

- Edit product groups and the Formspree endpoint in `content/site.json`. Availability is intentionally not confirmed. Add approved WebP images under `assets/images/` and use the exact filename in the product entry. Category is `fresh` or `range`.
- Edit Persian editorial copy in `templates/index.html` (founder story, cultivation, lifestyle and collaboration). The `@@...@@` placeholders are populated by the build.
- Edit colour tokens at the top of `assets/style.css`. The website is designed as a fixed light brand theme, with contrasting dark-green sections. It does not have a dark-mode switch.
- Fonts: system Tahoma/Noto Sans Arabic/Arial fallback stack, no remote font loads or bundled font files. For more consistent Persian typography, choose and supply a properly licensed local webfont in a future release.

## Before publishing

Review `docs/CONTENT_AND_RELEASE.md`. This is a separate repository from the professional portfolio. No GitHub deployment has been configured or performed. Build paths are relative for hosting at either a domain root or repository subpath. The CI workflow only validates source changes.

GitHub Pages is technically compatible with the generated files, but GitHub restricts use for running online businesses and commercial transactions. Confirm permitted use before publishing any commercial brand site there, or choose commercially permitted static hosting that is reachable in Iran. See https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits . Do not enable a deployment until hosting and the public copy are approved.
