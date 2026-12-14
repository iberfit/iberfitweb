# Web Excellence 360 — review record
Base: baad6f0ad5e573cc4dbaaa0a8de38c355a8f8078 (6.43.47). Candidate only; do not publish until legal review and all release gates pass.

Implemented: bilingual IRI public presentation; no sample metrics/assessment internals in the four changed HTML routes; public-web privacy expansion; bilingual terms pages; links from home, IRI, privacy and contact; sitemap and version.

Required before release: verify legal identity, RUT and contact channel, retention schedule, processor settings/transfer rules, actual contracting/rebooking/cancellation/withdrawal conditions. Law 21.855 postponed the main amendments in 21.719 to 15 October 2027; current applicable Chilean law remains in force. This is not a legal certification. No change to price, commercial conditions, app or production.

Required technical work: extend exact scope guards from 32 to 34 canonical routes and test bilingual reciprocal metadata, local/remote links, HTTP redirect/HSTS, 404, accessibility, real mobile/tablet/desktop, consent accept/reject/revoke (network evidence), acquisition classification, secret scanning of entire public bundle and history, public asset inventory for internal IRI content, resource budgets and Lighthouse/Core Web Vitals. Check no-JS and orientation selections; local-only guide sends no server form, do not add CAPTCHA without abuse evidence. No performance measurement or secret-free certification claimed. Preserve existing quality gates, never bypass. Existing footer navigation on unedited pages links to privacy, which links to terms; verify sitewide link strategy. CTA hierarchy and compression changes require measured baseline and comparison. Continue Instagram after web release certification; six approved covers unchanged, IRI public benefit only.

## Independent package audit — 14 December

Exact original candidate `98eb61125cc04661411c1815f76500db7f68980e`: 186 SHA-256 hashes matched; 35 HTML, 160 images all with alt and dimensions, no missing internal targets; seven invalid English skip-link fragments found. Baseline browser artifact 16754347188: 102/102 checks, no failures or axe violations, synthetic localhost timing only. Public bundle text scan found no matches for private-key markers, common GitHub/AWS/Stripe credential formats, JWT or quoted secret assignments; this is not comprehensive secret/history scanning. Fixed the seven skip links and completed sitewide legal navigation in product commit `565dff9998383f68680ab33f207c962c2794e506`. Privacy text clarified (enquiry vs technical traffic); terms analytics page group differentiated. Full re-certification required at latest HEAD. No production or legal approval claimed.

## Contact and public-resource hardening

Product commit 9f91900acd9d8f867570cc339e6599973bd25d06: native form submission denied by CSP form-action 'none'; guide hidden until enhanced; direct WhatsApp alternative for disabled or failed JS. No new form endpoint, no CAPTCHA, no external dependency. Added browser fallback cases and one-primary-CTA contract; static checks for public text credential patterns and existing WebP size ceilings (64/128/420 KiB for 640/960/1448 variants). No recompression or layout redesign without measured improvement. Local browser execution blocked by administrative navigation policy and public DNS unavailable, so latest changes require actual Actions and protected preview certification. The earlier 186-file candidate passed integrity verification; this is not a claim about latest HEAD or field performance.

## Contact fallback regression

Run 49301257791: static package passed (187 files), browser failed `/contacto/ disabled-js hidden broken guide`. Root cause: author CSS display:grid overrides native hidden. Product b22f2000cf16455d2de87fa370277a5f287a0ae6 adds scoped versioned CSS with explicit hidden selector for both form and fallback. Original no-JS and blocked-script tests unchanged. Require latest HEAD green before release.

## Public package minimization

Previous candidate fe75fc81ac1c15fa213f3ad08bf27ae02549f32c passed all three workflows and all 188 SHA-256 hashes verified independently. Synthetic browser: 102 checks, zero failures and zero axe violations. Three root Markdown files (40,296 bytes uncompressed) were unnecessary for public delivery; no references found in runtime HTML/CSS/JS/XML/SVG/text/manifest. Starting with 6.43.48 the packaging script excludes those exact documents, rejects unexpected Markdown, and the release controller independently rejects Markdown even in a validly hashed ZIP. Existing source, public content, llms.txt, robots.txt, IndexNow and historical release compatibility preserved. New tests for rejection and clean package; latest CI still required. No deletion from Git and no production change.
