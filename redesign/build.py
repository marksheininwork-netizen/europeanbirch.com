#!/usr/bin/env python3
"""Build the redesigned europeanbirch.com (RPL International) into redesign/dist.

Same pages, addresses and words as the original; new layout and photos. The site's own
mark (from its favicon) is kept.

    python3 -I redesign/build.py [--base /prefix]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "kit"))
import kit
from kit import e, icon, img, u, page, page_hero, cta_band

PHONE = ("+18008456001", "(800) 845-6001", "")
kit.CONFIG.update({
    "name": "RPL International", "legal": "RPL International", "domain": "https://europeanbirch.com",
    "out": os.path.join(HERE, "dist"), "static": os.path.join(HERE, "static"),
    "brand_sub": "European Birch Plywood", "favicon": "/img/favicon.png", "email": "",
    "phones": [PHONE], "address": "1851 Whitney Mesa Drive, Henderson, NV 89014",
    "nav": [("Home", "/"), ("About Us", "/AboutUs"), ("Plywood", "/Plywood"), ("Partners", "/Partners"), ("Contact", "/Contact")],
    "cta": ("Call (800) 845-6001", "tel:+18008456001"), "topbar_tag": "SINCE 1969 · NATIONWIDE", "search": False,
    "footer_about": "The established importer of European Birch plywood in the United States, since 1969.",
    "footer_cols": [("Pages", [("Home", "/"), ("About Us", "/AboutUs"), ("Plywood", "/Plywood"), ("Partners", "/Partners"), ("Contact", "/Contact")])],
    "footer_note": "", "foot_big": "European Birch",
    "home_title": "RPL International | The Established Importer of European Birch Plywood",
    "theme_css": """:root{--ink:#1f2a22;--ink-2:#2a382e;--ink-3:#3a4b3f;--paper:#f6f3ec;--paper-2:#ece6da;--line:#ddd5c5;
--accent:#b8873b;--accent-ink:#7f5a1f;--accent-soft:#f3e7d1;--accent-light:#e6c58c;--sea:#5b7a63;--glow:rgba(184,135,59,.3)}
.rpl-mark{display:flex;flex-direction:column;line-height:1.05;color:var(--ink)}
.rpl-mark b{font-size:1.55rem;font-weight:700;letter-spacing:.01em}
.rpl-mark small{font-size:.8rem;letter-spacing:.06em;opacity:.75;margin-top:.15rem}
.site-footer .rpl-mark{color:#fff}""",
})
kit.setup(sys.argv)
# The original header logo: the gold atom emblem (an inline SVG on the original, saved as img/rpl-logo.svg)
# with "RPL" over "International". The leaf picture is only the original's favicon.
kit.CONFIG["brand_text"] = False
kit.CONFIG["logo_html"] = (f'<img class="logo wide" src="{u("/img/rpl-logo.svg")}" alt="">'
                           '<span class="rpl-mark"><b>RPL</b><small>International</small></span>')

CONTACT_INFO = f'''<div class="contact-list">
  <div class="contact-item"><span class="ic">{icon("phone")}</span><div><b>Phone Number</b><a href="tel:+18008456001">(800) 845-6001</a></div></div>
  <div class="contact-item"><span class="ic">{icon("clock")}</span><div><b>Hours of Operation</b>Monday - Friday<br>6:00 a.m. - 5:00 p.m.</div></div>
  <div class="contact-item"><span class="ic">{icon("pin")}</span><div><b>Headquarters and West Coast Sales Office:</b>1851 Whitney Mesa Drive<br>Henderson, NV 89014</div></div>
  <div class="contact-item"><span class="ic">{icon("pin")}</span><div><b>East Coast Sales Office:</b>20 Central Street, Suite 105<br>Salem, MA 01970</div></div>
  <div class="contact-item"><span class="ic">{icon("globe")}</span><div><b>Serving Customers Nationwide</b></div></div>
</div>'''

# The original form sends nothing: it shows a thank-you message and discards what was typed.
# This keeps that behaviour (no email address is set, so the shared script only shows the note).
FORM = f'''<div class="form-card"><div class="form-body"><h3 style="font-size:1.6rem">Send Us a Message</h3>
  <form id="contact-form" novalidate>
    <div class="row2"><div class="field"><label for="f-first">First Name <i>*</i></label><input id="f-first" name="first" placeholder="First Name" required autocomplete="given-name"></div>
    <div class="field"><label for="f-last">Last Name <i>*</i></label><input id="f-last" name="last" placeholder="Last Name" required autocomplete="family-name"></div></div>
    <div class="row2"><div class="field"><label for="f-email">Email <i>*</i></label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
    <div class="field"><label for="f-phone">Phone Number <i>*</i></label><input id="f-phone" name="phone" type="tel" required autocomplete="tel"></div></div>
    <div class="field"><label for="f-comments">Comments <i>*</i></label><textarea id="f-comments" name="comments" required></textarea></div>
    <div class="field"><label for="f-client">Client number</label><input id="f-client" name="client"></div>
    <button class="btn" type="submit">Submit {icon("arrow")}</button>
  </form></div>
  <div class="form-done" role="status">{icon("check")}<h3>Thank you</h3><p>Thank you for your message. We will get back to you soon!</p></div></div>'''

