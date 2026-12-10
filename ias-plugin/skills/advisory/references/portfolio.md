# Portfolio overview

Read this before the first read for the portfolio overview, however it was picked: the /advisory
menu, a close dashboard's Start advisory or Update advisory request for the firm, or
`onboard-accountant` at its finish. It works only in the firm: the confirmed `realm_id` is the
firm's (`firm_get_context`'s `active_company.is_firm` true). In a client, say it needs the firm and
offer the menu again.

It compares how every client of the firm is doing, side by side. It reads no client book directly:
the firm tools read them as the firm.

## 1. Read

1. Call `firm_list_closes` with the firm's `realm_id`, and follow `next_offset` until it is null.
   `clients_unavailable` true: say the client list could not be read just now and stop. `total` 0:
   say the firm has no client books yet and stop. Keep the first 40 clients in the list's order;
   with more, the overview says it covers 40 of the total.
2. Call `firm_read_portfolio` with the firm's `realm_id` and those clients' `realm_id`s, 8 at a
   time. Call it once more for the `pending` rows only. A `no_access`, `error` or still `pending` row
   could not be read: leave it out of every total, chart and ranking, and count it in the data
   notes. Never show it as 0.
3. The firm's home currency is `company_get_context`'s for the firm. Totals, KPI tiles, charts
   and rankings use only clients whose `currency` is that one. A client in another currency, or
   with no `currency` returned, is never added in: count it in the data notes, by currency or as
   currency unknown.
4. A figure that comes back `null` (revenue, operating or net income, cash, past due, over 90
   days, employees) is not available for that client: leave it out of that figure's total, chart
   and ranking, never count it as 0, and say so in the data notes.

Each client's figures cover its own fiscal year to date (`fiscal_ytd`), against the same period
last year. Clients' fiscal years can differ; say so in the data notes when they do.

## 2. Work out

Use only the rows read. Round money to whole units, days to whole days and percentages to one
decimal.

For each client:

- **Operating margin:** operating income ÷ revenue × 100, only when revenue is above 0. It leaves
  out other income and expenses, so it shows whether pricing, staffing and costs work together.
  A margin beyond ±100% stays off the chart as `null`, named in the data notes with both amounts.
- **Revenue per employee:** revenue ÷ `employees`, only when both are above 0. `employees` counts
  active employee records on the books, not full-time equivalents; say so in the data notes. With
  0 or `null` employees it is not available.
- **Collection period (days sales outstanding):** open receivables (`receivables.total`, `null` is not available) ÷ revenue × the days in the
  fiscal year to date (`fiscal_ytd` start to end, both counted), only when both are above 0. It
  shows how fast billed work becomes cash. Work in progress is not in QuickBooks: never estimate
  it.
- **Over 90 days:** show `receivables.over_90` when available. Show its share of open receivables
  only when `total > 0` and `0 ≤ over_90 ≤ total`. Otherwise show the amount alone and explain the
  omitted share in the data notes. A positive amount over 90 days is worth following up on.

Then, across the clients:

- **Totals:** revenue, operating income and net income this year and last, cash, open receivables,
  the part past due and the part over 90 days. If showing a past-due share, use clients with both
  figures and show it only when their net total is positive and their net past due is between 0
  and that total, inclusive; name in the data notes how many clients it covers when that is fewer
  than all. Otherwise show the amount alone and explain the omitted share in the data notes. A KPI
  tile's change is in per cent only when last year's total is above 0 and the change is between
  −100% and +500%; otherwise it gives last year's amount instead, as "vs $46 last year". A total adds only the clients that have the figure;
  say in the data notes how many clients it covers when that is fewer than all. The portfolio's
  operating margin is operating income ÷ revenue over the clients that have both, and its collection
  period is open receivables ÷ revenue over the clients that have both, never a client's revenue
  without its operating income or receivables. Name that coverage ("5 of 6 clients") beside the
  ratio; the headline revenue total still counts every client with revenue.
