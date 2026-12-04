---
name: setup
description: Connect and troubleshoot QuickBooks for this plugin. Use when the QuickBooks tools are unavailable, unauthenticated, or failing, when the user has just installed the QuickBooks plugin, or when the user asks how to connect QuickBooks, sign in to QuickBooks, or fix a QuickBooks connection error.
---

# QuickBooks Plugin Setup

The QuickBooks connector is bundled with this plugin in `.mcp.json` (server name `quickbooks`),
so the QuickBooks tools come from that server. Follow SETUP.md at the plugin root — the same
steps are summarized here.

## Check the connection first

Check whether QuickBooks tools (names starting with `qbo_` or containing `quickbooks`) are
available in this session. If a read-only tool such as `company_info` succeeds, setup is
complete — tell the user and stop.

## Step 1: Authorize the bundled QuickBooks connector

1. In Claude Code, run `/mcp`, select the **claude.ai Intuit QuickBooks** connector, and connect.
2. Log in with the Intuit account for the QuickBooks company, choose the company, and grant the
   requested permissions.

## Step 2: Verify

Run a read-only test such as "How is my business doing this month?".

## Troubleshooting

- **Disconnected / asks to authorize again**: run `/mcp`, select the **claude.ai Intuit QuickBooks**
  connector, and connect again.
- **Wrong company data**: disconnect and reconnect, choosing the correct QuickBooks company
  during Intuit sign-in.
