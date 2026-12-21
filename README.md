# SS Art Temple

A static, mobile-first catalogue and enquiry cart for the Makrana workshop. The production website is generated from the Python build and uploaded photographs; run the build before previewing locally. Calling, WhatsApp and Google Maps require the corresponding service.

## Deploy from GitHub to Cloudflare Pages

Connect the repository to a Cloudflare Pages project using Git integration. Use these build settings.

| Setting | Value |
| --- | --- |
| Production branch | `main` |
| Framework preset | None |
| Root directory | Repository root |
| Build command | `python -m pip install -r tools/requirements.txt && python tools/build.py --output _site` |
| Build output directory | `_site` |

With automatic deployments enabled, a commit to `main` rebuilds the catalogue and deploys it. The build derives canonical URLs, sitemap entries and WhatsApp design links from the stable Pages project address. When a custom domain goes live, set `SITE_URL` to its full HTTPS address in the Pages build environment and redeploy.

## Upload photographs

Upload the photographs in the **repository root** using these filenames. The build also accepts matching filenames inside the existing product folders. Capitalisation is recognised; use the listed spellings for consistency.

| Collection | Files, in display order |
| --- | --- |
| Marble Mandirs | `m.jpeg`, `m0.jpeg`, `m1.jpeg`–`m30.jpeg` |
| Exterior Marble Mandirs (within Mandirs) | `e1.jpeg`–`e3.jpeg` |
| Marble Fountains | `f1.jpeg`–`f10.jpeg` |
| Marble Handicrafts | `h1.jpeg`–`h21.jpeg` |
| Marble Tulsi Pots | `t1.jpeg`–`t4.jpeg` |
| Marble Jaali (Railing) | `c1.png`–`c5.png` |
| Wall Murals & CNC Designs | `w1.png`, `w2.jpeg`, `w3.png`, `w4.png`, `w5.jpeg` |

There are 80 possible photographs. Missing files are skipped in the public gallery and cart until uploaded; existing slots and internal design references stay stable. The first available photo becomes the collection cover. Uploads to main trigger a rebuild that creates optimised WebP variants, gallery and detail pages, and image sitemap entries. No numbered names are shown to visitors. There are no invented specifications, prices or ratings.

To add verified names, alt text or descriptions, edit the optional `product-details.json`. Example syntax (replace example fields with actual details):

```json
{
  "MD-01": {
    "name": "Client-approved design name",
    "alt": "Visible carving and shape in this photograph",
    "description": "Verified details of this piece.",
    "tagline": "Optional short client-approved phrase"
  }
}
```

## Hero and imagery

The included seven-second, silent `hero1.mp4` is a motion study of the carving reference in the supplied ZIP. Replace it in the repository root with the brand's own H.264 MP4 when available. The original README describes its photographs as placeholders. The editorial crops on this site are presented as design studies, separate from model-specific catalogue photographs. The Tulsi illustration is a botanical category marker. For a client launch, replace these studies and film with approved photography. The hero uses a still on reduced-motion or data-saving settings. The play control lets a visitor opt in.

## Build elsewhere

Use Python 3.10+ and Pillow. From the repository root:

```sh
python -m pip install -r tools/requirements.txt
python tools/build.py --output _site
```

Serve the contents of `_site/` from any static host. Use a fresh output directory when deleting product media. To regenerate the HTML checked into the root for branch-based hosting, run `python tools/build.py` and commit the generated pages and images. Set `SITE_URL` to the final HTTPS address with any project path before building if the production domain changes.

## Content and enquiries

`tools/catalogue.py` holds the six editorial collection stories and FAQs. `tools/build.py` generates the homepage, six content-rich collection pages, 80 photo detail routes, cart, workshop, contact, 404, sitemap, robots and llms.txt. The collection pages are indexable; generic, unlabelled detail routes and the cart are noindex. Pages render useful search-readable content without JavaScript. The small scripts enhance mobile navigation, hero playback, and the enquiry cart.

## Cart and WhatsApp checkout

- Customers can add any available photographed design, adjust quantities, remove designs and continue browsing. Only product IDs and quantities are stored in local storage.
- The cart collects name, phone, optional email, delivery address, city, state, postal code, country and optional requirements. No payment or fixed prices are collected. The workshop confirms pricing and availability.
- The review button creates a draft for the workshop's WhatsApp number, +91 63757 55651, containing all details, quantities and direct product photo links. For unusually large selections it creates multiple labelled drafts.
- The cart also generates downloadable JPG sheets with selected product photos and customer details. Supported mobile browsers can share these sheets. WhatsApp click-to-chat cannot attach files automatically: the customer must send the text draft and attach/share the photo sheet in the same chat.
- Customer details are held in the form and local photo sheet, not written to cart storage or transmitted by the website to a server. There is no payment gateway or backend.

For a GitHub Pages project site, `robots.txt` is also included in the project directory. Crawlers consult the host root for robots rules. Submit the full project sitemap when managing this subpath, or host on a custom domain for a root-level robots.txt. The contact map is an address search, not a claimed map pin.
