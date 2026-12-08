# Content provenance and release review

## Sources and decisions

- Rostan-Catalogue.pdf, p. 1–3: brand name, slogan, food ecosystem and philosophy; p. 4–5: cultivation, quality approach, microgreens and varieties; p. 6–11: product families; p. 12–13: lifestyle audiences and collaboration; p. 14: business email and telephone.
- Owner transcript: personal inspiration from a sports injury and family illness, vertical cultivation, temperature/humidity control, seed selection and internal refrigerated shelf-life observations. Production copy is written in the brand voice as requested; these statements still require owner approval and supporting evidence. No clinical outcomes, antimicrobial assurances, medical claims, organic certification, fixed shelf life or absolute purity claims are asserted. Shelf-life observations are not microbiological validation. Obtain formal evidence and review applicable food marketing and labelling requirements before publication.
- Sample.pdf belongs to Pico-Gro, a separate business. Used only as a reference for catalogue organisation; no imagery, brand identity, inventory or product availability has been copied.
- Supplied Rostan logo: cropped the central botanical mark, preserving the original art, combined with a text wordmark in the header/footer. The source has excess borders and transparency artefacts; request an official vector or cleaner web logo for the next update.
- Product photographs/illustrations are crops of supplied Rostan catalogue pages. They are labelled as catalogue imagery rather than verified photographs of actual inventory or cultivation facilities. Confirm rights and representation before public launch; replace with original product/facility photos when available. Original PDFs are not published or included in this repository.
- Product range: fresh microgreens is the core offering. The remaining six catalogue groups are introduced without implying immediate availability, exact ingredients, prices or package sizes. No ordering, payment, inventory, customer account or medical intake features.
- The founder story has been edited for a public brand audience. Review and approve it with the owner, including references to sports injury and family illness.

## Image provenance

| Asset | Rostan source |
|---|---|
| logo.webp | supplied logo, central botanical mark |
| hero.webp, microgreens.webp | catalogue p. 5 |
| cultivation.webp | catalogue p. 4 |
| powders.webp | catalogue p. 6 |
| pesto.webp | catalogue p. 7 |
| hummus.webp | catalogue p. 8 |
| crackers.webp | catalogue p. 9 |
| energy.webp | catalogue p. 10 |
| fruit.webp | catalogue p. 11 |
| partnership.webp | catalogue p. 13 |
| favicon.svg | simple botanical icon created for this version |

## Verification

- `make test`: seven passing standard-library tests covering Persian RTL, local links and images, catalogue generation, form labels, safe endpoint configuration and copy cleanup, allowed publication files, and no external runtime dependencies.
- `node --check assets/app.js`: JavaScript syntax passed.
- Catalogue crops and logo inspected visually.
- Browser integration attempted with Chromium/Playwright on localhost; navigation blocked by the execution environment (`ERR_BLOCKED_BY_ADMINISTRATOR`). Desktop and mobile rendering, filters, menu and form behavior therefore need real-browser verification. No assertion of full accessibility or measured performance.
- No production hosting, actual email sending, GitHub workflow execution or access from Tehran verified.

## v0.1.2 Netlify migration

The original verification above is historical. New tests cover the Netlify HTML contract and production/preview build modes. Actual Netlify detection, production submission, email delivery and Tehran accessibility require deployment verification.

## Local acceptance checklist

- [ ] Open the site at desktop, tablet and phone widths (including 320–390 px). Check Persian alignment, font, wrapping, images, menus, focus and contrast.
- [ ] Select each catalogue filter; verify 7/1/6 visible product cards. Reset to all.
- [ ] Select a product enquiry and verify the form topic and prefill; existing typed messages should remain intact.
- [ ] Submit an empty form and verify validation. In local and preview builds, verify no submission occurs via JavaScript. After enabling Netlify form detection and redeploying, verify the `rostan-contact` form is listed. Submit a harmless production test and verify dashboard receipt and email delivery. Verify error handling and preservation of entered data.
- [ ] Verify the Netlify notification recipient and provider eligibility, privacy obligations and access from Tehran. Direct business contact details have been removed from the website and source configuration.
- [ ] Approve the product range, founder story, production statements, photographic rights, product availability and food claims with the owner.
- [ ] Confirm intended website domain, provider's commercial-use terms, applicable privacy obligations and access from Tehran. Add SEO canonical/OG URL and sitemap once the domain is final.
- [ ] After hosting approval, configure deployment and confirm HTTPS, direct links, mobile usability and access from different Iranian networks.