WHOLESALE = cta_band("Are you looking for wholesale plywood products?",
                     "Contact us in Henderson, NV for all plywood sizes and styles. Such as, European Birch Plywood, Baltic Birch Plywood and more!",
                     [("tel:+18008456001", "Call (800) 845-6001"), ("/Contact", "Contact")])


def contact_section(intro=True):
    lead = '<p class="lead">Thank you for your interest. For questions or comments, please use the information listed here. We look forward to hearing from you soon.</p>' if intro else ""
    return f'''<section class="section" id="contact"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="label">Contact</span><h2>Contact</h2>{lead}{CONTACT_INFO}</div>
  <div class="rv">{FORM}</div></div></section>'''


# ---- Home
home = f'''<section class="hero">{img("hero", "Birch forest with yellow autumn leaves", eager=True)}<div class="wrap">
  <span class="label">RPL International · Since 1969</span>
  <h1>The Established Importer <em>of European Birch Plywood</em></h1>
  <p class="lead">Lasting Baltic Birch plywood for Furniture and Flooring</p>
  <div class="btn-row"><a class="btn" href="tel:+18008456001">Call (800) 845-6001 {icon("phone")}</a><a class="btn ghost" href="{u("/Plywood")}">Our Plywood</a></div>
</div></section>

<section class="section"><div class="wrap split">
  <div class="photo-pair rv"><div class="photo">{img("boards", "Plywood Boards", "(max-width: 860px) 100vw, 30vw")}</div><div class="photo">{img("grain", "Close-up of light birch wood", "(max-width: 860px) 100vw, 22vw")}</div></div>
  <div class="rv"><span class="label">Furniture &amp; Flooring</span><h2>Lasting Baltic Birch plywood for Furniture and Flooring</h2>
    <p class="lead">Known for its amazing strength, longevity, and toughness, European Birch is the top choice for furniture and flooring. RPL International offers a wide range of imported plywood panels and plywood sizes that meet the needs of wood product manufacturers and distributors everywhere. Our selection includes the highest caliber of plywood available on the market today.</p>
    <p>Contact RPL International to receive a free quote for your next order of European plywood.</p>
    <a class="btn" href="tel:+18008456001">Call (800) 845-6001 {icon("arrow")}</a></div>
</div></section>

<section class="section dark"><div class="wrap split">
  <div class="rv"><span class="label">About Us</span><h2 style="color:#fff">About Us</h2>
    <p class="lead" style="color:#d7ddd5">Since 1969, RPL International has been the lead importer and distributor of European Birch plywood products in the United States. What sets us apart is our high level of service when it comes to supplying furniture and flooring grade plywood to manufacturers on time. As members of the International Wood Products Association™, National Wood Flooring Association™, and Forest Stewardship Council® (FSC-C014156), you may rest assured that all our plywood products are certified for durability and reliability. Ask about our FSC certified materials.</p>
    <p style="color:#d7ddd5">With more than 40 years of experience in the field, our company has built a long-term relationship with manufacturers throughout the United States and Canada. We work to exceed your expectations with superior service whether you are a new or established client.</p>
    <a class="arrow-link" href="{u("/AboutUs")}">More about RPL International {icon("arrow")}</a></div>
  <div class="photo tall rv">{img("flooring", "Light wooden floorboards", "(max-width: 860px) 100vw, 50vw")}</div>
</div></section>
{contact_section()}
{WHOLESALE}'''
page("", "RPL International", "Since 1969, RPL International has been the lead importer and distributor of European Birch plywood products in the United States.", home, active="/", aliases=("Home",))

