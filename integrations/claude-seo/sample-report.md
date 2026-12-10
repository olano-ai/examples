<!-- The report file the agent wrote in the sample run on 2026-12-10 (audits/localhost-2026-12-10/REPORT.md in its workspace, 6,109 bytes), as written, except one character: the dash after "SEO Audit" in the title is replaced by a colon, because this repository does not use that dash. -->

# SEO Audit: Juniper & Vale Florists (local preview)

**Audited:** 10 December 2026  
**Target:** `http://localhost:8471/`  
**Business type:** Local florist (inferred from visible page copy; this is a local development host, not a publicly verifiable production domain).

## Verdict
The preview is crawlable and has a sitemap, but it contains at least one broken internal link and a very large hero image. The most useful immediate fixes are to repair the missing workshops destination, compress the hero, and add page-specific metadata to Bouquets. Do not treat this as a complete assessment of the live shop: `localhost` can only be checked from this environment and does not establish what search engines can reach on the public domain.

## Top fixes (priority order)

1. **Fix the broken workshops link (High; easy).** `/weddings.html` links to `/workshops.html`, which returned **404**. Either publish the promised workshop page and include it in the sitemap/navigation as appropriate, or remove/change the link. **Check:** open the link from Weddings and confirm it resolves to a relevant page (HTTP 200); then check the sitemap includes it if it is intended to be indexed.
2. **Shrink the homepage hero image (High; easy/medium).** `/images/hero-peonies.png` returned **200** but is **6,483,243 bytes (~6.2 MiB)**. That can make the first screen slow, especially on mobile. Export an appropriately sized WebP/AVIF (with a sensible fallback if needed), set responsive `srcset`/`sizes`, and keep explicit width/height to prevent layout shift. **Check:** compare transferred bytes in browser DevTools; target a substantial reduction without visible quality loss and confirm the image still displays on mobile and desktop.
3. **Add a meta description to Bouquets (Medium; easy).** `/bouquets.html` has a title and H1, but its `<head>` has no meta description in the fetched HTML. Add a concise, accurate summary covering seasonal bouquets, delivery area and ordering, without promising availability beyond what is true. **Check:** inspect page source and confirm one unique description is present; verify it matches the page.
4. **Give the homepage hero image useful alternative text (Medium; easy).** The homepage `<img src="/images/hero-peonies.png">` has no `alt` attribute. Add concise descriptive text if it conveys information, or `alt=""` if it is purely decorative. **Check:** inspect the accessibility tree or page source and confirm the choice reflects the image's purpose.
5. **Complete local business contact signals and structured data (Medium; verify facts first).** The pages visibly show the shop name, street address, town, phone and opening hours, but no Schema.org JSON-LD was present in the fetched HTML. Add accurate `Florist`/`LocalBusiness`-appropriate structured data, including only verified values and consistent hours/address/phone. Use the real public site URL and coordinates only after confirming them. **Check:** validate the markup with Schema.org Validator and Google Rich Results Test; compare every field against the public business profile and shop details.
6. **Check/resolve the `.example` contact email before launch (High if literal).** The contact page displays `hello@juniperandvale.example`. `.example` is a reserved placeholder domain; if this is literal production content, customers likely cannot email it. Replace it with the monitored public address; if this is sample data for local preview, no production issue is established. **Check:** test the published address from an external mailbox and confirm a reply reaches the shop.

## What I observed

| Check | Result |
|---|---|
| Homepage | `200 OK`, `text/html`, 1,893 bytes; title and meta description present; one H1; basic viewport meta present. |
| `/bouquets.html` | `200 OK`, `text/html`, 1,463 bytes; title and H1 present; meta description absent. |
| `/weddings.html` | `200 OK`, `text/html`, 1,332 bytes; title, description and H1 present; links to missing `/workshops.html`. |
| `/contact.html` | `200 OK`, `text/html`, 978 bytes; title, description and H1 present; contains address, phone, hours and `.example` email. |
| `/robots.txt` | `200 OK`, 67 bytes; allows all user agents and points to `http://localhost:8471/sitemap.xml`. |
| `/sitemap.xml` | `200 OK`, 336 bytes; lists homepage, bouquets, weddings and contact. Does not list workshops (currently 404). |
| `/llms.txt` | `404 Not Found`, 335-byte error response. Optional discovery file, not a search-indexing requirement. |
| Hero image | `200 OK`, PNG, 6,483,243 bytes; homepage image has no `alt` attribute. |
| Sample bouquet SVG | `200 OK`, `image/svg+xml`, 348 bytes. |
| Structured data | No JSON-LD or other structured-data block observed in the four fetched HTML pages. |

## Scope and limitations

- Manually fetched the homepage, three sitemap HTML URLs, `robots.txt`, `sitemap.xml`, `llms.txt`, the linked workshops URL, stylesheet and two image assets. All four sitemap HTML pages returned `200`; the workshops URL returned `404`.
- Responses came from Python `SimpleHTTP/0.6` at `localhost`, over HTTP. That is a local preview environment; TLS, public DNS, deployed redirects, production headers, mobile rendering, Core Web Vitals field data, search-console indexation/traffic, backlinks, and public business-profile consistency were not established.
- No browser lab/performance run or authenticated Google/third-party SEO data was available in this check. No numeric SEO score is given because key scoring inputs were not measured.
- I did not assess search rankings or claim that a missing `llms.txt` harms standard search rankings.

## Suggested order

**Today:** Repair or remove the workshops link; confirm whether the `.example` email is placeholder content; compress the hero.  
**Next:** Add the Bouquets description and hero alt handling. Confirm business facts, then add and validate local-business structured data.  
**After publishing:** Repeat these URL/status checks on the real HTTPS domain, verify sitemap/canonical/robots destinations use that domain, and test mobile loading and the contact path.
