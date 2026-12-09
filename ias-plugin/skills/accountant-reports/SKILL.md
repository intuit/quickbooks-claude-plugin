---
name: accountant-reports
description: Build an accountant's month-end close pack for one QuickBooks client with Intuit Accountant Suite, in one snapshot Artifact - a close readiness check, Profit & Loss, Balance Sheet, cash flow, trial balance and A/R and A/P agings, a flux analysis of P&L and Balance Sheet changes against the prior month and the same month last year with comments backed by the transactions, and an executive summary. Use when the user invokes /accountant-reports or asks for a close pack, month-end report package, flux or variance analysis, or an executive summary of a client's month. For one report or a chart, use create-reports.
compatibility: Uses Claude Artifacts when the host has them; requires the Intuit Accountant Suite report, bank feed and reconciliation tools, and a shell with python3 (Claude Code, Cowork). Read-only against QuickBooks.
---

# Close pack for a client

Build one snapshot Artifact that tells the accountant how the client's month closed: what is
still open, how the statements moved, and why.

## Ground rules

- Read-only. This skill posts, edits, reconciles and categorizes nothing.
- Every figure in chat or on the page comes from an Intuit Accountant Suite tool or `flux.py`, quoted
  as returned. Never add, subtract or compute a percentage yourself: `flux.py` computes every
  change, and QuickBooks' own report and detail totals cover the rest.
- Never invent a reason for a change. A comment cites transactions from a detail report; a guess
  says it is a guess; a line nothing explains says so and becomes an open item.
- The pack is a snapshot, never live: its comments describe fixed figures.
- A close that is not finished is labelled PRELIMINARY in the title and on the page.

## Limits

- Rerun a failed or incomplete read at most once. After two failed or empty attempts at the same
  report, mark its section blocked or empty, keep going with the others, and say so.
- Call only `company_get_context`, `firm_get_context`, `company_list`, `company_wait`,
  `company_select` (only when one of those results says to), `bank_feed_list_connections`,
  `reconciliation_list_accounts`, `reports_run`, the shell, the Artifact tool, and ToolSearch to
  load them, plus `search_mcp_registry` and `suggest_connectors` once each for the no-firm reply.
  Never wait on a timer or poll.
- Do not load other skills.

## 1. Client, period and thresholds

Load the tools this skill names by their exact names, in one ToolSearch, when any is deferred.

Call `company_get_context` (it gives `server_date` and `books_closed_through`), then
`firm_get_context` when it is listed.

- `firm_get_context`'s `sign_in_firm` is `none` (no company on this sign-in is an accounting firm):
  when `search_mcp_registry` and `suggest_connectors` are listed, search the registry once for
  Intuit QuickBooks and, when it is not connected, call `suggest_connectors` once with that result,
  as their descriptions say, so the user gets a Connect button; take its id from the result, never
  from this skill. Then write "The Intuit Accountant Suite connector works with firms on Intuit
  Accountant Suite (QuickBooks Online Accountant), and none was found for this sign-in. Sign up for
  Intuit Accountant Suite at https://quickbooks.intuit.com/accountants/intuit-accountant-suite/,
  then come back and run this again. For your own business's books, use the Intuit QuickBooks
  connector in Claude instead."
  After it, add "Connect it with the button above." when the button showed; "Connect it in
  Customize, under Connectors." when Intuit QuickBooks is not connected and no button showed (the
  two tools are not listed, or the search found no match); and nothing when it is already connected.
  Then add "If you only need your own business's books, you can disconnect the Intuit Accountant
  Suite connector: open Customize, go to Connectors, select it and choose Disconnect." Give no
  other link or URL. Then stop.
- The conversation is on a client: use it.
- It is on the firm and the user explicitly asks for the firm's own books: use the firm and skip
  `company_list`.
- It is on the firm otherwise, or on no company: this client-only workflow requires choosing a
  client book, so call `company_list` with `client_books: true` and follow its result and
  `company_wait`'s, including `company_select` when they say to. If no client gets chosen, stop and
  say so.

When a client was chosen here, call `company_get_context` again with its `realm_id`. Pass the
client's `realm_id` on every later call except `firm_get_context`, which takes no arguments.

Then ask one question, unless the user already gave both answers:

- **Period:** a whole month. Propose the last finished month before `server_date`; never pick
  one silently.
- **Thresholds:** "I'll flag changes of at least $500 and 25%. OK?" The user may give others.

## 2. Run the pack

Run each with `reports_run`, not the shortcut report tools:

