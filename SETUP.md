# Setting up QuickBooks

The QuickBooks connector is bundled with this plugin in `.mcp.json` (server name `quickbooks`,
`https://ai-inc.quickbooks.intuit.com/v1/mcp`). Installing the plugin adds it; you then sign in
with your Intuit account.

The user has installed the QuickBooks plugin. First check whether QuickBooks tools are already
available in this session. If they are, tell the user setup is complete and go to Step 2.
Otherwise guide the user through the steps below.

## Step 1: Authorize the bundled QuickBooks connector

1. In Claude Code, run /mcp and select the **claude.ai Intuit QuickBooks** connector.
2. Choose to connect.
3. Log in with the Intuit account for your QuickBooks company, choose the company, grant the
   requested permissions, and return to Claude.

## Step 2: Verify

Test with one read-only request: for example "How is my business doing this month?" (runs the
business-health-check skill against the connected company).

## If something does not work

- QuickBooks shows as disconnected or asks to authorize again: run /mcp, select the
  **claude.ai Intuit QuickBooks** connector, and connect again.
- Wrong company data: disconnect and reconnect, choosing the correct QuickBooks company during
  Intuit sign-in.
