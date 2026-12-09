# Prepare a client meeting

Read this before the first read or question for preparing a client meeting,
however it was picked from the /advisory menu.

Two deliverables for one meeting with this client, built together: a **conversation brief**
(internal, never sent) and a **client brief** (polished, shared after the accountant approves it).
The client brief is derived from the conversation brief: every figure and recommendation in it
traces to the conversation brief's numbers table, and nothing flows the other way.

## Ask first

One message: the meeting's date, time and length, who attends, and the client's goals if the
accountant knows them ("not recorded" is an answer). Suggest the last complete month or quarter
as the period.

## Read

For the period, with the prior period, all read-only and pinned to this client: the profit and
loss (`compare.prior_year`, `pct_of_income`), the balance sheet at the period end, `CashFlow`,
`AgedReceivables` and `AgedPayables`, `BudgetVsActuals` when the client has a budget, the close
state (`company_get_context` books-closed date, `reconciliation_list_accounts` for accounts of type Bank and Credit Card only
(never Equity, Fixed Asset, Other Current Asset, Other Current Liability or Long Term Liability), `bank_feed_list_connections`, uncategorized amounts), and the fee check's terms and
volume when terms exist. Use what this conversation already found instead of reading it again.

From the firm's own books (the firm's `realm_id`), for this client only, by its customer id
found as the Rules say (one exact, active name match): `AgedReceivables` filtered to that id, for
fees the client owes the firm. No single match: the private notes say fees owed to the firm are
not available.

## Conversation brief (internal)

1. **Readiness verdict:** Ready, Ready with caveats, or Not ready, then one line each on the
   close (closed through, accounts reconciled), what is uncategorized or waiting, figures that
   rest on a count or estimate, and what was not read (contracts, payroll reports, documents).
2. **Objectives and the story:** the story in one or two sentences with its numbers, then the
   numbered commitments the accountant wants from the client.
3. **What to cover, in order:** a table: # · Point · Backup (the figure and report) · If they ask
   (the likely question and a plain answer from the figures). Then the minutes to spend where.
4. **Private notes (not for the client):** bold-led lines for fees the client owes the firm,
   contract volume against terms, add-on work worth offering (fee in brackets for the firm to
   confirm), relationship notes the accountant gives, soft spots (estimates and ranges), and tax
   cautions to confirm with the firm's tax lead. A line with nothing to say is left out.
5. **Live meeting notes and commitments:** an empty table (Field · Notes: attendees, what the
   client said, decisions, objections) and a commitments table (Commitment · Owner · Due ·
   Status), for the accountant to fill during the call.
6. **Numbers behind the client brief:** Figure · How it is built · Confidence. **High** = as
   QuickBooks returned it; **Medium** = depends on a count, estimate or open period in the books;
   **Estimate** = a labelled scenario (a pace, a price change, a cash outlook).

## Client brief (to send)

Plain language for the owner, from the accountant, never naming Claude. Header: client · period ·
prepared for <owner> · prepared <date> by <firm>, reviewed by [reviewer] · confidential.

1. **Executive summary:** one sentence on the period, three things that need attention, and the
   decisions needed.
2. **Your goals and what changed:** the client's goals as the accountant gave them, and what
   changed in the period; "not recorded" leaves the goals line out.
3. **KPI snapshot:** KPI · this period · prior period · budget · peer · so what. Revenue, gross
   margin, operating expenses as a share of revenue, net operating income, operating cash flow,
   cash on hand, days sales outstanding. A cell without a source stays empty.
4. **Cash and working capital:** where cash went (operating cash flow, loan payments, owner
   draws), receivables and inventory movement, overdue receivables by customer. An outlook only
   as a labelled estimate with its assumptions.
5. **Budget vs actual:** Line · Actual · Budget · Variance · Cause. Left out without a budget.
6. **Tax and compliance:** only dates and items the accountant confirms; no tax advice.
7. **Recommendations:** # · Recommendation · Goal it serves · Estimated impact · Effort · Priority.
8. **Action plan:** Action · Owner · Due · Status (Not started until agreed).
9. **What we did this period:** the close work the books show (accounts reconciled through a
   date, feed rows categorized, receivables reviewed).
10. **Basis of preparation and scope:** as-of date, accounting basis, unaudited, what rests on a
    count or estimate, peer sources with year, and what the engagement covers.

## Deliver

Build both only after the accountant picks this item. With the Claude Docs tools available: one
doc titled "<client>: advisory brief, <period>" with two tabs, **Conversation brief (internal)**
first and **Client brief (to send)**, following the Docs tools' own guide. Otherwise one Claude
Artifact with the two briefs as separate sections, the internal one marked "internal only".
Without either, show both in chat. Never send the client brief: offer an email draft to the owner
after the accountant has reviewed it.

The doc or Artifact holds the internal brief too, so its link is for the firm only: say so in one
line when it is built. The owner gets the client brief as its own text, in the email draft or a
copy the accountant makes, never the link.
