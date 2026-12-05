# Changelog

## 0.2.3

- Rename the plugin's display name to "[Retiring] Intuit QuickBooks".

## 0.2.2

- `email-to-estimate-invoice` skill: use only an email connector the user already has connected,
  and no longer add or configure MCP servers.

## 0.2.1

- Describe the bundled QuickBooks connector in the README, `SETUP.md`, and `setup` skill, including
  what its tools can read, send, create, change, and delete.
- Add `privacyPolicyUrl` to the plugin manifest.

## 0.2.0

- Add `.mcp.json` at the plugin root, configuring the `quickbooks` remote MCP server.

## 0.1.0

Initial release.

- Add `analyze-payroll-cost`, `chase-overdue-invoices`, `email-to-estimate-invoice`, `lending`,
  `payroll-employee-onboarding`, `payroll-help`, and `set-base-pay` skills, bringing this plugin
  in line with the full QuickBooks skill set.
- Update tool invocations in the `business-health-check` and `industry-benchmark` skills.
- Shorten the `lending` skill description to pass plugin validation.
- `business-health-check` skill: CFO-style briefing across Profit & Loss, Cash Flow, Balance
  Sheet, A/R Aging, and Sales reports (read-only).
- `industry-benchmark` skill: compare the business or a provided metric against regional and
  national industry peers (read-only).
- `setup` skill: guides users through connecting the QuickBooks connector and troubleshooting
  the connection.
