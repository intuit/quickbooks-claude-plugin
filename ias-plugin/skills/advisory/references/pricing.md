# Pricing and the fee

Read this before the first read or question for pricing and the fee,
however it was picked from the /advisory menu.

## The client's own prices

For the period (ask when not named), with the prior period: `reports_profit_and_loss` with
`summarize_by: "Class"` and `compare.prior_year` when the classes carry most of the income, or
else (no class, or income mostly under Not Specified) `reports_run`
`ItemSales` (revenue only, margin where it reports cost). A line with a thin or negative margin,
or revenue growing slower than its costs, is a pricing question for the client. Public price ranges for the industry may add context, cited.

## Whether the fee still fits the work

Compares what the firm's contract with this client allows with the work the books show, so the
accountant knows when to revisit the fee.

1. Find the terms, in this order:
   - `close_preferences_get` (client onboarding saves the terms there): its `rule` steps, each a
     term in its `title` with what to compare in its `detail`.
   - An **Engagement terms** document in the client's Drive folder, when Drive tools are
     available.
   - Otherwise ask the accountant to paste the limits, or skip.
2. Volume, when a term limits transactions:
   - `accounts_search` with `types: ["Bank", "Credit Card"]`, once as it is and once with
     `active: false` (an account closed since still posted in the period), following `next_cursor`
     until it is null for each: every id across the pages.
   - `transactions_search` with those `account_ids`, the period's dates and `limit: 1`:
     `total_count` is the posted count.
   - Waiting rows for the period: `bank_feed_list_connections` names the feed accounts (an
     account under `skipped` instead of `items`: call once more when it is `transient`; still
     missing, its waiting count is unknown). For each, `bank_feed_list_transactions` with
     `state: "Pending"` and the period's `date_from` and `date_to`: its `total_count`, or the rows
     counted across `next_cursor` pages. Show them beside the posted count: waiting rows are work
     the count misses. Rows waiting from outside the period never count toward it.
   - Then read the posted count again. If it changed, a row posted while the waiting rows were
     read: read both once more, and if the posted count still moves, the result is **cannot tell
     yet**, naming the change.
   - Verdict: **over** when a numeric posted count alone passes the limit; **within** only when
     `total_count` is a number, `total_is_lower_bound` is not set, `excluded_types` is absent or
     empty, every account's waiting count is known, the posted count held steady, and posted plus
     waiting is at or under the limit; otherwise **cannot tell yet**, naming what is missing.
   - Use the term's own period and its boundaries (a quarter or year may start in any month, for
     example a contract year from July 1); with no start stated, use calendar periods and say so.
     Count the last full one, and for the current one the complete months, with a pace worded "on
     pace for about <n> if the rest of the period matches".
3. Revenue, when a term sets a threshold: income for the period the term names.

Show each term, the actual figure, the period and the result. Never suggest a new fee unless the
accountant gives one. When a term is over or on pace to pass, offer as choices: a pricing note to
the client, and, for a transaction-volume term only, a volume check each contract period. A
revenue term gets the pricing note alone.

## Pricing note

Show two or three sentences from the accountant to the owner naming the contracted level, the
actual figure and the period, asking to review the engagement. On "Approve", a Gmail draft to the
owner's address from the terms, or the one the accountant names; never sent. Without Gmail, the
text to copy.

## Volume check each contract period

Create it only after the accountant picks it and settles the day and time (default: the 5th of
the month after each of the term's periods ends, 8:00 local). Tell them once that a run reaches <client> only
while Intuit Accountant Suite stays signed in to the firm's Intuit account. Fill in this template, keeping
every numbered line. With `create_scheduled_task` unavailable, give the schedule and this prompt to
paste into `/schedule`, and never say a task was created.

```text
Engagement volume check for <client>. This task only reads.

1. Company: <client>, realm_id "<client realm_id>", a client of <firm>. Call company_directory
   once, then pass realm_id "<client realm_id>" on every Intuit Accountant Suite call. Never call
   company_list, company_select or company_wait, and never run a slash command to change company.
   If Intuit Accountant Suite refuses that realm_id, stop and report that this run could not reach
   <client>. Never use another company.
2. Term: "<term as written>". Limit: <number> transactions per <month / quarter / year>.
3. Period: the last complete contract <month / quarter / year> before today's date. Contract
   periods start on <first period's start date, for example July 1>. With no start stated:
   calendar periods, and the step 7 report says so.
4. Accounts: call accounts_search with types ["Bank", "Credit Card"], then again with the same
   types and active false; for each, while next_cursor is set, call again with it. Use every id
   across both sets of pages, and count only after next_cursor is null for both.
5. Count: call transactions_search with those account_ids, the period's first and last dates and
   limit 1; total_count is the posted count. Call bank_feed_list_connections for the feed
   accounts (one under skipped instead of items: call once more if it is transient; still
   missing, its waiting count is unknown). For each feed account, call bank_feed_list_transactions
   with state "Pending" and the period's date_from and date_to; its total_count, or the rows
   counted across next_cursor pages, is that account's waiting rows for the period. Then call
   transactions_search again as above; if total_count changed, repeat this step once, and if it
   changes again the result is cannot tell yet (the posted count moved).
6. Verdict: over when a numeric posted count alone passes the limit; within only when total_count
   is a number, total_is_lower_bound is not set, excluded_types is absent or empty, every
   account's waiting count is known, the posted count held steady, and posted plus waiting is at
   or under the limit; otherwise cannot tell yet.
7. Report "<client>, <period> (contract or calendar periods): <posted> posted, <waiting> waiting,
   against <limit>: over / within terms / cannot tell yet (why)". Draft nothing, send nothing and change nothing.
8. No bank or card accounts, or a failed call: report what failed and one next action.
```