- **Revenue change** per client: (this year − last year) ÷ last year × 100, only when last year is
  above 0.
- **Clients to talk to**, up to 6, most urgent first: an operating loss this year; revenue down 10%
  or more; a collection period over 90 days, or 30% or more past due with at least 1,000 past due
  when both total receivables and past due are positive;
  cash at or below 0; cash from operations below 0; net income above revenue (other income or
  entries to check). Each with what the figures show and one question to ask. For cash at or
  below 0, say where it started the year and what moved it (as "started at −$911,380; operations
  +$16,748, financing +$74,767") when it has a cash flow, and name its accounts below 0 (at most
  3). None: say every client read looks steady.
- **Cash in and out:** `cash_flow` is the Statement of Cash Flows for the fiscal year to date:
  cash at the start, then what operations, investing and financing added or took out, then cash at
  the end. Add the clients that have one. The cash tile's change since the start of the year is
  only for the same clients as its total: give it when every client in the tile has a cash flow;
  otherwise say whose it covers ("+$120,149 since Jan 1 for 2 of 3 clients") or leave it out. When
  a client's `end` differs from its `cash` (an account the cash flow treats differently, or
  entries dated after today), use `cash` for the tile and name the difference in the data notes.
- **Bank accounts:** `cash` adds every bank account (checking, savings and other Bank-type
  accounts); credit cards are not in it. `bank_accounts` lists them, lowest balance first. A bank
  account below 0 is either overdrawn or a bookkeeping problem (a misclassified account, an
  unrecorded deposit): name it, with its balance, when the client is under clients to talk to.
- **Credits:** past due and over 90 days include customer credits as QuickBooks shows them, so
  either amount can be negative. Name clients with negative open receivables in the data notes.
  Omit a collection period or past-due share when total receivables are zero or negative. Omit any
  receivables share above 100%.

## 3. Write

Write the advisory JSON described in [dashboard.md](dashboard.md), step 2, with these sections in
this order. Leave out a section with nothing to show.

```text
{
  "title": "<firm> · Portfolio overview · Fiscal year to date",
  "updated_at": "<run date -u '+%Y-%m-%dT%H:%M:%SZ' now>",
  "sections": [
    { "heading": "Summary", "text": "<one line on the portfolio>", "items": ["<top three findings, each naming its figure>"] },
    { "heading": "Clients at a glance", "kpis": [
      { "label": "Client revenue, fiscal YTD", "value": "<total>", "change": "<vs last year>", "tone": "<positive or negative>" },
      { "label": "Operating margin", "value": "<n.n%>", "change": "<vs n.n% last year>", "tone": "<positive or negative>" },
      { "label": "Cash in bank", "value": "<total>", "change": "<+/−amount since <fiscal year start>>", "tone": "<positive when up, negative when down>" },
      { "label": "Collection period", "value": "<N days>", "change": "<$ over 90 days>", "tone": "<negative above 90 days or with a positive amount over 90, else neutral>" }
    ] },
    { "heading": "Client scorecard", "table": { "columns": ["Client", "Revenue", "Operating margin", "Revenue per employee", "Collection period", "Over 90 days", "Cash in bank"], "rows": [["<client>", "<$>", "<n.n%>", "<$>", "<N days>", "<$>", "<$>"]] } },
    { "heading": "Revenue by client", "chart": { "type": "bar", "format": "currency", "currency": "<code>", "categories": ["<client>"], "series": [
      { "name": "This year to date", "values": [<revenue>] }, { "name": "Same period last year", "values": [<prior revenue or null>] } ] } },
    { "heading": "Operating margin by client", "chart": { "type": "bar", "format": "percent", "categories": ["<client>"], "series": [{ "name": "Operating margin", "values": [<margin or null>] }] } },
    { "heading": "Collection period by client", "chart": { "type": "bar", "format": "number", "categories": ["<client>"], "series": [{ "name": "Days", "values": [<days or null>] }], "caption": "Days sales outstanding: open receivables ÷ revenue × days so far this fiscal year." } },
    { "heading": "Share of revenue", "chart": { "type": "donut", "format": "currency", "currency": "<code>", "categories": ["<client>", "All others"], "series": [{ "name": "Revenue, fiscal YTD", "values": [<revenue>] }] } },
    { "heading": "Cash in and out, fiscal YTD", "table": { "columns": ["", "<N> clients"], "rows": [
      ["Cash at the start of the year", "<total start>"], ["From operations", "<total operating>"], ["From investing", "<total investing>"],
      ["From financing", "<total financing>"], ["Cash now", "<total end>"] ] } },
    { "heading": "Where cash came from and went, by client", "chart": { "type": "bar", "format": "currency", "currency": "<code>", "categories": ["<client>"], "series": [
      { "name": "Operations", "values": [<operating>] }, { "name": "Investing", "values": [<investing>] }, { "name": "Financing", "values": [<financing>] } ] } },
    { "heading": "Clients to talk to", "table": { "columns": ["Client", "What the figures show", "Ask"], "rows": [["<client>", "<figures>", "<question>"]] } },
    { "heading": "Data notes", "items": ["<what was read and when; clients not read; other currencies; fiscal years; employees are active records, not full-time equivalents; cash adds every bank account and leaves out credit cards; the cash flow is net by activity, not each deposit and payment; any cash flow that ends away from cash; work in progress is not in QuickBooks; the 40-client cap>"] }
  ]
}
```

