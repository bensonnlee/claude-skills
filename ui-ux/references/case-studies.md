# Case studies — what simplification actually did

Sourced before/after evidence. Use to justify a call, not to decorate.

## What the evidence says, in one place

- **Cutting fields and grouping questions shortens completion.** Removing chrome (progress bars, "your answers so far") changes nothing. Delete chrome freely; fight for every field. (Carer's Allowance)
- **Put the deal-breaker on screen one.** Users who will fail should fail in 30 seconds, not 25 minutes. Drop-off on that screen rises; total completion rises more. (Carer's Allowance)
- **Hide questions until they apply.** Conditional reveal cut incorrect submissions from a 70% rejection baseline. (Help with Fees)
- **Guidance belongs in the form, not beside it.** Separate help docs don't get read. (Help with Fees)
- **Clearer copy on a picker changes behavior.** "Pick up to 3" plus layout change: 1.4 → 2.0 slots per booking. (Prison visits)
- **One opinionated default beats configurability.** Fixed schemas, one workflow, no invented vocabulary → faster ramp-up, less process. (Linear)
- **Speed is a feature.** Sub-100 ms actions + keyboard-first drove the retention metric from 22% to 58%. (Superhuman)
- **Collapse parallel inboxes/views into one.** Three notification streams → one; nine home buttons → four tabs; open to the last thing used, not a dashboard. (Basecamp, Slack)
- **Merge actions.** Many buttons → one Actions menu; cancel + refund → one step; prefill what you already know. (Stripe)
- **Design for the typical user, not the power user you are.** Basecamp's UI had drifted toward staff usage patterns; the fix was removal.
- **Check how the metric is defined before trusting a before/after.** LPA "completion" jumped 28.7% → 70% purely by redefining the funnel.
- **Vendor-funded ROI studies exist for Lightning (341% ROI, ~1 hr/user/wk).** Directionally fine; treat numbers as marketing.

## GOV.UK Carer's Allowance (DWP / GDS) — best quantified

- Moved the "claiming may reduce the cared-for person's benefits" warning from screen ~48 of 50 to screen 1. That page's drop-off 5% → 9%; overall completion +6 pts; time-to-deal-breaker ~25 min → ~30 s.
- Rewrote every question for clarity; added automatic email receipt → fewer inbound calls, ~£60k saved.
- Aggregate: completion 61% → 83%; time 39 min → <25 min; digital take-up 55% → 67%; ineligible claims −41%; ~90% satisfaction.
- Six live experiments: removing the progress indicator and removing the answers-so-far summary had no effect on completion or time. Grouping education questions and dropping optional fields cut average time. Making the help phone number prominent raised calls but not completion.
- Sources: gds.blog.gov.uk/2015/07/21/fail-them-faster · dwpdigital.blog.gov.uk/2015/06/12/carers-allowance-its-not-perfect-it-can-be-improved · gds.blog.gov.uk/2015/11/13/carers-allowance-life-after-transformation · userresearch.blog.gov.uk/2014/09/17/6-case-studies-using-research-and-data-to-improve-a-live-service

## GOV.UK one-thing-per-page

- One question per screen; errors, branching, and save-and-return handled per page; check-your-answers page at the end.
- Rationale: low-confidence users, mobile, error handling. No A/B data — the author says so.
- designnotes.blog.gov.uk/2015/07/03/one-thing-per-page

## GOV.UK Help with Fees (MoJ)

- Baseline: up to 70% of paper applications rejected for errors.
- Hid the capital-threshold question unless relevant; asked about savings only above £3k; put guidance inside the form.
- Incorrect submissions fell significantly (no post figure published).
- mojdigital.blog.gov.uk/2016/03/21/help-with-fees-doing-the-hard-work-so-you-dont-have-to

## GOV.UK Prison visit booking

- Redesigned slot picker (slots on the right, clearer "pick up to 3" copy): average slots per booking 1.4 → 2.0; fewer failed bookings.
- One online process replaced 92 prison-specific phone processes; request takes ~5 min.
- gds.blog.gov.uk/2014/07/15/prison-visit-booking-using-digital-analytics-to-inform-alpha-development · digitaltransformation.blog.gov.uk/2015/03/04/lessons-from-the-sharp-end-...

## GOV.UK Lasting Power of Attorney — measurement warning

- Completion rate 28.7% → ~70% by redefining the funnel (excluding guidance-only visits). No design change.
- dataingovernment.blog.gov.uk/2015/02/25/updating-the-lasting-power-of-attorney-completion-rate

## Linear

- No invented vocabulary (projects, teams — not "initiatives"). Fixed issue properties instead of configurable schemas. One default workflow. Settings deliberately under-built. Backlog intentionally not exhaustive. Decide and move on.
- Claimed: less ramp-up, less process overhead. No published metrics.
- figma.com/blog/the-linear-method-opinionated-software · linear.app/method/introduction

## Superhuman

- Every action <100 ms (later <50 ms). Keyboard-first with command palette and chained shortcuts. Snippets. 1:1 onboarding.
- "Very disappointed if gone" score 22% → 33% (after narrowing to the right user) → 58% three quarters later; roughly half from speed and shortcuts, half from fixing blockers (mobile, search, attachments). Users report ~2× faster inbox.
- review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit · a16z.com/2019/06/27/superhuman

## Salesforce Lightning

- Kanban opportunity view, global search, favorites, reworked page layouts, process automation.
- Nucleus (one insurer, 473 users): ~30 min/user/week saved on finding and editing records; admin reporting in 25% of prior time; 500% ROI.
- Forrester TEI (Salesforce-commissioned, 7-customer composite): up to 25% sales productivity, 341% 3-yr ROI. Vendor-sponsored.
- nucleusresearch.com/wp-content/uploads/2018/10/s159-Salesforce-Lightning-ROI-case-study-Insurance-Company-1.pdf · salesforce.com/news/?p=21623

## Basecamp / 37signals

- Basecamp 3 iOS: merged Pings, Campfires, and notifications into one "Hey!" inbox; nine-button home → four-tab bar; opens to last project, not a dashboard. Cause: UI had been tuned to staff's heavy usage, not typical customers.
- House rules: one focused thing per screen; no badges or counts unless unavoidable; words over icon-only buttons; push complexity to the backend. No metrics.
- signalvnoise.com/svn3/basecamp-3-just-got-a-whole-lot-simpler · jonas.do/writing/2020-07-08-simple-design

## Slack 2023 redesign

- Channels, DMs, apps collapsed into one Home; Activity, DMs, Later split into dedicated views; one Create button; notifications moved out of the main view. No metrics.
- slack.com/intl/en-gb/blog/productivity/a-redesigned-slack-built-for-focus

## Shopify admin

- 2026: collapsible icon sidebar; search, notifications, store picker moved from top bar into sidebar; fewer containers; pages lead with the primary item. No simplification metric published.
- 2017 Polaris: unified nav and icons across web, mobile, POS; higher-contrast palette. No metrics.
- shopify.com/blog/admin-new-look · shopify.com/blogs/blog/215605897-shopify-redesign

## Stripe Dashboard (Oct 2020)

- Customer page rebuilt; several actions merged into one Actions button; receipt dialog prefills email; cancel + refund combined into one step; ⌘+I copies object ID. No metrics.
- stripe.com/blog/dashboard-updates-oct-2020

## Not sourced

QuickBooks, Intercom, Notion, Airtable, Figma — no verifiable primary before/after data found. Don't cite them.