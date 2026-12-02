# Porchlight Websites: a product case study

**Live site:** [porchlightwebsites.com](https://porchlightwebsites.com)

I'm Kion Noori. Porchlight Websites is a small product I started on my own: simple, good-looking websites for local service businesses, for **$29 a month with no contract**. I'm building it to learn how a product goes from an idea to real customers, and this repo is the write-up of how I'm doing it: who it's for, the decisions I made and why, how the pipeline works, and the code behind it.

| On a phone | On a computer |
|---|---|
| <img src="docs/screenshots/homepage-phone.jpg" alt="Porchlight Websites homepage on a phone" width="280"> | <img src="docs/screenshots/homepage-desktop.jpg" alt="Porchlight Websites homepage on a computer" width="560"> |

## The problem

Around Tampa Bay there are plenty of local service businesses (lawn care, pressure washing, pool service, handymen, window tinting, mobile detailing) that are clearly good at what they do. They have dozens of strong Google reviews and a phone number, but no website. Their Google listing is their whole online presence.

Most of these owners aren't avoiding a website because they don't care. A typical agency quote is expensive, comes with a contract, and asks the owner to write copy and collect photos, which is a lot to ask of someone who spends the day on a job site.

## The customer

An owner-operator who:

- runs a local service business in Tampa Bay,
- has strong, recent Google reviews and a working phone number,
- has no website today,
- will see my message on their phone, probably between jobs.

That last point shaped most of the product.

## The offer

- I build a **free draft** of their site first, using only what's already public about their business.
- They look at it on their phone, tell me what to change, and I change it.
- If they like it, it goes live at their own web address for **$29 a month**, no contract.
- If they don't, they owe nothing and I don't contact them again.

## Product decisions, and why

**Mobile first.** Every lead gets my message as a text with a link, so the first view of the site happens on a phone. I design and check phone layouts first and treat desktop as the second pass. Each draft is checked at four screen sizes before I show it to anyone (see `tools/qa.py`).

**Build the draft before the pitch.** "I can make you a website" is easy to ignore. A link to *their* site, already built with their reviews and their photos, is not. It costs me more time per lead, so it also forces me to be selective about who I build for.

**Facts only from the business's own pages.** Every draft is built from the business's own Google or Facebook page. Ratings and review counts are copied exactly. Reviews are quoted, not paraphrased. I only name the owner if their reviews or Facebook page confirm it. I never use another company's photos. Getting a fact wrong on a stranger's website is the fastest way to lose their trust.

**A strict quality gate for leads.** I only build for businesses with a strong, current track record: no existing website, a phone number on their listing, a high rating across a meaningful number of reviews, and recent reviews. I also look for signs I shouldn't pitch them (review patterns that look off, hostile replies to customers, complaints about no-shows or deposits). If I'm putting my name next to a business, it should be one I'd be comfortable recommending. Fewer, better leads beat a long list.

**One AI image at most.** When a business has few usable photos, a draft can use a single faded AI-generated image behind the hero text. Anything that shows a business's actual work is a real photo from their own pages. I track real versus AI photo counts for every draft so I never blur the line.

**Human, low-pressure outreach.** Messages are short, written in first person, and sent as texts from my own phone, one at a time. No jargon, no price in the first message, and a clear, easy way to say no and not hear from me again.

**A simple homepage.** The homepage explains four steps, shows the price, and has one form. I cut anything that wasn't helping an owner decide whether to reply. Small copy changes (for example, rewording my About section so it only says what's true) were worth doing carefully, because the page is a trust signal.

## How the pipeline works

```mermaid
flowchart LR
    A[Lead discovery] --> B[Quality screen]
    B -->|passes| C[Draft build]
    B -->|doesn't pass| X[Skip]
    C --> D[Phone and desktop QA]
    D --> E[Preview screenshot]
    E --> F[Text outreach]
    F --> G[Reply: edit the draft, go live]
    F --> H[No reply or no: stop]
```

1. **Lead discovery.** Search public listings for local service businesses in my target categories around Tampa Bay and collect the basics: name, phone, rating, review count, whether they have a site.
2. **Quality screen.** Apply the gate above. Anything that doesn't clearly pass is dropped.
3. **Draft build.** Fill in one JSON file per business and generate a one-page site from the shared template (`tools/build_site.py`). Services and wording come from the business's own pages.
4. **Phone and desktop QA.** Automated checks at 390, 360, 768 and 1280 pixels wide: sideways scrolling, broken images, cut-off or overlapping text, and the fixed call/text bar covering the footer (`tools/qa.py`). I then review the screenshots by eye.
5. **Preview screenshot.** A phone-sized screenshot of the draft to go with the text (`tools/preview.py`).
6. **Text outreach.** I review the exact text and recipient, then send it myself. A tracker in Google Sheets keeps the status of every lead.

## What's in this repo

| Folder | What it is |
|---|---|
| [`site/`](site) | The source for [porchlightwebsites.com](https://porchlightwebsites.com): static HTML and CSS. |
| [`template/`](template) | A draft site generated with made-up data (the fictional "Example Lawn Co."), showing what each draft looks like. |
| [`tools/`](tools) | The draft generator, the phone/desktop QA script, and the preview screenshot script, with a fake example input. |
| [`docs/screenshots/`](docs/screenshots) | Screenshots used in this README. |

No real businesses, owners, phone numbers, reviews or photos are in this repo. Everything in `template/` and `tools/` is made up. Real drafts live on the live site and aren't published here.

<img src="docs/screenshots/template-phone.jpg" alt="The made-up example draft on a phone" width="260">

*The example template on a phone. It's a fictional business.*

## How I built it

- **Hosting:** Cloudflare Pages, static files, one project.
- **Site:** plain HTML and CSS. No framework, because the sites are one page each and speed on a phone matters.
- **Build and checks:** Python (Pillow for images) and Playwright for the browser checks and screenshots.
- **Tracking:** Google Sheets for the lead tracker and outreach status.
- **An AI agent as my team.** I run this with an AI agent doing much of the research, building and checking, and I'm upfront about that. My job is the part that's hard to delegate: deciding who the customer is, setting the rules (the quality gate, the fact rules, the tone of the texts), reviewing the work, and approving every message before it goes out. Learning to direct an AI team well, with clear rules and a review step, is a skill I'm building on purpose.

## Status

- **48 draft sites built** for businesses that passed the quality gate.
- **Outreach is just starting.** I'm sending the first texts myself.
- I'm treating Tampa Bay as a test market. The number of businesses that pass the gate has been thin, so I expect to try another city once I see how the first texts land.

## Results

*Coming soon.* I haven't sent enough messages to have a reply rate, and I'm not going to guess at one. When I do, this section will cover texts sent, replies, drafts that were edited, sites that went live, and what I learned from the ones that didn't.

## What I'm still figuring out

- Whether a free draft in a text is the right first touch, or whether a shorter message that offers the draft would work better.
- Whether $29 a month feels easy to say yes to, or too cheap to trust.
- Which categories reply best, so I know where to focus.
- How to keep drafts accurate and personal without it taking an hour each.

## Running the tools

```bash
pip install pillow playwright
playwright install chromium   # or set CHROME_PATH to an installed Chrome

python tools/make_example_assets.py tools/example-assets
python tools/build_site.py tools/example-site.json --assets tools/example-assets --out template
python tools/qa.py --dir template
```

See [`tools/README.md`](tools/README.md) for details.