- **Client scorecard:** every client read, by revenue this year, largest first; "not available"
  in a cell that cannot be worked out.
- **Revenue by client**, **Operating margin by client** and **Collection period by client:** the
  12 clients with the most revenue this year, largest first, the same clients in the same order
  in each.
- **Share of revenue:** only with 3 or more clients whose revenue is above 0: the 5 largest and
  one "All others" slice for the rest (left out when there is no rest).
- **Cash in and out, fiscal YTD:** the clients with a cash flow, added up. **Where cash came from
  and went, by client:** the 12 clients whose cash moved the most (the largest of operating,
  investing and financing, either way), largest first. Positive bars are cash in, negative bars
  cash out.
- KPI values and table cells are text with the currency symbol, as "$4,821,300"; chart values are
  the plain numbers.

## 4. Where it goes

Client names appear only on a page: the close dashboard's Advisory tab, or an Artifact the
accountant picks. In chat give only the totals and counts, never a client's name. This holds on
every path: where [dashboard.md](dashboard.md) says to show the answer in chat (the page could not
be saved, `other_firm`, `old_dashboard`, a failed or unconfirmed update), show only the KPI tiles'
figures and the counts (clients read, clients to talk to, not read), never the scorecard, the
charts or the clients to talk to.

- **At the onboarding finish** (`onboard-accountant` loaded this skill after publishing the close
  dashboard): skip Steps 1 and 2 of SKILL.md. Write nothing in chat while reading. Put the JSON on
  that dashboard with [dashboard.md](dashboard.md), step 3, using the page file built and published
  in this conversation as the saved page, then publish to the same Artifact. Then write one line:
  "Your dashboard's Advisory tab now has a portfolio overview of <N> clients." (with
  "<N> of <total>" when capped). Ask no follow-up question: this line ends onboarding. When it
  cannot be put on the dashboard, say in one line that the portfolio overview could not be added
  this time and that Start advisory on the dashboard's Advisory tab adds it later; never show the
  overview in chat.
- **A close dashboard's request:** put it on that dashboard with [dashboard.md](dashboard.md).
- **From the menu in chat:** show the tiles' figures and the counts (clients read, clients to talk to, not read) in a short table, then offer to put the full
  overview on the close dashboard or a page.
