# Migration: europeanbirch.com (Base44 to GitHub)

Started 2026-12-09. The live site on Base44 has not been touched. DNS has not been changed.

## Source inventory (crawled 2026-12-09)

The site is a Base44 single-page app. Its route list was read from the app's own JavaScript bundle
(`Pages: { Home, AboutUs, Contact, Partners, Plywood }`, main page `Home`), so the list below is complete.
There are no footer-only pages (no Privacy, Terms, Cookies or Accessibility pages exist on the original).

| Path | Page title (original, kept as is) | Images | Forms |
|---|---|---|---|
| `/` | European Birch Marketplace (Copy) (Copy) (Copy) (Copy) | top banner, Plywood Boards, contact background | Contact form |
| `/Home` | same as `/` | same as `/` | Contact form |
| `/AboutUs` | About Us \| European Birch Marketplace (Copy) (Copy) (Copy) (Copy) | top banner, Stacks Of Plywood | none |
| `/Plywood` | Plywood \| European Birch Marketplace (Copy) (Copy) (Copy) (Copy) | top banner, Logs in a Machine | none |
| `/Partners` | Partners \| European Birch Marketplace (Copy) (Copy) (Copy) (Copy) | top banner | none |
| `/Contact` | Contact \| European Birch Marketplace (Copy) (Copy) (Copy) (Copy) | contact background | Contact form |

- **Images:** 6 in total (5 on Base44's media host, 1 Unsplash stock photo). See `assets-manifest.json`.
- **Documents:** none. The site links to no PDFs or other files.
- **External links:** only `tel:+18008456001`.
- **Analytics:** Base44's own analytics and visitor tracking. Removed in the rebuild (they only work on Base44).

## Forms

Both contact forms (Home and Contact page) **send nothing** on the original site. On Submit, the Base44 code only
shows the browser message "Thank you for your message. We will get back to you soon!" and discards what was typed.
The rebuild does exactly the same, so behaviour is unchanged. Visitors' messages are not reaching anyone today;
connecting the form to an email address or CRM is a separate decision for the site owner.

## Parity results (per page)

Checked against the live site's rendered pages. Text was compared item by item, including headings, body text,
button labels, alt text and placeholders. Routes were checked on a local server.

| Page | Route | Text | Title and meta | Links | Form | Images | Layout screenshots | Overall |
|---|---|---|---|---|---|---|---|---|
| `/` | pass | pass (55/55) | pass | pass | pass (same alert) | pass | not verified | not verified |
| `/Home` | pass | pass (55/55) | pass | pass | pass (same alert) | pass | not verified | not verified |
| `/AboutUs` | pass | pass (25/25) | pass | pass | n/a | pass | not verified | not verified |
| `/Plywood` | pass | pass (27/27) | pass | pass | n/a | pass | not verified | not verified |
| `/Partners` | pass | pass | pass | pass | n/a | pass | not verified | not verified |
| `/Contact` | pass | pass (45/45) | pass | pass | pass (same alert) | pass | not verified | not verified |

Pages passing every check: **0 of 6**. Text, titles, links, forms and images match on all 6; only the side-by-side layout look is still open (preview is up for it).

Images: all 6 were copied byte for byte from the original hosts on 2026-12-09 by the Fetch original images workflow. Checksums are in `images/SHA256SUMS`, and every image path used on a page exists in the repo.

## Open issues

1. **Images:** resolved 2026-12-09 (see above). Note: the original "logo.png" file is really a JPEG; it is kept as is.
2. **Layout screenshots not taken yet.** A private preview went up on 2026-12-09 as a claude.ai page
   ("European Birch site preview", visible only to the owner). It is the same pages with relative links,
   and the form shows its thank-you text on the page instead of a browser alert, because the preview frame
   blocks alerts. No browser was available on the build machine, so the side-by-side check at 390px and
   1440px is for the owner to do in that preview. Checked instead on 2026-12-09: every page keeps the live
   site's rendered markup and class names, and all 146 classes have a rule in `assets/site.css`, apart from
   the `lucide` marker classes (no styles on the live site either) and three `[&_svg]` button helpers that
   do nothing here because those buttons hold no icon.
3. **Page titles say "European Birch Marketplace (Copy) (Copy) (Copy) (Copy)".** This is on the live site and
   was kept for an exact copy. It looks like a leftover from duplicating the app in Base44; fix it only with the owner's OK.
4. **Contact forms send nothing** (see Forms above).
5. **Home page background photo** is an Unsplash stock photo, not the owner's image. Unsplash's license allows self-hosting.
6. **Letter case:** Base44 may accept `/aboutus`; the rebuild redirects such paths through `404.html` using JavaScript.

## Switch plan (not started; needs the owner's yes)

1. Fetch images, deploy a preview, take screenshots, and get every row above to pass.
2. Before any DNS change, save the current DNS records for europeanbirch.com word for word in this file (rollback plan).
3. Point the domain at the new host, then re-check every route on the real domain. Keep the Base44 site until confirmed.
