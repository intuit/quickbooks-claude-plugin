---
name: books-close-dashboard
description: Build or open a live close dashboard Artifact for an accounting firm that reads every client's month-end close through Intuit Accountant Suite each time it opens. Use for /books-close-dashboard, a request to set up, show, open or refresh a close dashboard ("open my close dashboard"), an overview of where clients are on the month-end close, or when /onboard-accountant finishes ("Onboarding finished. Open my close dashboard."). Read-only; it never changes QuickBooks.
compatibility: Requires the Intuit Accountant Suite accountant tools (firm_get_context, firm_list_closes, firm_check_closes) and Claude Artifacts with connector calls. Viewers need Intuit Accountant Suite connected with access to the same firm.
---

# Close dashboard

Build one live Artifact from `assets/close-dashboard.html`. The page reads every figure through
the viewer's Intuit Accountant Suite connector each time it opens, pinned to the firm it was built for,
even after the conversation switches to a client. The file you publish holds only its
configuration.

## Ground rules

- Read-only. Never post, reconcile or categorize from this skill. Those actions happen in chat
  only when the user asks.
- The dashboard is live. Never ask live or snapshot, and never offer or mention a snapshot. Build
  one only when the user asks for a snapshot (or a static or frozen copy) of a new
  or live dashboard, or asks to refresh or change a page whose JSON has `"kind": "snapshot"`: read
  [references/snapshot.md](references/snapshot.md) before any QuickBooks call for it. A page with
  `snapshot` and no `kind` is an older one; upgrade it to live (section 4), even when its copied
  request says snapshot.
- Never put client names, counts, amounts or dates in a live page's configuration, not even as a
  fallback. The page refuses a configuration that holds figures.
- Never invent a client, count, date or close state. The page shows a client it could not check
  as "Can't read" and leaves it out of every total.

## 1. Confirm the firm

Call `firm_get_context`.

- `is_firm` true: continue with that firm.
- In a client company: say the dashboard would show this one client only, and offer to open the
  company card (`company_list`) so they can choose the firm. Continue with one client only if
  they want it.
- `sign_in_firm` `none` (no company on this sign-in is an accounting firm): when
  `search_mcp_registry` and `suggest_connectors` are listed, search the registry once for Intuit
  QuickBooks and, when it is not connected, call `suggest_connectors` once with that result, as
  their descriptions say, so the user gets a Connect button; take its id from the result, never from
  this skill. Then write "The Intuit Accountant Suite connector works with firms on Intuit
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
- Another company, `sign_in_firm` `listed`: offer the company card (`company_list`) so they can
  choose the firm. `unknown`: say whether this sign-in has an accounting firm could not be
  confirmed, and that the dashboard opens only in a firm with the QuickBooks Online Accountant grant
  or one of its client books. Offer the company card in case their firm is listed, and stop on a no.
- No company, or firm tools not available: say what `firm_get_context` returned and stop.

## Limits

- Call only `firm_get_context`, `company_list` when needed, `search_mcp_registry` and
  `suggest_connectors` once each for the no-firm reply, `firm_list_closes` once, the shell to
  build the page, and the Artifact tool. Do not load other skills. The page checks the clients.
  A snapshot follows its own limits in references/snapshot.md.

## 2. Choose the view

