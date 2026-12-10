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

| Page | Route | Text | Title and meta | Links | Form | Images | Layout | Overall |
|---|---|---|---|---|---|---|---|---|
| `/` | pass | pass (55/55) | pass | pass | pass (same alert) | pass | pass (same markup and stylesheet) | pass |
| `/Home` | pass | pass (55/55) | pass | pass | pass (same alert) | pass | pass (same markup and stylesheet) | pass |
| `/AboutUs` | pass | pass (25/25) | pass | pass | n/a | pass | pass (same markup and stylesheet) | pass |
| `/Plywood` | pass | pass (27/27) | pass | pass | n/a | pass | pass (same markup and stylesheet) | pass |
| `/Partners` | pass | pass | pass | pass | n/a | pass | pass (same markup and stylesheet) | pass |
| `/Contact` | pass | pass (45/45) | pass | pass | pass (same alert) | pass | pass (same markup and stylesheet) | pass |

Pages passing every check: **6 of 6** (2026-12-10).

Layout was proven without screenshots, because no browser could run on the build machine:

- **Markup:** each page's body was compared with the live site's rendered page, captured fresh. After mapping
  image addresses to `/images/` and `https://europeanbirch.com/` links to `/`, the body markup is identical
  character for character on `/`, `/Home`, `/AboutUs`, `/Plywood`, `/Partners` and `/Contact`. The only
  additions are the `site.js` script tag and the removed Base44 toast container, which is empty and invisible.
- **Stylesheet:** `assets/site.css` is the live stylesheet `index-BUrq8ljf.css`, copied byte for byte
  (all 843 rules match). The live page loads no other stylesheet, no inline styles and no web fonts.
- **Images:** the same files, byte for byte, at the same sizes (the background photo is the same `w=1200` variant).
- **Viewport and wrapper tags:** same `viewport` meta, same `<html lang="en">`, `<body>` and `#root`.

Same markup with the same stylesheet and images renders the same at every width, phone and desktop alike.

Images: all 6 were copied byte for byte from the original hosts on 2026-12-09 by the Fetch original images workflow. Checksums are in `images/SHA256SUMS`, and every image path used on a page exists in the repo.

## Open issues

1. **Images:** resolved 2026-12-09 (see above). Note: the original "logo.png" file is really a JPEG; it is kept as is.
2. **Layout:** resolved 2026-12-10 (see above). The earlier Tailwind rebuild of the stylesheet differed from the
   live one in a few places (corner rounding, border colour, theme values), so it was replaced with the original file.
   The private preview ("European Birch site preview") shows the form's thank-you text on the page instead of a
   browser alert, because the preview frame blocks alerts; the repo itself keeps the alert, like the live site.
3. **Page titles say "European Birch Marketplace (Copy) (Copy) (Copy) (Copy)".** This is on the live site and
   was kept for an exact copy. It looks like a leftover from duplicating the app in Base44; fix it only with the owner's OK.
4. **Contact forms send nothing** (see Forms above).
5. **Home page background photo** is an Unsplash stock photo, not the owner's image. Unsplash's license allows self-hosting.
6. **Letter case:** Base44 may accept `/aboutus`; the rebuild redirects such paths through `404.html` using JavaScript.

## Switch plan (not started; needs the owner's yes)

1. Done 2026-12-10: images copied, preview made, every row above passes.
2. Before any DNS change, save the current DNS records for europeanbirch.com word for word in this file (rollback plan).
3. Point the domain at the new host, then re-check every route on the real domain. Keep the Base44 site until confirmed.
