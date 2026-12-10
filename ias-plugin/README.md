# Intuit Accountant Suite

Bookkeeping workflows for accounting firms on Intuit Accountant Suite, in Claude: the firm and its
client books in QuickBooks Online, through the hosted Intuit Accountant Suite connector.

Some connector tools only read QuickBooks data; others can create or update records.
Tools can send invoices, estimates, reminders and payment links; delete invoices, estimates and
recurring invoice templates; or prepare bill payments. They cannot complete payments, submit payroll
or change user access.

## What you get

**For an accountant**

An accountant starts with `/intuit-accountant-suite:categorize-transactions` to categorize an approved set of bank-feed transactions. The other jobs run on their own:

- `/intuit-accountant-suite:reconcile` to match an account to its statement.
- `/intuit-accountant-suite:review-bank-feed` to open the bank feed.
- `/intuit-accountant-suite:switch-company` to choose the firm or a client company.
- `/intuit-accountant-suite:advisory` to prepare an advisory review of one client, with findings and questions for the client.
- `/intuit-accountant-suite:client-requests` to email a client questions about specific transactions and track the replies.
- `/intuit-accountant-suite:create-reports` for QuickBooks report Artifacts and charts, either live pages that rerun the report each time they open or snapshots that can refresh on a schedule.
- `/intuit-accountant-suite:books-close-dashboard` for a live dashboard of every client's month-end close and what to work on next, reread through Intuit Accountant Suite each time it opens.
- `/intuit-accountant-suite:accountant-reports` for a client's month-end close pack: readiness, statements, flux analysis and an executive summary.
In a client's bank feed, select up to ten For review transactions and choose **Ask client** to
prepare questions in chat. For the close, choose **QuickBooks email** as the client-question
method; existing Gmail-draft policies keep their behavior. Every email waits for your approval
of its recipient and exact text. Scheduled runs check replies and prepare questions for review;
they do not send email. Update or recreate existing host scheduled close tasks to pick up these
instructions; installing the plugin does not rewrite saved tasks.

## Quick start

1. Upload the Intuit Accountant Suite `.plugin` file in **Cowork → Customize → Plugins** and enable **Intuit Accountant Suite**.
2. Start a new chat or Cowork task and run `/intuit-accountant-suite:categorize-transactions`. The skills load in a normal chat as well as in Cowork.
3. Follow the Intuit Accountant Suite connector's guidance to get started.

See [SETUP.md](SETUP.md) for the full setup walkthrough.

## Skills

**For an accountant**

| Skill | Purpose |
| --- | --- |
| `configure` | Set up Intuit Accountant Suite (slash command only) |
| `onboard-accountant` | Setup for an accounting firm: pick the firm and stay on the firm itself, with its clients on a read-only card |
| `advisory` | Prepare a read-only advisory review of one client: its books read for the period, how current they are, findings with their evidence, and questions for the client, for the accountant to review |
| `client-requests` | Email a client numbered questions about specific transactions, sent only after the accountant approves the email, then track the replies and turn the answers into proposals |
| `categorize-transactions` | Automatically categorize an approved set of bank-feed transactions, posting proposals only after a yes |
| `review-bank-feed` | Open the bank feed MCP App (slash command only) |
| `switch-company` | Open the QuickBooks company picker to choose the firm or a client company (slash command only) |
| `reconcile` | Match a bank or credit-card account to its statement, from the statement figures through a finished session |
| `create-reports` | Build live or snapshot QuickBooks report Artifacts and graphs, with optional scheduled refreshes |
| `books-close-dashboard` | Build a live close dashboard that reads every client's close through the connector, read-only |
| `accountant-reports` | Build a client's month-end close pack: readiness check, statements, flux analysis with explained changes, and an executive summary |
| `qb-labs-feedback` | Send feedback about the Intuit Accountant Suite connector to the team that builds it: a problem, a wrong result, a missing capability, or praise |

## Design principles

- **Write only after approval.** Categorization and reconciliation each show
  what will change and wait for explicit confirmation before changing QuickBooks.
- **Stay grounded in QuickBooks.** Reports and summaries use only values returned by the connector.
- **Connect QuickBooks.** The plugin declares only the Intuit Accountant Suite connector.
