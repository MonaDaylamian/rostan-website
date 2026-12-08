# ROSTAN | رُستن — v0.1.2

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
content/site.json        Product group catalogue
templates/index.html     Persian page structure and editorial content
assets/style.css         Responsive design tokens and styling
assets/app.js            Mobile menu, product filters and Netlify contact form
assets/images/           Optimised logo and catalogue image crops
scripts/build.py         Standard-library static generator
tests/test_site.py       Build and publication regression tests
.github/workflows/       Validation-only CI, no deployment
 docs/                   Content provenance and review checklist
```

## Contact form and Netlify deployment

Netlify Forms replaces Formspree. No external endpoint, API key, npm or Python server is required. The same Persian form retains its fields, validation, product enquiry prefilling, timeout and inline status messages, and adds a honeypot. The production build enables submission only when Netlify sets `NETLIFY=true` and `CONTEXT=production`; local and preview builds do not send messages through the JavaScript form. Production submissions use an encoded same-origin POST; an HTTP success is not proof of inbox delivery.

1. Confirm Netlify is authorized to host this Tehran-based commercial business and process visitor data before connecting the repo.
2. Import the `rostan-website` GitHub repository into Netlify, production branch `main`, base directory blank, build command `python3 scripts/build.py`, publish directory `dist`. The included `netlify.toml` provides the build settings.
3. Enable form detection in the site's Forms section and redeploy. Verify that `rostan-contact` is listed. Do not rely on the form until detection is confirmed.
4. Configure an email notification for the verified business recipient under Forms notifications. The recipient stays in the hosting dashboard, not source code.
5. Send a harmless test from the production site; verify the submission in the dashboard and recipient inbox. Test from Tehran, including failure behavior. Review privacy, retention and spam handling before launch.

Run `make test` and `make preview` locally; preview intentionally does not send. The native form can submit on production without JavaScript using Netlify's default confirmation page; the Persian inline status requires JavaScript. No live submission or inbox delivery is verified by local tests.

## Change content / theme

- Edit product groups in `content/site.json`. Availability is intentionally not confirmed. Add approved WebP images under `assets/images/` and use the exact filename in the product entry. Category is `fresh` or `range`.
- Edit Persian editorial copy in `templates/index.html` (founder story, cultivation, lifestyle and collaboration). The `@@...@@` placeholders are populated by the build.
- Edit colour tokens at the top of `assets/style.css`. The website is designed as a fixed light brand theme, with contrasting dark-green sections. It does not have a dark-mode switch.
- Fonts: system Tahoma/Noto Sans Arabic/Arial fallback stack, no remote font loads or bundled font files. For more consistent Persian typography, choose and supply a properly licensed local webfont in a future release.

## Before publishing

Review `docs/CONTENT_AND_RELEASE.md`. This is a separate repository from the professional portfolio. No GitHub deployment has been configured or performed. Build paths are relative for hosting at either a domain root or repository subpath. The CI workflow only validates source changes.

GitHub Pages is technically compatible with the generated files, but GitHub restricts use for running online businesses and commercial transactions. Confirm permitted use before publishing any commercial brand site there, or choose commercially permitted static hosting that is reachable in Iran. See https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits . Do not enable a deployment until hosting and the public copy are approved.