# ---- About
about = page_hero("About Us", "", "forest", "Birch trees in the snow", [("Home", "/"), ("About Us", None)])
about += f'''<section class="section"><div class="wrap split">
  <div class="rv"><span class="label">Since 1969</span><p class="statement" style="margin-bottom:1.2rem">As the oldest supplier of birch plywood from Europe, we are committed to providing a quality product.</p>
    <p class="lead">The history of RPL International goes back to 1969, when we imported the first 5x5 European Birch into the United States. As the oldest supplier of birch plywood from Europe, we are committed to providing a quality product to manufacturers and distributors like you. As the leader in FSC® certified Baltic Birch plywood, you can count on us to stand behind the materials we sell and that our plywood products are durable.</p></div>
  <div class="photo tall rv">{img("warehouse", "Stacks Of Plywood", "(max-width: 860px) 100vw, 50vw")}</div>
</div></section>
<section class="section alt"><div class="wrap grid g2">
  <div class="card rv"><span class="idx">01</span><h3>Distribution</h3><p>Included with our products are multiple plywood thicknesses and grade charts to aid in prompt shipments to various locations. Our plywood distribution warehouses are located in Baltimore, Maryland; Houston, Texas; and Long Beach and Oakland, California, and we distribute nationally. All plywood is California Air Resource Board™ Phase II certified and EPA TSCA Title VI. We offer free quotes at wholesale prices in full truckload quantities. Less than truckload quantity pricing is also available upon request FOB warehouse.</p></div>
  <div class="card rv"><span class="idx">02</span><h3>Commitment to the Future</h3><p>We are dedicated to the future of woodworking and the natural resources that make it possible. That is why we emphasize the support of sustainable forest growth and the use of long-lasting plywood products. Our company is firmly committed to the legal trade of birch plywood in conformance with the Lacey Act. None of the wood you buy from us was logged illegally.</p></div>
</div></section>
{WHOLESALE}'''
page("AboutUs", "About Us", "The history of RPL International goes back to 1969, when we imported the first 5x5 European Birch into the United States.", about)

# ---- Plywood
sizes = "".join(f"<li>{icon('layers')}{s}</li>" for s in ["5'x5'", "4'x8'", "8'x4'", "5'x8'", "10'x5'"])
ply = page_hero("Resilient Birch Plywood Products for Flooring and Dieboards", "", "boards", "Stacked plywood boards", [("Home", "/"), ("Plywood", None)])
ply += f'''<section class="section"><div class="wrap split">
  <div class="rv"><p class="lead">Aesthetically pleasing and structurally sound, European Birch plywood is known for its light color, excellent strength, and affordable price. At RPL International we offer a number of different plywood products and grades, each rated for different applications around the home, like floorboards, or office. We have European Birch plywood available in multiple thicknesses between 3 mm and 40 mm. Size formats include:</p>
    <h3>Plywood Sizing:</h3><ul class="chips-plain">{sizes}</ul></div>
  <div class="photo tall rv">{img("workshop", "Logs in a Machine", "(max-width: 860px) 100vw, 50vw")}</div>
</div></section>
<section class="section alt"><div class="wrap grid g2">
  <div class="card rv"><span class="idx">GRADES</span><h3>Plywood Categories</h3><p>When it comes to finding the right grade of plywood to get the job done, we carry a variety of wood grades to ensure you have the best type for your project. Our furniture-grade plywood is suitable for UV coating to protect against fading over time, while the flooring-grade as a substrate for engineered floor manufacturing with exterior glue. We have platform plywood for veneer and high-pressure laminate layups. If you are in the laser die industry, our multi-ply solid birch dieboards have tight tolerances. We also offer multi-ply sound faced birch underlayment plywood for vinyl and tile installation in your home or commercial application.</p></div>
  <div class="card rv"><span class="idx">VALUE</span><h3>Brands and Pricing</h3><p>Whether you are a manufacturer or distributor of European or Baltic Birch plywood, you'll find in our inventory durable, highest-quality plywood at cost-effective prices. As the oldest trading partners of wood products from Europe, we know which European mills produce the best quality plywood. This lets us sell you an exceptional product at competitive prices.</p></div>
</div></section>
{WHOLESALE}'''
page("Plywood", "Plywood", "European Birch plywood in thicknesses between 3 mm and 40 mm, in furniture, flooring, platform, dieboard and underlayment grades.", ply)

# ---- Partners
partners = page_hero("Partners", "Coming Soon...", None, "", [("Home", "/"), ("Partners", None)])
partners += WHOLESALE
page("Partners", "Partners", "Partners — coming soon.", partners)

# ---- Contact
contact = page_hero("Contact", "Thank you for your interest. For questions or comments, please use the information listed here. We look forward to hearing from you soon.", "hero", "Birch forest", [("Home", "/"), ("Contact", None)])
contact += contact_section(intro=False) + WHOLESALE
page("Contact", "Contact", "Phone (800) 845-6001. Headquarters in Henderson, NV; East Coast sales office in Salem, MA.", contact)

kit.finish()
