# Content provenance and release review

## Sources and decisions

- Rostan-Catalogue.pdf, p. 1–3: brand name, slogan, food ecosystem and philosophy; p. 4–5: cultivation, quality approach, microgreens and varieties; p. 6–11: product families; p. 12–13: lifestyle audiences and collaboration; p. 14: business email and telephone.
- Owner transcript: personal inspiration from a sports injury and family illness, vertical cultivation, temperature/humidity control, seed selection and internal refrigerated shelf-life observations. Production copy is written in the brand voice as requested; these statements still require owner approval and supporting evidence. No clinical outcomes, antimicrobial assurances, medical claims, organic certification, fixed shelf life or absolute purity claims are asserted. Shelf-life observations are not microbiological validation. Obtain formal evidence and review applicable food marketing and labelling requirements before publication.
- Sample.pdf belongs to Pico-Gro, a separate business. Used only as a reference for catalogue organisation; no imagery, brand identity, inventory or product availability has been copied.
- Supplied Rostan logo: cropped the central botanical mark, preserving the original art, combined with a text wordmark in the header/footer. The source has excess borders and transparency artefacts; request an official vector or cleaner web logo for the next update.
- Product photographs/illustrations are crops of supplied Rostan catalogue pages. They are labelled as catalogue imagery rather than verified photographs of actual inventory or cultivation facilities. Confirm rights and representation before public launch; replace with original product/facility photos when available. Original PDFs are not published or included in this repository.
- Product range: fresh microgreens is the core offering. The remaining seven food families are introduced without implying immediate availability, exact ingredients, prices or package sizes. No ordering, payment, inventory, customer account or medical intake features.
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

- `make test`: eleven passing standard-library tests covering Persian RTL, local links and images, catalogue generation, form labels, Netlify form configuration and copy cleanup, allowed publication files, and no external runtime dependencies.
- `node --check assets/app.js`: JavaScript syntax passed.
- Catalogue crops and logo inspected visually.
- Browser integration attempted with Chromium/Playwright; local navigation blocked by the execution environment (`ERR_BLOCKED_BY_ADMINISTRATOR`). A Chromium inlined-asset test passed for homepage filters, blank/preserved enquiry message, mobile menu, 390 px overflow and the 13 guide cards. Actual URL navigation and live form behavior still need verification. No assertion of full accessibility or measured performance.
- Production hosting was reported successful by the owner; live access, actual email sending and access from Tehran were not independently verified for this release.

## v0.1.2 Netlify migration

The original verification above is historical. New tests cover the Netlify HTML contract and production/preview build modes. Actual Netlify detection, production submission, email delivery and Tehran accessibility require deployment verification.

## Local acceptance checklist

- [ ] Open the site at desktop, tablet and phone widths (including 320–390 px). Check Persian alignment, font, wrapping, images, menus, focus and contrast.
- [ ] Select each catalogue filter; verify 7/1/6 visible product cards. Reset to all.
- [ ] Select a product enquiry and verify the form topic changes but the message stays blank (or existing typed text remains intact).
- [ ] Submit an empty form and verify validation. In local and preview builds, verify no submission occurs via JavaScript. After enabling Netlify form detection and redeploying, verify the `rostan-contact` form is listed. Submit a harmless production test and verify dashboard receipt and email delivery. Verify error handling and preservation of entered data.
- [ ] Verify the Netlify notification recipient and provider eligibility, privacy obligations and access from Tehran. Direct business contact details have been removed from the website and source configuration.
- [ ] Approve the product range, founder story, production statements, photographic rights, product availability and food claims with the owner.
- [ ] Confirm intended website domain, provider's commercial-use terms, applicable privacy obligations and access from Tehran. Add SEO canonical/OG URL and sitemap once the domain is final.
- [ ] After hosting approval, configure deployment and confirm HTTPS, direct links, mobile usability and access from different Iranian networks.

## v0.1.3 editorial and release notes

- Catalogue p. 5: why microgreens, species-specific approach, culinary and dietary variety, and the wider food ecosystem. P. 6: powders, Green Sprinkle, plant-flavoured salts and Sport Mix. P. 4: controlled vertical farming and quality approach. The dedicated page adapts these themes rather than reproducing the entire catalogue verbatim.
- The eight fresh varieties, five powders and 32 names under six homepage product families were supplied by the owner for this update. Protein bread is a new separate family; a typographic panel is used because no verified bread-specific photo was supplied. The product family names are not proof of nutritional composition, regulatory classification or stock.
- General scientific references for fresh microgreens and drying: https://pubmed.ncbi.nlm.nih.gov/39979322/ ; https://pubmed.ncbi.nlm.nih.gov/22812633/ ; https://doi.org/10.1111/1750-3841.15049 ; https://pubmed.ncbi.nlm.nih.gov/40665618/ . The page distinguishes these from product-specific laboratory tests. No quantified nutrient values, clinical benefits, sports performance outcomes or drying-method claims are inferred. Verify product-specific composition, preparation instructions (especially soybean), allergens, protein and functional/enrichment labelling claims before promoting them.
- Home anchors remain, and the menu now links to the dedicated page. Fresh and powder cards link to their corresponding sections. Both pages use the same local stylesheet and script; no external runtime dependencies. The bibliography uses voluntary outbound links only.
- Existing Netlify contact form name and field schema are unchanged. Verify a harmless production submission and the recipient notification after deployment. No credentials or recipient email included.
- Hosting eligibility, owner approval of product claims, and applicable privacy and food labelling requirements remain release considerations.

## v0.1.4 content refinement

- Owner requested removal of protein breads, Green Sprinkle, Sport Mix and selected repetitive text. Seven product families remain. Existing research context and soybean allergen information retained.
- Three original inline line icons added to the guide lifestyle cards; no new dependencies or image assets.
- Netlify Forms configuration, existing imagery and static generator unchanged.

## v0.1.5 original variety photographs

- Eight supplied source photographs, mapped by filename: Sunflower, Pea Shoots, Beetroot (1), Radish, Coriander, Basil, Broccoli, Soybean. The alternate visibly watermarked beetroot source is not published or edited.
- Background masking and square crops preserve the supplied plant photography rather than substituting generated leaves. Minor edge blending, resampling and WebP compression apply; no claim of pixel-identical foreground. The images are representative; confirm identity, rights and permission for commercial use.
- Fresh microgreens homepage card opens the guide at the top; powder card continues to link to #powders.
- No changes to Netlify Forms, JavaScript or hosting configuration.
