# europeanbirch.com (RPL International) — redesign

A new design for europeanbirch.com. Same pages at the same addresses (`/`, `/Home`, `/AboutUs`, `/Plywood`,
`/Partners`, `/Contact`) and the same words; new layout and stock photos. The site's own mark (from its
favicon) is kept as the logo, and the favicon is unchanged.

- Build: `python3 -I redesign/build.py` (writes `redesign/dist/`, which is what gets hosted).
  For a preview under a sub-path: `python3 -I redesign/build.py --base /europeanbirch.com`.
- `redesign/kit/` is the shared page kit (header, footer, accessibility panel, styles) used by all the redesigned sites.
- Photos are free-licence Unsplash photos; `photo-credits.tsv` lists each one and its photographer.
- The contact form behaves as on the original: it shows "Thank you for your message. We will get back to you soon!"
  and sends nothing, because the original site never sent messages anywhere. Connecting it to an inbox is the owner's decision.
- The page titles no longer carry the original's "(Copy) (Copy) (Copy) (Copy)" leftover from the site builder.
- The live site and DNS are unchanged. The exact copy stays on `main`.
