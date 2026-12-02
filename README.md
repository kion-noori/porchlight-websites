# Porchlight Websites

A product case study. [Live site](https://porchlightwebsites.com)

I'm Kion Noori. I'm building Porchlight to learn, end to end, how a simple product gets from an idea to paying customers — and I'm using it as the main piece in my product portfolio.

| Phone | Desktop |
|---|---|
| <img src="docs/screenshots/homepage-phone.jpg" alt="Porchlight Websites homepage on a phone" width="280"> | <img src="docs/screenshots/homepage-desktop.jpg" alt="Porchlight Websites homepage on a computer" width="560"> |

## TL;DR

**What.** Simple, mobile-first websites for local service businesses, sold as a free pre-built draft and then **$29/month with no contract** if the owner wants it live.

**Who.** Owner-operators in Tampa Bay (lawn care, pressure washing, pool service, handymen, window tinting, mobile detailing) who have strong, recent Google reviews and a phone number, but no website.

**Status.** 48 drafts have been built. Outreach is just starting, so there is no reply or conversion data yet. Tampa Bay is the test market.

## Problem and customer insight

These businesses already have demand signals: dozens of strong reviews and a working phone number. Their Google listing is their entire online presence. A typical agency website is expensive, comes with a contract, and asks the owner to supply copy and photos — work that is hard to do from a job site.

The insight that shaped the product: the constraint is not that owners don't want a site. It's cost, commitment, and homework. And the first time they see a pitch, it will almost always be on a phone, between jobs.

## Hypotheses being tested

1. A finished draft of *their* site in the first message converts better than a generic offer to "build you a website."
2. A low monthly price with no contract is easier to say yes to than a large upfront project, without looking too cheap to trust.
3. A tight quality gate (strong, recent reviews; no existing site) produces better replies and closes than a high-volume, lower-quality list.
4. Mobile-first design and a short, no-pressure text are the right first touch for this customer.

These are hypotheses, not results. Outreach has not produced enough data to confirm or reject them yet.

## Product decisions as tradeoffs

| Decision | Why | Tradeoff |
|---|---|---|
| Build the draft before the first message | A link to their site, already filled with their reviews and photos, is harder to ignore than a sales pitch | Higher cost per lead, so the list has to stay short and selective |
| Facts only from the business's own Google or Facebook page; ratings and reviews copied exactly; owner named only when confirmed | A wrong fact on a stranger's website is the fastest way to lose trust | Slower builds; some drafts ship with less copy or no owner name |
| At most one faded AI image, and only as a hero background when usable photos are scarce | Real work photos stay real; the line between real and generated stays explicit | Some drafts look thinner than a photo-rich agency site |
| A strict quality gate, including recent review activity and a screen for off-looking review patterns or serious complaints | If my name is on the draft, it should be a business I would be comfortable recommending | Qualified-lead yield in Tampa Bay is thin (see Learnings) |
| Mobile-first layout, checked at four screen sizes before anyone sees it | The owner will open the link on a phone | Desktop is a second pass, not the design target |
| Short, first-person texts I review and send myself, with a clear way to say no | Matches how this customer actually communicates, and keeps every customer touchpoint under my control | Outreach does not scale until the message is proven |
| A simple homepage: four steps, one price, one form | The page is a trust signal; extra copy did not help an owner decide whether to reply | No blog, no case-study grid of real customers, no self-serve checkout |

## MVP scope

**In scope today:** a one-page draft template, a repeatable build and QA process, a lead tracker, a simple marketing homepage, and manual text outreach in one metro and a handful of trade categories.

**Deliberately left out:** self-serve signup and billing, paid acquisition, automated or bulk outreach, a CMS or multi-page custom designs, SEO retainers, and expanding to a new city before the first texts produce a response rate.

The goal of the MVP is to learn whether a free draft plus a $29/month, no-contract offer can convert this customer — not to build a full website platform first.

## How the pipeline works

```mermaid
flowchart LR
    A[Lead discovery] --> B[Quality screen]
    B -->|passes| C[Draft build]
    B -->|does not pass| X[Skip]
    C --> D[Phone and desktop QA]
    D --> E[Preview screenshot]
    E --> F[Text outreach]
    F --> G[Reply: edit the draft, go live]
    F --> H[No reply or no: stop]
```

1. **Lead discovery.** Public listings in the target categories around Tampa Bay: name, phone, rating, review count, and whether a site already exists.
2. **Quality screen.** The gate above. Anything that does not clearly pass is dropped.
3. **Draft build.** One JSON file per business is turned into a one-page site from the shared template (`tools/build_site.py`). Wording comes from the business's own pages.
4. **QA.** Automated checks at 390, 360, 768, and 1,280 pixels wide for sideways scrolling, broken images, cut-off or overlapping text, and the fixed call/text bar covering the footer (`tools/qa.py`), then a visual review of the screenshots.
5. **Preview.** A phone-sized screenshot to include with the text (`tools/preview.py`).
6. **Outreach.** I review the exact text and recipient, then send it myself. Status is tracked in a spreadsheet.

## Metrics I plan to track

Results are **coming soon.** I have not sent enough messages to report a reply rate, and I am not going to estimate one.

When outreach is underway, I will track:

| Metric | Definition |
|---|---|
| Reply rate | Replies / texts sent |
| Draft-to-call | Conversations or calls that follow a draft being opened |
| Conversion | Drafts that go live / texts sent |
| CAC | Time and any direct cost to acquire a paying customer |
| Time per draft | Hours from a passed lead to a QA'd, ready-to-send draft |

## Learnings so far

The main fact on the board is **qualified-lead yield in Tampa Bay is thin.** In the most recent sourcing round, roughly 2 businesses of about 40 listings screened passed the quality gate.

That is the quality-gate tradeoff in practice: I would rather take a small pipeline than pitch businesses I would not put my name next to. It also suggests Tampa Bay may not support a long run of this model at this bar, which is why the next geographic step is gated on early outreach data rather than on building more Tampa drafts.

A related product lesson: small, true wording on the homepage was worth careful revision. The About section now only says things I can stand behind, because the page has to support the same trust standard as the drafts.

## Next steps

1. Send the first texts and record reply rate, draft-to-call, and qualitative objections.
2. After the first ~20 texts produce a response rate, decide whether to stay in Tampa Bay or open a new metro.
3. Use early replies to test first-touch copy, whether $29/month feels easy to trust, and which categories respond best.
4. Keep tightening draft time without relaxing the fact and quality rules.

## What's in this repo

| Folder | Contents |
|---|---|
| [`site/`](site) | Source for [porchlightwebsites.com](https://porchlightwebsites.com) (static HTML and CSS) |
| [`template/`](template) | A draft generated with made-up data ("Example Lawn Co.") so the template can be inspected |
| [`tools/`](tools) | Draft generator, phone/desktop QA, and preview-screenshot scripts, plus a fake example input |
| [`docs/screenshots/`](docs/screenshots) | Screenshots used in this README |

No real businesses, owners, phone numbers, reviews, or photos are in this repo. Everything in `template/` and `tools/` is fictional. Real drafts live on the live site and are not published here.

<img src="docs/screenshots/template-phone.jpg" alt="The made-up example draft on a phone" width="260">

*The example template on a phone. This is a fictional business.*

## How it was built

- **Hosting:** Cloudflare Pages, static files, one project.
- **Site:** HTML and CSS, no framework — the drafts are one page each, and speed on a phone matters.
- **Build and QA:** Python (Pillow for images) and Playwright for the browser checks and screenshots.
- **Tracking:** a spreadsheet for lead status and outreach.

I operate the business with an AI agent handling research, builds, and QA under my review. I own strategy, product decisions, and every customer touchpoint.

## Running the tools

```bash
pip install pillow playwright
playwright install chromium   # or set CHROME_PATH to an installed Chrome

python tools/make_example_assets.py tools/example-assets
python tools/build_site.py tools/example-site.json --assets tools/example-assets --out template
python tools/qa.py --dir template
```

See [`tools/README.md`](tools/README.md) for details.
