# Explain the flagged lines

Read before the first detail report call of a close pack. It holds which detail reports to run,
what to look for, and how a comment is written.

## Which lines

Take the first 8 accounts of `flagged.pnl` and the first 8 of `flagged.bs`. The rest stay flagged
on the page without a comment; count them in the open items. An account's id is the part of its
`key` after `pnl:` or `bs:`.

## Detail reports

Run each with `reports_run`, the client's `realm_id`, `filters: { account_ids: [<the ids>] }`
for all of that statement's chosen accounts in one call, and `page: { offset: 0, limit: 1000 }`.
Follow `meta.page.next_offset` until it is null. If a result is cut (`meta.truncated`), say which
account's postings are incomplete and do not explain that line from them.

P&L, `ProfitAndLossDetail`, one call per month a chosen line was flagged against:

- the closed month (always);
- the prior month, when any chosen line was flagged vs `prior month`;
- the same month last year, when any was flagged vs `prior year`.

Balance Sheet, `GeneralLedger`: a balance moves by the postings between the two dates.

- vs `prior month`: the closed month;
- vs `prior year`: from the day after the same month-end last year through the period end.

Each account's "Total for <account>" row in the General Ledger for the closed month equals that
line's Change vs prior month on the Balance Sheet, and in P&L detail it equals the month's P&L
amount. A paged result's totals cover only that page, so quote a "Total for" row only when the
whole account came back on one page; otherwise quote the change `flux.py` printed. Never add the
postings up yourself.

## What to look for

Read each transaction's date, type, name, memo, split account and amount, and check, in order:

- **one transaction** is most of the change;
- **reclass**: a matching opposite change in another flagged account, or a journal entry moving
  an amount between them;
- **timing**: a charge that posts every month landed just outside one of the months, so one month
  has two and the other none;
- **new or stopped** customer, vendor or line;
- **possible duplicate**: the same amount on the same or the next day or two, or the same
  deposit in two income accounts;
- **reconcile adjustment**: a posting with the memo "Reconcile Adjustment", or to Reconciliation
  Discrepancies. Always an open item.

## The comment

One or two sentences per account, written for the accountant:

- name the change as `flux.py` printed it, then the transactions that explain it, each with its
  date, name or memo, and amount exactly as returned, e.g. "Up $1,800.00 vs May: Check 5,
  J. Alvarez framing labor, $2,400.00 on 06/23/2026, against $600.00 in May.";
- a hypothesis says so ("possibly a duplicate of …");
- when nothing explains it: "Not explained by the transactions; ask the client." and add the line
  to the open items.

Key each comment by the flagged `key` in the notes file.
