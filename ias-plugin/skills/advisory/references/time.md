# Team time on this client

Read this before the first read or question for team time on this client,
however it was picked from the /advisory menu.

How much work the firm puts into this client, against what it bills. Only for a client of the
firm: the audit log reads a client's books, never the firm's own or a company outside a firm.
Asked for anywhere else, say that in one line, and on the firm offer the practice item (time
entries by client) instead.

Ask the period when not named; suggest the last three complete months.

## Activity in the client's books

`audit_log_read` with `operation: "list"`, one week per call (`start_date`, `end_date`) across the
period, so each page stays whole. It binds the live client: pass no `realm_id`. Every page's
`realm_id` must be the confirmed client's; if any differs, the company changed mid-read: stop,
report nothing, and confirm the client again. A week whose page
says `partial: true` (rows excluded, `may_have_more`, `reached_limit` or `all_excluded`) is
incomplete. Not listed, or a refusal: say the audit log is not available here, and the hours and
rate are not available.

Per person (`actor_label`): pool their events from every week's page, so a sitting that crosses
a week boundary stays one, then sort them by `occurred_at`; an event within 20 minutes of
the one before is the same sitting; a sitting runs from its first event to its last, plus 5
minutes. Sum the sittings. Always word it "about <n> hours of recorded activity in QuickBooks":
calls, email and review outside QuickBooks are not in it. Bank rules, apps and other automated
actors get an event count, not hours.

The audit log also records the client's own users. Before any total or rate, list the people
with their hours and ask once which are the firm's team. Only those count toward the team's
hours and the rate; the others show as the client's own activity. Until the accountant answers,
label the total "activity by everyone who worked in the books".

## The fee

From the firm's own books, with the firm's `realm_id` from `firm_get_context`, for this client
only: this client's customer id there, found as the Rules say (one exact, active name match; say
it was matched by name), then `reports_run` `CustomerSales` for the period with
`filters.customer_ids` set to that id alone. No single match: the fee is not available. Never
read the firm's other customers' rows.

Time entries are left out here: their search cannot be limited to one customer, so it would read
every client's time. The firm's own practice item shows them.

## Show

A table per person: estimated hours and share of the total. Then the fee billed and the effective
rate, fee ÷ hours. With any incomplete week, the total is "at least <n> hours"; with nonzero hours,
the rate is "at most <rate>" for a positive fee, "at least <rate>" for a negative fee, and zero
for a zero fee. With every week complete, "about". With zero hours, the rate is not available.
Two lines on what stands out: effort rising month to month, one person carrying most of the work,
or a rate low enough to be a pricing question.
