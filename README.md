# europeanbirch.com

Static rebuild of **europeanbirch.com** (RPL International), moved off Base44.
Plain HTML pages with Tailwind CSS. No builder runtime, sign-in, database or tracking scripts.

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

```
npm install
npm run build:css
```

`src/input.css` and `tailwind.config.js` build `assets/site.css`. Rebuild after changing any class in the HTML.

## Preview locally

```
npm run serve
```

See `MIGRATION.md` for the page-by-page check against the live site.
