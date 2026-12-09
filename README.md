# ROSTAN | رُستن — v0.1.5 (variety photography)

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
templates/index.html     Persian homepage structure and editorial content
templates/microgreens.html   Dedicated microgreens and powders page
assets/style.css         Responsive design tokens and styling
assets/app.js            Mobile menu, product filters and Netlify contact form
assets/images/           Optimised logo and catalogue image crops
scripts/build.py         Standard-library static generator
tests/test_site.py       Build and publication regression tests
 docs/                   Content provenance and review checklist
```

## Contact form and Netlify deployment

Netlify Forms replaces Formspree. No external endpoint, API key, npm or Python server is required. The same Persian form retains its fields, validation, product enquiry topic selection (without prefilled message), timeout and inline status messages, and adds a honeypot. The production build enables submission only when Netlify sets `NETLIFY=true` and `CONTEXT=production`; local and preview builds do not send messages through the JavaScript form. Production submissions use an encoded same-origin POST; an HTTP success is not proof of inbox delivery.

1. Confirm Netlify is authorized to host this Tehran-based commercial business and process visitor data before connecting the repo.
2. Import the `rostan-website` GitHub repository into Netlify, production branch `main`, base directory blank, build command `python3 scripts/build.py`, publish directory `dist`. The included `netlify.toml` provides the build settings.
3. Enable form detection in the site's Forms section and redeploy. Verify that `rostan-contact` is listed. Do not rely on the form until detection is confirmed.
4. Configure an email notification for the verified business recipient under Forms notifications. The recipient stays in the hosting dashboard, not source code.
5. Send a harmless test from the production site; verify the submission in the dashboard and recipient inbox. Test from Tehran, including failure behavior. Review privacy, retention and spam handling before launch.

Run `make test` and `make preview` locally; preview intentionally does not send. The native form can submit on production without JavaScript using Netlify's default confirmation page; the Persian inline status requires JavaScript. No live submission or inbox delivery is verified by local tests.

## Change content / theme

- Edit product groups, their variants, fresh microgreens and powders in `content/site.json`. Availability is intentionally not confirmed. Add approved WebP images under `assets/images/` and use the exact filename in the product entry. Category is `fresh` or `range`.
- Edit Persian editorial copy in `templates/index.html` (founder story, cultivation, lifestyle and collaboration) and `templates/microgreens.html` (educational content). The `@@...@@` placeholders are populated by the build.
- Edit colour tokens at the top of `assets/style.css`. The website is designed as a fixed light brand theme, with contrasting dark-green sections. It does not have a dark-mode switch.
- Fonts: system Tahoma/Noto Sans Arabic/Arial fallback stack, no remote font loads or bundled font files. For more consistent Persian typography, choose and supply a properly licensed local webfont in a future release.

## Before publishing

Review `docs/CONTENT_AND_RELEASE.md`. This is a separate repository from the professional portfolio. The user has reported successful production deployment on Netlify. Build paths remain relative for navigation; the production contact form posts to the Netlify site root. The current source archive does not include a GitHub Actions workflow.

GitHub Pages is technically compatible with the generated files, but GitHub restricts use for running online businesses and commercial transactions. Confirm permitted use before publishing any commercial brand site there, or choose commercially permitted static hosting that is reachable in Iran. See https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits . Do not enable a deployment until hosting and the public copy are approved.

## v0.1.3

Two static pages: home (`index.html`) and the microgreens guide (`microgreens.html`). The home product grid contains eight product families, with 32 named variants across the six additional food families. The guide contains eight fresh varieties and five powders, with general research references. Product names are not evidence of availability, nutrient content, or certification. The protein-bread tile intentionally uses brand typography until approved photography is supplied. Netlify form name, fields, production guard and existing notification settings are unchanged.

## v0.1.4 content refinement

Seven homepage product families (28 named variants across the five other food families), eight fresh microgreens and five powders. Protein bread, Green Sprinkle and Sport Mix removed from the public catalogue; microgreens subnavigation and lifestyle icons refined. Netlify Forms and existing photography unchanged.

## v0.1.5 variety photography

Eight owner-supplied photographs in `assets/images/varieties/` are used for fresh microgreens. The backgrounds are harmonized to warm ivory and the photographs are cropped/resized to 720 × 720 WebP. The original plant imagery is retained, subject to normal resizing and background-mask edge blending. The fresh microgreens homepage card opens `microgreens.html` without a fragment. No new runtime or build dependencies. Verify permission to publish the supplied photographs before deployment.

## Rostan Kitchen — آشپزخانه رُستن

`make preview` builds all three pages. Open `http://127.0.0.1:8000/kitchen.html`.

- Edit `content/kitchen.json` to maintain the 21 recipes, ingredient quantities, base servings, categories and seasonal tags. Variety IDs must match `content/site.json`.
- `templates/kitchen.html`, `assets/kitchen.css` and `assets/kitchen.js` contain the page, scoped design and progressive enhancement. `scripts/kitchen.py` generates recipe cards and pairing links. No new runtime dependencies.
- Packaging links can use `kitchen.html?green=beet#recipes` or `kitchen.html#recipe-pomegranate` (replace the IDs as appropriate). A recipe-specific fragment opens that recipe automatically when JavaScript is available.
- The 12 WebP culinary images in `assets/images/kitchen/` are AI-generated illustrations, not photographs of actual prepared Rostan dishes. Recipes without a dedicated dish illustration display an existing variety image, labelled as an ingredient.
- Before public release, validate the recipe quantities and preparation times in the kitchen, confirm product-specific raw/cooked handling, allergens and storage with Rostan, and review the illustrative imagery. The general health wording in the kitchen introduction is not a product-specific nutritional claim.
- `make test` includes kitchen structure, local assets, variety coverage, ingredient quantities and recipe-removal checks.

### Kitchen refinement

Three recipes removed; Caprese replaced with a tuna and basil microgreen wrap. Recipe cards now include owner-supplied variety photos. The earlier dish illustrations remain; generation of replacements was blocked, and the tuna recipe currently uses the labelled basil ingredient photograph. The three plating images use equal-sized square frames. The product-level soy allergen and preparation guidance remains.
