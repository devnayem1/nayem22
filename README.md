# Nutmeg Aerial Media — Contest Project Package

A cohesive one-page website concept and matching brand application set built from the client's supplied logo, color references, business card references and brief.

## Package contents
- `website/index.html` — responsive one-page website prototype
- `website/style.css` and `website/script.js` — styling and interactions
- `assets/hero-coastal-estate.png` — generated hero concept image
- `assets/*brand*concept.png` — visual presentation concepts (not production artwork)
- `brand/` — supplied logo crops, transparent-background PNG, and an approximate SVG color trace
- `print/business-card-front-back.pdf` — two-page, front/back print layout
- `print/5-inch-circular-vinyl-decal.pdf` — circular decal layout
- `print/bumper-sticker-10x3.pdf` — bumper sticker layout
- `print/tshirt-back-artwork.svg` — T-shirt back artwork
- `print/PRINT-SPECS.txt` — trim and bleed notes

## Preview
Open `website/index.html` in a browser. The form builds a pre-filled email to `gerry@nutmegaerialmedia.com`; it does not send email automatically. The navigation and responsive menu work locally.

## Elementor / WordPress handoff
This is a working HTML/CSS/JS website prototype, not a native Elementor JSON template or a deployed WordPress installation. To recreate it in Elementor, create a full-width page, set the page layout to Elementor Canvas (or Full Width), then recreate each semantic section using Elementor containers and widgets. Use the supplied CSS as the style reference and map the image/logo assets from `assets/` and `brand/`. The quote form should be connected to an actual form handler (Elementor Pro Forms, WPForms, Fluent Forms, or the client's preferred service) before launch. The current demo form opens the visitor's email application with the message prefilled.

## Accuracy / launch checklist
- Confirm the client's actual phone number, social profile links, service area, and preferred inquiry workflow; none were supplied in the brief, so they have not been invented.
- Replace the sample portfolio/stock imagery with the client's approved real drone photographs before publication. Portfolio note in the website explains this.
- Confirm any claims such as FAA certification and insurance are current before publication; they are included because they appear in the supplied client materials.
- Confirm final printer specifications, color profile, cutline and bleed with the printer.
- The provided logo is based on the supplied raster artwork. The SVG trace is an approximate automated color trace of the supplied raster logo; inspect and clean it before large-format production. The original designer’s AI/EPS/SVG master remains preferable for final production.
- The website prototype is not yet installed on `nutmegaerialmedia.com`; domain/DNS and WordPress access are required for deployment.

## Brand reference
- Navy: `#01306B`
- Cyan: `#29ABE2`
- Charcoal: `#282F3B`
- Deep website navy: `#06182B` (supporting UI color)
- White: `#FFFFFF`
- Existing font references: QARANTA / Proxima Nova Semi Bold. Web fallback stack: Manrope / DM Sans.