| `id` | `report` | Request |
| --- | --- | --- |
| `pnl` | `ProfitAndLoss` | `period: { start: <first day of the same month last year>, end: <period end> }`, `summarize_by: "Month"` |
| `bs` | `BalanceSheet` | `period: { start, end }` of the month, `compare: { prior_period: true, prior_year: true, change: true, pct_change: true }` |
| `cf` | `CashFlow` | `period: { start, end }` |
| `tb` | `TrialBalance` | `period: { start: <first day of the fiscal year>, end }` (`fiscal_year_start_month`) |
| `ar` | `AgedReceivables` | `period: { as_of: <period end> }` |
| `ap` | `AgedPayables` | `period: { as_of: <period end> }` |

The P&L runs 13 calendar months because QuickBooks' P&L "prior period" is the same number of days,
not the prior month; `flux.py` takes the month, the prior month and the same month last year from
it. A Balance Sheet's prior period is the prior month end, so its own change columns are right.

Section statuses follow the tool results: `meta.no_data` true is an empty section; a failed call,
after one rerun, is `{ "id", "status": "blocked", "heading", "error": { "code", "message",
"next_action" } }`. A refusal (`access_denied`, e.g. the user's QuickBooks role) is an answer, not
a failure: do not rerun it, and make it the same blocked section with the `access_denied` value
(e.g. `roleDenied`) as the `code`, `summary` as the `message`, and its `next_action`.

## 3. Readiness

With the reports in, check three things:

- `books_closed_through` is on or after the period's last day;
- `bank_feed_list_connections`: no `pending_count`, no `needs_attention`, and no `skipped`
  entries. Each skipped feed is a readiness gap; name it from `name` or `account_id` and give its
  `reason`. The company has no bank feeds only when both `items` and `skipped` are empty.
  `pending_count` counts every date, so say "waiting for review", not "in this month";
- `reconciliation_list_accounts`: each Bank and Credit Card account that has a balance on the
  Balance Sheet has `last.statement_ending_date` on or after the period's last day, and
  none has a `beginning_balance_gap` (a reconciled month edited later). Ignore its other account
  types. If the Balance Sheet is blocked, check every Bank and Credit Card account.

A refused readiness read is not rerun: its `summary` is an open item.

When something is open, list it and ask once: "Build it as a PRELIMINARY pack, or finish the close
first?" Continue only on "preliminary". Every open item goes on the page.

## 4. Flag the lines that moved

Write each report JSON block to its own file, one report per shell call, in the folder where you
save files for the user. Use the section `id` as the file name:

```bash
cat > "<folder>/pnl.json" <<'CLAUDEBOOKS_JSON'
<the ProfitAndLoss reports_run JSON block>
CLAUDEBOOKS_JSON
```

Repeat that command separately for `bs.json`, `cf.json`, `tb.json`, `ar.json` and `ap.json` when
those calls returned a JSON block. Do not combine reports in one file or one shell call. Each
report file is the JSON block exactly as returned, minus every row's and total's `path`,
`cell_ids` and `cell_links`, and minus `cells` except entries for columns that never appear in
`values`. **Keep every `id`**: flags and comments use them. Change no label, number or null.

Then write the small pack manifest:

```bash
cat > "<folder>/close-pack.json" <<'CLAUDEBOOKS_JSON'
<the pack manifest JSON>
CLAUDEBOOKS_JSON
```

```json
{
  "title": "Close pack — <client> — <Month YYYY>",
  "company": "<company_name>",
  "period": { "start": "<YYYY-MM-01>", "end": "<YYYY-MM-last day>" },
  "status": "final",
  "thresholds": { "amount": 500, "percent": 25 },
  "notes": ["<data-quality notes>"],
  "sections": [
    { "id": "pnl", "report_file": "pnl.json" },
    { "id": "bs", "report_file": "bs.json" },
    { "id": "cf", "report_file": "cf.json" },
    { "id": "tb", "report_file": "tb.json" },
    { "id": "ar", "report_file": "ar.json" },
    { "id": "ap", "report_file": "ap.json" }
  ]
}
```

- `status` is `"preliminary"` after a preliminary yes, and the title then ends ` — PRELIMINARY`.
- A section with a report result uses its file's base name in `report_file`. A blocked section
  stays inline in the manifest in the blocked shape from step 2 and has no `report_file`.
- Sections go in the order of the table above.

Then run:

```bash
S="<this skill's base directory>/scripts/flux.py"
[ -r "$S" ] || S=$(find /sessions -path '*/skills/accountant-reports/scripts/flux.py' -print -quit 2>/dev/null)
[ -r "$S" ] || { echo "flux.py not found" >&2; exit 1; }
python3 "$S" flag "<folder>/close-pack.json"
```

In Cowork the shell sees the plugin under `/sessions/<id>/mnt/`, not at the base directory; the
`find` covers that. If it prints `flux.py not found` or `python3` is missing, stop and say this
skill needs its script and Python 3 in the shell. When it says a statement `came back cut`, stop
and say so: the pack needs the whole P&L and Balance Sheet (under a caller, `pack: blocked`).
For any other `flux.py:` problem with the manifest or a named report file, fix that file as it
says and run it again, once. It checks the P&L and Balance Sheet subtotals before calculating, so
a missing or changed row fails instead of producing a pack with wrong figures.

It prints:

- `flagged.pnl` and `flagged.bs`: accounts, largest change first, each with `key`
  (`pnl:<id>` or `bs:<id>`), `current`, and the comparisons (`prior month`, `prior year`) that
  crossed both thresholds. A null `pct_change` is a line that is new or had a zero base;
- `headline`: Total Income, Gross Profit, Net Income and Total Bank Accounts with their changes;
- `attention`: Uncategorized, Ask My Accountant, Reconciliation Discrepancies and deleted
  accounts that carry an amount. Each is an open item;
- `counts`: per statement, how many accounts were flagged and how many of them fall outside the
  first 8 that step 5 explains.

An `attention` line means the close is unfinished. If step 3 already got a preliminary yes, do not
ask again. Otherwise, list the attention lines and ask the step 3 PRELIMINARY question once; stop
before step 5 unless the user chooses preliminary, then change `status` to `"preliminary"` and add
` — PRELIMINARY` to the title before continuing.

A positive `change` means the line went up, a negative one down, never judged from `pct_change`.
The line's section (income, expense, asset, liability, equity) says whether that is good or bad.

## 5. Explain the flagged lines

Read [references/flux.md](references/flux.md) before the first detail report call, including when
nothing else in the pack is left to run. It holds which detail reports to run, what to look for,
and how a comment is written. With nothing flagged, skip to step 6 and say so in the summary.

## 6. Summary and open items

The pack is final only when readiness has no gaps and `attention` is empty. Unexplained flagged
lines and `not_drilled` remain open items but do not by themselves make the pack preliminary.

Write the notes file with every comment from step 5, and:

- `summary`: three to six short lines from `headline`: revenue, gross profit and net income with
  their changes vs the prior month and the same month last year; cash (Total Bank Accounts); A/R
  and A/P totals and their oldest bucket from the aging reports' totals; then the three largest
  explained changes, one line each.
- `open_items`: every readiness gap, every blocked section, every `attention` line, every flagged
  line nothing explained, and `counts`' `not_drilled` (flagged lines left without a comment).

Quote amounts exactly as `flux.py` or QuickBooks printed them, with the currency symbol.

## 7. Build and publish

```bash
cat > "<folder>/close-pack-notes.json" <<'CLAUDEBOOKS_JSON'
{ "comments": { "pnl:<id>": "<comment>", "bs:<id>": "<comment>" }, "summary": ["..."], "open_items": ["..."] }
CLAUDEBOOKS_JSON
S="<this skill's base directory>/scripts/flux.py"
[ -r "$S" ] || S=$(find /sessions -path '*/skills/accountant-reports/scripts/flux.py' -print -quit 2>/dev/null)
[ -r "$S" ] || { echo "flux.py not found" >&2; exit 1; }
python3 "$S" build "<folder>/close-pack.json" "<folder>/close-pack-notes.json" "<folder>/<name>.html"
```

It prints the byte count and path, or an error that names the problem (such as a comment for a
line that is not in the statements); fix that and run it again. Do not read the page back.
Publish the file with the Artifact tool, declaring no connectors. The page shows the summary,
open items, the P&L and Balance Sheet with their changes and a Flux comment column, the other
reports, and the 13-month P&L.

Then give a short chat summary: the Artifact's name, PRELIMINARY if it is, three key figures, and
the number of open items. Without an Artifact tool (Claude Code in a terminal, or Artifacts turned
off), publish nothing: give the summary, the headline figures, the open items and every flagged
line with its change and comment in chat, and the page file's path, which holds the full
statements.

## When another workflow loads this skill

A scheduled close task can load this skill by name to build the month's pack. When a workflow loads
it:

- The caller's `args` win: `realm_id`, `period` (`start`, `end`) and `thresholds`. Pass that
  `realm_id` from the first `company_get_context` call on, and skip `firm_get_context`. Ask nothing:
  a readiness gap or `attention` line builds a PRELIMINARY pack, and missing `realm_id` or `period`
  stops with that as the `next_action`.
- Instead of offering next steps of your own, end with the hand-back:
  - `pack`: built, preliminary, or blocked;
  - `artifact`: the Artifact title, the page file's path without an Artifact tool, or blocked;
  - `open_items`: how many;
  - `next_action`: one step for the user when the pack was not built.

## Completion response

End with:

- Pack: built, preliminary, or blocked
- Period and thresholds: as used
- Flagged: how many lines, and how many explained
- Open items: how many
- Artifact: its title, the page file's path without an Artifact tool, or not created and why
