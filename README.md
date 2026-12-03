# Intuit Accountant Suite

Bookkeeping workflows for accounting firms on Intuit Accountant Suite, in Claude: the firm and its
client books in QuickBooks Online, through the hosted Intuit Accountant Suite connector.

## What you get

**For an accountant**

An accountant starts with `/intuit-accountant-suite:categorize-transactions` to categorize an approved set of bank-feed transactions. The other jobs run on their own:

- `/intuit-accountant-suite:reconcile` to match an account to its statement.
- `/intuit-accountant-suite:review-bank-feed` to open the bank feed.
- `/intuit-accountant-suite:switch-company` to choose the firm or a client company.
- `/intuit-accountant-suite:connect-bank` to see connected banks and cards.
- `/intuit-accountant-suite:onboard` to connect QuickBooks and see which bank and card accounts already feed it.
- `/intuit-accountant-suite:create-reports` for QuickBooks report Artifacts and charts, either live pages that rerun the report each time they open or snapshots that can refresh on a schedule.

## Quick start

1. Upload the Intuit Accountant Suite `.plugin` file in **Cowork → Customize → Plugins** and enable **Intuit Accountant Suite**.
2. Start a new chat or Cowork task and run `/intuit-accountant-suite:categorize-transactions`. The skills load in a normal chat as well as in Cowork.
3. Follow the Intuit Accountant Suite connector's guidance to get started.

See [SETUP.md](SETUP.md) for the full setup walkthrough.

## Skills

**For an accountant**

| Skill | Purpose |
| --- | --- |
| `onboard` | First-time setup: connect bank and card accounts, then suggest one next step from the state of the books (categorize, reconcile, or a live or snapshot health report), with an optional recurring bank-feed check |
| `configure` | Set up Intuit Accountant Suite (slash command only) |
| `categorize-transactions` | Automatically categorize an approved set of bank-feed transactions, posting proposals only after a yes |
| `review-bank-feed` | Open the bank feed MCP App (slash command only) |
| `switch-company` | Open the QuickBooks company picker to choose the firm or a client company (slash command only) |
| `connect-bank` | Open connected bank and card feeds, with Connect a bank (slash command only) |
| `reconcile` | Match a bank or credit-card account to its statement, from the statement figures through a finished session |
| `create-reports` | Build live or snapshot QuickBooks report Artifacts and graphs, with optional scheduled refreshes |
| `qb-labs-feedback` | Send feedback about the Intuit Accountant Suite connector to the team that builds it: a problem, a wrong result, a missing capability, or praise |

## Design principles

- **Write only after approval.** Categorization and reconciliation each show
  what will change and wait for explicit confirmation before changing QuickBooks.
- **Stay grounded in QuickBooks.** Reports and summaries use only values returned by the connector.
- **Connect QuickBooks.** The plugin declares only the Intuit Accountant Suite connector.