Default to the current close (the last finished month). Ask once what to change; "just build it"
means defaults.
At the end of onboarding (right after `onboard-accountant` creates the scheduled tasks and opens
the setup summary, or on "Onboarding finished. Open my close dashboard."), use the defaults without
asking, and start your reply in section 5 with "**<firm>** is set up." (the firm's name)

- **Period:** `"current"` follows the last finished month as time passes; a `"YYYY-MM"` keeps
  one month. The page has a picker for the six months before the current one.
- **Steps shown:** bank links, bank feed, reconcile, uncategorized, final review, books closed.
  Any can be hidden.
- **Do-by days after the period ends:** bank feed 10, reconcile 13, uncategorized 17, final
  review 19, books closed 20. A client's Books Close due date caps later steps; a broken bank
  connection is always due today.
- **Uncategorized threshold:** default 0.
- **Title:** default "<firm name> close dashboard" when `firm_get_context` names the firm;
  otherwise "Close dashboard". In one-client mode, never use the client name.

## 3. Read the client list once

Call `firm_list_closes` with the realm id from `firm_get_context`, and the chosen `period` when it
is not current. It reads no client books, so it is quick.

- It fails, or `clients_unavailable` is true: say the client list could not be read just now and
  stop. Never build a page that would show the firm with no clients.
- `total` 0: say no client books were found for this firm and stop.
- `close_tracker_unavailable` true: continue; the page says those fields are absent.
- Otherwise say in one line how many client books the firm has and which close it opens on.

## 4. Publish

Build the file from a `<title>` element, `assets/close-dashboard.html` unchanged, this JSON, then
`</script>`. Set `company` to `firm_list_closes company.name` only when `company.is_firm` is true.
In one-client mode use the fixed label `"One client"`; never copy the client name into the live
configuration.

```json
{
  "server": "<the Intuit Accountant Suite connector name the Artifact tool shows>",
  "realm_id": "<firm_list_closes company.realm_id>",
  "company": "<firm name, or One client in one-client mode>",
  "title": "<the title>",
  "period": "current",
  "offsets": { "feed": 10, "recon": 13, "review": 17, "final": 19, "lock": 20 },
  "hide_steps": [],
  "uncategorized_threshold": 0
}
```

Leave out unchanged customization keys; the page uses the defaults. An `advisory` key belongs to
`/advisory`, which fills the page's Advisory tab: never create or edit it here. At the end of
onboarding, `/onboard-accountant` has `/advisory` add a portfolio overview right after you publish,
from the file you built: keep it. In the `<title>`,
escape `&` as `&amp;`, `<` as `&lt;` and `'` as `&#39;`. In the JSON, write every `<` as `\u003c`
so a name cannot end the script tag. Use this one-command build (fill in the title, JSON and
output path); a byte count confirms the file was written:

```bash
T="<this skill's base directory>/assets/close-dashboard.html"
[ -r "$T" ] || T=$(find /sessions -path '*/skills/books-close-dashboard/assets/close-dashboard.html' -print -quit 2>/dev/null)
[ -r "$T" ] && {
  echo '<title><escaped Artifact title></title>'
  cat "$T"
  sed 's/</\\u003c/g' <<'CLAUDEBOOKS_JSON'
<the configuration JSON>
CLAUDEBOOKS_JSON
  echo '</script>'
} > "<output path>.html" && wc -c "<output path>.html"
```

If there is no byte count, find the template and rebuild; never publish an empty file. Publish
with the Artifact tool, declaring that connector with exactly the tools `firm_list_closes` and
`firm_check_closes`, plus `db` (Done, Snooze and review marks, shared by the Artifact's viewers).
When the only Intuit Accountant Suite server is a local one, declare it as `host:<server>`, use that same
name as `server`, and say the page works only for you in the Claude app that has that server
connected. When the Artifact tool cannot declare an Intuit Accountant Suite connector at all, say the
dashboard needs Intuit Accountant Suite under Settings > Connectors with artifact connector calls on, and
stop.

### Change or upgrade an existing dashboard

For a new title, period, hidden step, threshold or do-by day, or to rebuild a dashboard that
shows a code from the page-bug row below, read the existing Artifact, save its full page, and run
this command with only the keys to change (an empty object for none). It keeps the title, every
other key and any `advisory`, and rebuilds from the current template. It drops an older page's
`snapshot`. A `"kind": "snapshot"` page stays one and takes a new `snapshot` in the change; a
change with `server` makes any page live, and one with `kind` and `snapshot` makes it a snapshot:

```bash
T="<this skill's base directory>/assets/close-dashboard.html"
[ -r "$T" ] || T=$(find /sessions -path '*/skills/books-close-dashboard/assets/close-dashboard.html' -print -quit 2>/dev/null)
[ -r "$T" ] && python3 -c '
import json, re, sys
page, template = open(sys.argv[1]).read(), open(sys.argv[2]).read()
title = re.search(r"<title>.*?</title>", page, re.S).group(0)
cfg = json.loads(page.split("id=\"claudebooks-data\">", 1)[1].split("</script>", 1)[0])
change = json.load(sys.stdin)
if not isinstance(change, dict) or "realm_id" in change or "advisory" in change or change.get("kind", "snapshot") != "snapshot" or ("kind" in change and "server" in change): sys.exit("change_invalid")
snap = "server" not in change and change.get("kind", cfg.get("kind")) == "snapshot"
if snap and "period" in change and "snapshot" not in change: sys.exit("change_invalid")
if "snapshot" in change and not (snap and change["snapshot"]["list"]["company"]["realm_id"] == cfg.get("realm_id")): sys.exit("change_invalid")
if not snap: cfg.pop("snapshot", None); cfg.pop("kind", None)
cfg.update(change)
if not cfg.get("realm_id") or not (cfg.get("snapshot") if snap else cfg.get("server")): sys.exit("config_incomplete")
data = json.dumps(cfg, ensure_ascii=False).replace("<", "\\u003c")
open(sys.argv[3], "w").write(title + "\n" + template + data + "\n</script>\n")
print(len(data))
' "<saved page file>" "$T" "<output path>.html" <<'CLAUDEBOOKS_CHANGE'
<the keys to change, as JSON>
CLAUDEBOOKS_CHANGE
```

An older snapshot page has no `server` or `company`: confirm its `realm_id` is the firm's from
`firm_get_context`, and pass `server` and `company` in the change. `config_incomplete`,
`change_invalid`, any other error or no byte count: say so and stop; never publish the output.
Otherwise publish it to the existing Artifact `url` with the connector and `db` declared as in
section 4 (a snapshot page: only `db`). A dashboard for another firm or company is never changed into this one: build a new one.

## 5. Tell the user

Say, briefly:

- The page reads live through each viewer's own Intuit Accountant Suite connection whenever it opens,
  and Refresh rereads it. A viewer approves access on first open and needs Intuit Accountant Suite under
  Settings > Connectors with artifact connector calls on; a plugin-only connection does not
  reach Artifacts.
- It stays on this firm when a chat switches to a client. A viewer whose Intuit Accountant Suite cannot
  read this firm sees a refusal with its code instead of figures.
- It can be shared inside a Team or Enterprise organization. It shows no data to anyone outside
  the organization, and on Pro and Max to anyone but you.
- It checks clients a few at a time and fills in as answers arrive: about 240 on open and the
  rest on a click, up to about 470; past that, ask about a client in chat. An account that was
  never reconciled keeps its client on Reconcile, because the dashboard cannot tell whether it
  had activity.
- **Ask Claude** copies a client task prompt for chat that asks to switch only that conversation
  to the client. Where Intuit Accountant Suite can only change the default company, the prompt has
  Claude say so. Done, Snooze and Mark reviewed are notes on this page, never QuickBooks changes.
- Offer to pin it for easy access, except when /onboard-accountant loaded this skill to finish
  onboarding: after "Onboarding finished. Open my close dashboard.", or right after its chat
  finish ("**<firm>** is set up." once the scheduled tasks were created in chat). It ends that
  turn with its own question. A "show my dashboard" during setup is not the finish: offer to pin
  as usual.

## When the page is not working

Read the code the page shows.

| Code | Fix |
| --- | --- |
| `mcp_unavailable`, `not_granted`, `capability_disabled`, `capability_removed` | Intuit Accountant Suite under Settings > Connectors and artifact connectors on in Settings > Capabilities |
| `server_not_connected`, `needs_reauth` | Add or reconnect Intuit Accountant Suite under Settings > Connectors, then reload |
| `upstream_error` | The viewer has not allowed Intuit Accountant Suite for this page yet: **Allow Intuit Accountant Suite** on the page, or the Artifact's Permissions menu, then Try again |
| `selection_required` | More than one Intuit Accountant Suite connector: choose one in the prompt |
| `not_in_manifest` | Intuit Accountant Suite is turned off for this page, or the connector lacks the firm tools: allow it, or use the accountant connector, then reload |
| `tool_error / unsupported` | The viewer's Intuit Accountant Suite connection cannot read this company as their accounting firm or one of its clients |
| `setup_step` | No company is chosen yet: choose the firm (`company_list`), then reload |
| `tool_error / <other>`, `access_denied / <reason>` | Intuit Accountant Suite's own message, shown on the page |
| `config_invalid`, `config_unreadable`, `unexpected_result`, `realm_mismatch`, `page_error` | A page bug: rebuild it with the command above and update the same Artifact `url` |
| `snapshot_invalid` | A snapshot page's figures are incomplete or inconsistent: take a new one (references/snapshot.md) |
