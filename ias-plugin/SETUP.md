# Intuit Accountant Suite Setup Guide

Intuit Accountant Suite is a skills plugin. It bundles no local server and no credentials: every tool comes
from a hosted MCP connector declared in the plugin's `.mcp.json`.

## Install the plugin

1. Use the `.plugin` file the Intuit Accountant Suite team sent you, or build it
   (`node claudebooks/scripts/build-extension.mjs --variant accountant` writes
   `claudebooks/dist/intuit-accountant-suite-<version>.plugin`).
2. In Claude Desktop, open **Cowork → Customize → Plugins**, upload the file, and enable
   **Intuit Accountant Suite**.
3. Start a **new** chat or Cowork task. The skills load in a normal chat as well as in Cowork. A
   conversation that is already open keeps the skill list it started with. If a new chat still
   does not list the skills or the Intuit Accountant Suite connector, quit Claude Desktop completely and
   open it again.
**For an accountant**

4. Type `/` and confirm these commands are listed:

   - `/intuit-accountant-suite:configure`
   - `/intuit-accountant-suite:onboard-accountant`
   - `/intuit-accountant-suite:advisory`
   - `/intuit-accountant-suite:client-requests`
   - `/intuit-accountant-suite:categorize-transactions`
   - `/intuit-accountant-suite:review-bank-feed`
   - `/intuit-accountant-suite:switch-company`
   - `/intuit-accountant-suite:reconcile`
   - `/intuit-accountant-suite:create-reports`
   - `/intuit-accountant-suite:books-close-dashboard`
   - `/intuit-accountant-suite:accountant-reports`
   - `/intuit-accountant-suite:qb-labs-feedback`

If they are missing, remove the installed Intuit Accountant Suite plugin, upload the latest file,
restart Claude Desktop, and open another new chat.
Claude Desktop caches plugins by version, so uploading a file with the same version over an
installed one keeps the old skills.

The guided workflows come only with the plugin. Connecting the Intuit Accountant Suite connector on its own
gives Claude the QuickBooks tools but none of these skills.

**Each seat connects on its own.** A connector belongs to the Claude account that added it. On a
Team or Enterprise plan, everyone who uses Intuit Accountant Suite installs the plugin and adds the
connector on their own seat.

**Add the plugin's connector.** The plugin page lists its own Intuit Accountant Suite connector; click
**Add** on that row and follow the connector's guidance. It is the accountant connector,
not the Intuit QuickBooks one.

The skills are tested on Sonnet. On Haiku, Claude may skip the steps that load another skill or a
skill's reference files, so choose Sonnet for onboarding.

## Connect your services

Follow the Intuit Accountant Suite connector's guidance to get started.

**For an accountant**

Run `/intuit-accountant-suite:categorize-transactions`. After QuickBooks is connected, categorization shows what will post and waits for a yes.

| Connector | `.mcp.json` server | Required | Used for |
| --- | --- | --- | --- |
| QuickBooks | `intuit-accountant-suite` | Yes | Company, accounts, transactions, bank feeds, imports, and reports |

## Considerations

**Where bank transactions wait in QuickBooks**

Bank and card transactions that are waiting to be categorized are on the **For review** tab of
**Transactions → Bank transactions** in QuickBooks Online; older QuickBooks menus call that page
**Banking**. A transaction leaves **For review** once it posts. The ones Claude leaves for you stay
there.

**Declared connectors**

The plugin declares only the Intuit Accountant Suite connector. Connect any other service separately in
Claude if you want it available; Intuit Accountant Suite skills do not depend on it.

**Claude Code**

In Claude Code, Intuit Accountant Suite signs in through its connector in your Claude account, not from
Claude Code itself. Sign in once from Claude chat or Cowork, then continue in Claude Code. If
Intuit Accountant Suite is not in your Claude account yet, add it from Claude's connector directory
(**Customize → Connectors**), not as a custom connector.

In a terminal, Claude Code uses the plugin's own copy of the connector in place of the one in your
Claude account, and that copy cannot sign in. If Intuit Accountant Suite stays signed out there, or
shows no tools:

1. Sign in to Intuit Accountant Suite from Claude chat or Cowork first, as above. With the plugin's copy
   turned off and the connector not signed in, Claude Code has no Intuit Accountant Suite tools.
2. Turn off the plugin's copy for all your projects: add this to `~/.claude/settings.json`,
   keeping your other settings (Claude can make the edit for you when you ask):

   ```json
   "deniedMcpServers": [{ "serverName": "plugin:intuit-accountant-suite:intuit-accountant-suite" }]
   ```

   The skills stay installed. To turn it off in one project folder only, type `/mcp`, select the
   Intuit Accountant Suite server whose name starts with `plugin:` and disable it. Do not choose
   **Authenticate**.
3. Start a new Claude Code session.

**Live report Artifacts**

`/intuit-accountant-suite:create-reports` can build a live Artifact that reruns its report each time someone
opens it. The published page can call only connectors on the viewer's claude.ai account, not the
plugin's `.mcp.json` servers, so live reports need:

- the hosted Intuit Accountant Suite connector added under **Settings → Connectors** on claude.ai, for the
  creator and for each viewer; and
- on Team and Enterprise, an org Owner turning on **Enable artifact connectors** under
  **Settings → Capabilities**; and
- **AI-powered artifacts** turned on under **Settings → Capabilities → Visuals**.

Without all three, the skill builds a snapshot and says what would make it live. Live Artifacts can be
shared inside a Team or Enterprise organization; viewers outside the organization see no data.

**Reports without Artifacts**

To keep a report off hosted pages, ask for it as a table in chat or as a local file. The skill then
publishes nothing. When Artifacts are turned off, reports appear in chat.

**Company choice**

The QuickBooks company you pick is saved for your account, so every conversation uses it until you
pick another.
