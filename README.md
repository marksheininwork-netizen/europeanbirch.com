# europeanbirch.com

Static rebuild of **europeanbirch.com** (RPL International), moved off Base44.
Plain HTML pages with the original stylesheet. No builder runtime, sign-in, database or tracking scripts.

## Pages

| Path | File |
|---|---|
| `/` | `index.html` |
| `/Home` | `Home.html` |
| `/AboutUs` | `AboutUs.html` |
| `/Plywood` | `Plywood.html` |
| `/Partners` | `Partners.html` |
| `/Contact` | `Contact.html` |

GitHub Pages and most static hosts serve `/AboutUs` from `AboutUs.html`, so the old links keep working.
`404.html` sends other letter cases (for example `/aboutus`) to the right page.

## Images

`assets-manifest.json` lists every image the old site uses, where it came from, and the page it appears on.
If `images/` is empty, run the **Fetch original images** workflow in the Actions tab, or run
`./scripts/fetch-assets.sh` on any machine with internet access. It copies the original files byte for byte.

## Styles

`assets/site.css` is the live site's own stylesheet, copied byte for byte (SHA-256
`53e55d207943f470619d998d42e9d9d5da25603cbac9cf1470f47f16d119b525`). The pages keep the live site's
markup and class names, so this file styles them exactly as before. Do not regenerate it with a
different Tailwind setup, or the look will drift.

## Preview locally

```
npm run serve
```

See `MIGRATION.md` for the page-by-page check against the live site.
