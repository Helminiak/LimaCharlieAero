# E-PROPS nationwide website — draft design requirements

Status: owner-directed draft campaign, not release authority.
Baseline: `20c93ddba1ca384a3ef33620c9749bcf46e6bc88` (existing v103 production source).
Development branch: `feat/eprops-national-market-draft`.
This is the public deliverable specification; supervisor assignment, evidence and review are tracked separately in the authorized coordination issue. Existing AGENTS.md, static-site build, release gates and approved site design standards remain binding.

## Purpose and identity
Create an original, professional, technical, customer-oriented E-PROPS sales and support section within Lima Charlie Aero. Lima Charlie Aero remains the dealer identity: never use E-PROPS USA, sole or exclusive distributor, or language suggesting broader authority. Preserve existing approved site content, design system, navigation, brand, accessibility, source structure, and non-E-PROPS routes. No full-site redesign.

## Six required routes
| Route | Purpose |
|---|---|
| /e-props-dealer-support | Nationwide propeller sales and support; existing canonical URL |
| /e-props-light-sport | Light-sport aircraft including relevant S-LSA/E-LSA applications |
| /e-props-gyroplanes | Gyroplanes, applicable pusher applications |
| /e-props-ultralights | Part 103 ultralights and separately identified lightweight recreational/experimental aircraft |
| /e-props-experimental | Experimental aircraft including manufacturer-supported higher-power direct-drive configurations |
| /e-props-specialized | Motorgliders, glider tugs, trikes and other individually verified specialized configurations |

Design all six within the initial draft; no deferred categories. Market categories are navigation labels, not statements of U.S. airworthiness status or installation eligibility. Provide a distinct certified-aircraft inquiry/authorization path within the relevant pages, using accurate current type certificate and airframe installation evidence; do not fabricate approved aircraft applications. Do not assume all aircraft in a category are compatible. Preserve existing canonical routes and redirects.

## Professional visual design and content hierarchy
- Create a bespoke extension of the existing LCA v103 style, not a generic template and not a reproduction of the E-PROPS France site. Use existing brand typography/color/spacing principles, disciplined grid and readable typography, restrained accents, real product/aircraft photography and evidence-driven technical diagrams.
- First screen answers: what LCA sells, who it serves, why buy from LCA, and how to request a quote. One strong primary action; category navigation; premium product imagery with valid rights. Avoid excessive cards, crowded badges, gratuitous gradients, glowing effects, repeated slogans, filler copy, abstract AI imagery, and invented trust indicators.
- Market pages have a tailored, non-duplicative introduction, relevant aircraft/application illustrations, sourced model/family comparisons, practical purchasing questions, technical explanation and fitment intake. Explain why a specification matters (mass/inertia, gearing, diameter, clearance, thrust/mission tradeoffs), not merely manufacturer marketing. Keep engineering details subordinate to primary sales flow using accessible progressive disclosure and linked articles.
- Use rights-cleared manufacturer photos and factual information with documented provenance; use own real photographs for work proof. Never pass illustrations or stock imagery off as LCA work. Attribute manufacturer testing and distinguish it from LCA measurements. Do not invent product data, fitment, outcomes, availability, certifications, staff or customer testimonials.

## Propeller assurance and evidence
Present a concise process: application intake → configuration and authorization review → selection/quotation → order/fulfillment → installation/measurement support within qualified scope → follow-up. Explain manufacturer LOA pathways, relevant documentation, inspection, balance and coordination with appropriate authorities (including DAR/FAA where applicable). Actual aircraft-specific operating limitations, authorized personnel and approval/flight-test requirements govern; no universal 5-hour test, blanket approval, or claimed authority outside qualifications. Link current manufacturer manuals rather than substituting website content for installation instructions.
Use the existing DynaVibe before/after measurement assets as a real documented example, subject to source association and privacy checks. Describe 1.27 IPS before and 0.04 IPS after as a specific measured result, not promised performance, safety approval, or proof of every cause; retain existing records, measurement context, and source provenance. Verify conditions/aircraft identity when available; disclose unknowns instead of inventing them.

## Results required at draft gate
1. Source/claim register with dated primary references, applicability, evidence category and photo rights. Confirm the exact E-PROPS families, higher-power offerings, and current certification/installation limits.
2. Six-page coherent design and content draft. Provide real rendered desktop (1440px), mobile (390px) screenshots for each, with a readable index/contact sheet and selected intermediate-width checks; not ad-hoc AI mockups or stock screenshots. A staging/local preview is preferred. Existing Cloudflare feature-branch previews are disabled; do not enable production or public preview deployment.
3. A representative accessible request-for-quote / fitment-intake path, linked existing support form, privacy-aware, with form submission mocked in tests. No live message during testing. No paid service changes.
4. Technical validation of content, layout, media, internal links, page-specific SEO, canonical tags/sitemap, responsive design, and regression checks using the repository build/test commands. Preserve baseline features. Include measured results, exact source SHA, screenshots, known limitations, and independent review.
5. A draft campaign package including a proposed Barnstormers advertisement with tagged link and market-specific variants, held until review; no publication or spending.
6. Deliver draft for owner feedback; do not merge into main or deploy. No changes to DNS, production, credentials, unrelated infrastructure, or policy. A future release requires independent exact-SHA sign-off and separate explicit owner permission.

## Acceptance
All six routes present in a reproducible draft; original consistent design; each page distinct and useful; actual technical and product claims verified or clearly held; correct DynaVibe chronology and provenance; marketing copy commercially truthful; no customer/private data or unsupported claims in public repository. No production release from this work.
