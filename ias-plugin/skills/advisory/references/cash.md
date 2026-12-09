# Cash, runway and collections

Read this before the first read or question for cash and runway or collections,
however it was picked from the /advisory menu.

## Cash and runway

Read `reports_run` `CashFlow` by month for the last six complete months, `reports_balance_sheet`
as of today, `reports_run` `AgedReceivables` and `AgedPayables` as of today.

Show cash on hand and average monthly net cash flow. Only when that average is negative: with
cash at or below zero, say there is no runway left; otherwise show cash ÷ the absolute average
monthly net cash flow, worded "about <n> months at the last six months' pace". Then what is due in: receivables by
age, and due out: payables by age. Flag negative cash or bank balances.

## Collections

From `AgedReceivables`: each customer over 30 days with amount and age, oldest first, and the
share of receivables over 30 days. Offer to draft a reminder to each, naming its amount and
invoice (find it with `transactions_search` `types: ["Invoice"]`, `status: "overdue"`).
