# Put the review on the close dashboard

Read this when the request asks to put the advice on a close dashboard Artifact (the
dashboard's Start advisory or Update advisory request). The answer for the picked item goes on
that Artifact's Advisory tab instead of a new Artifact or the chat. Only that first pick goes
on the dashboard: answer later picks in chat unless the accountant asks to put one there.

1. Save the dashboard's full current page to a file: the raw HTML of the Artifact the user
   selected, or the saved file that reading it by its link names. A summary is not the page. When
   you cannot get the full page, cannot edit that Artifact, or have no link after asking once, show
   the answer in chat and say why.
2. Write the answer as the advisory JSON, replacing any earlier one. These sections suit a
   health check; use the headings that fit the picked item:

   ```text
   {
     "title": "<client> · <item> · <period>",
     "updated_at": "<run date -u '+%Y-%m-%dT%H:%M:%SZ' now>",
     "sections": [
       { "heading": "Summary", "text": "<one line>", "items": ["<top three findings>"] },
       { "heading": "Key numbers", "table": { "columns": ["", "<period>", "<prior period>", "Change"], "rows": "<measure>", "<value>", "<value>", "<change>" } },
       { "heading": "Findings", "items": ["<severity> · <finding>. <source>: <evidence>. Why it matters: <why>. Action: <action>"] },
       { "heading": "Questions for the client", "items": ["<question>"] },
       { "heading": "Data notes", "items": ["<note or source with its link>"] }
     ]
   }
   ```

   Every value is a quoted string, with the figures written as they came back, except a chart's
   numbers. A section has a `heading` and at least one of `text`, `items`, `table`, `kpis` or
   `chart`. Leave out a section that would be empty. A table row has one cell per column; write
   "not available" for a missing figure. The dashboard shows nothing on its Advisory tab when any
   of this is broken.

   Two more section keys draw figures in the QuickBooks data visualization style. Use them where a
   picture reads faster than a table, and keep a table for exact figures:

   - `kpis`: up to 6 headline tiles, each
     `{ "label": "Revenue, fiscal YTD", "value": "$4.82M", "change": "+8.4% vs last year", "tone": "positive" }`.
     `change` and `tone` are optional. `tone` (positive, negative or neutral) colors the change
     line and says whether the change is good for the business, not its sign: expenses that rose
     are negative.
   - `chart`:
     `{ "type": "bar", "format": "currency", "currency": "USD", "categories": ["<label>"], "series": [{ "name": "<series>", "values": [<number or null>] }], "caption": "<optional note>" }`.
     `bar` compares categories such as clients or accounts (up to 24, drawn as horizontal bars);
     `line` is a trend over periods, oldest first; `donut` is the shares of one whole (one series,
     up to 13 slices, none negative; put the rest in one "All others" slice). Bar and line take up
     to 6 series. `format` is `currency` (with the figures' ISO `currency` code), `percent` (12.5
     for 12.5%) or `number`. Values are plain numbers copied from tool results, never estimated;
     `null` is not available. The page draws the colors, axes, legend and a Show data table.
3. Run this command with `firm_get_context`'s `active_company.realm_id` and `firm_realm_id`
   (empty when null). It checks that the page is the confirmed company's own or its firm's (a
   one-client page takes only that client's review), checks the advisory JSON as the dashboard
   does, sets only `advisory` in the page's JSON, keeps every other key as it was, and rebuilds
   from the current template:

   ```bash
   T="<this skill's base directory>/../books-close-dashboard/assets/close-dashboard.html"
   [ -r "$T" ] || T=$(find /sessions / -path '*/skills/books-close-dashboard/assets/close-dashboard.html' -print -quit 2>/dev/null)
   python3 -c '
   import json, re, sys
   from datetime import datetime
   page, template = open(sys.argv[1]).read(), open(sys.argv[2]).read()
   title = re.search(r"<title>.*?</title>", page, re.S).group(0)
   cfg = json.loads(page.split("id=\"claudebooks-data\">", 1)[1].split("</script>", 1)[0])
   realm, firm = sys.argv[4], sys.argv[5]
   if cfg.get("realm_id") != realm and (firm == "" or cfg.get("realm_id") != firm): sys.exit("other_firm")
   if "snapshot" in cfg and "kind" not in cfg: sys.exit("old_dashboard")
   a = json.load(sys.stdin)
   txt = lambda v: isinstance(v, str) and v != ""
   strs = lambda v: isinstance(v, list) and len(v) > 0 and all(isinstance(x, str) for x in v)
   num = lambda v: v is None or (type(v) in (int, float) and v == v and abs(v) != float("inf"))
   def chart(c):
     if not isinstance(c, dict) or c.get("type") not in ("bar", "line", "donut"): return False
     if c.get("format") not in (None, "currency", "percent", "number") or (c.get("caption") is not None and not txt(c["caption"])): return False
     if c.get("currency") is not None and not (isinstance(c["currency"], str) and re.fullmatch(r"[A-Z]{3}", c["currency"])): return False
     k, s = c.get("categories"), c.get("series")
     if not (strs(k) and all(k) and len(k) <= 24 and isinstance(s, list) and len(s) > 0): return False
     if (len(s) != 1 or len(k) > 13) if c["type"] == "donut" else len(s) > 6: return False
     return all(isinstance(x, dict) and txt(x.get("name")) and isinstance(x.get("values"), list) and len(x["values"]) == len(k)
       and all(num(v) and (c["type"] != "donut" or v is None or v >= 0) for v in x["values"]) for x in s)
   kpis = lambda k: isinstance(k, list) and 0 < len(k) <= 6 and all(isinstance(t, dict) and txt(t.get("label")) and txt(t.get("value"))
     and (t.get("change") is None or txt(t["change"])) and t.get("tone") in (None, "positive", "negative", "neutral") for t in k)
   def section(s):
     if not isinstance(s, dict) or not txt(s.get("heading")): return False
     t, i, x, p, c = s.get("text"), s.get("items"), s.get("table"), s.get("kpis"), s.get("chart")
     return (t, i, x, p, c) != (None,) * 5 and (t is None or txt(t)) and (i is None or strs(i)) and (p is None or kpis(p)) and (c is None or chart(c)) and (x is None or (
       isinstance(x, dict) and strs(x.get("columns")) and isinstance(x.get("rows"), list) and len(x["rows"]) > 0
       and all(strs(r) and len(r) == len(x["columns"]) for r in x["rows"])))
   def when(v):
     try: return bool(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]+)?Z", v) and datetime.strptime(v[:19], "%Y-%m-%dT%H:%M:%S"))
     except (TypeError, ValueError): return False
   if not (isinstance(a, dict) and txt(a.get("title")) and when(a.get("updated_at")) and isinstance(a.get("sections"), list)
       and len(a["sections"]) > 0 and all(section(s) for s in a["sections"])): sys.exit("advisory_invalid")
   cfg["advisory"] = a
   data = json.dumps(cfg, ensure_ascii=False).replace("<", "\\u003c")
   open(sys.argv[3], "w").write(title + "\n" + template + data + "\n</script>\n")
   print(len(data))
   ' "<saved page file>" "$T" "<output path>.html" "<confirmed realm_id>" "<its firm_realm_id>" <<'CLAUDEBOOKS_ADVISORY'
   <the advisory JSON>
   CLAUDEBOOKS_ADVISORY
   ```

   `other_firm`: say the dashboard belongs to another company or firm and show the answer in chat.
   `old_dashboard`: say the dashboard is an older version that must be updated first (ask Claude to
   refresh the close dashboard), and show the answer in chat.
   `advisory_invalid` (it matches the dashboard's rules in step 2), any other
   error, or no byte count: fix the input and run it once more. If it fails again (for example
   the template or python3 is missing), show the answer in chat and say why. Never publish a page
   you typed by hand. Publish the output to the dashboard's same Artifact link without passing
   capabilities, so it keeps the ones it has.
4. Once the Artifact tool confirms the update, say in one line that the advice is on the
   dashboard's Advisory tab and that anyone who can open the dashboard sees it. If it refuses or
   cannot confirm the update, show the answer in chat and say why. Then ask the follow-up question
   from SKILL.md's "3. Do the pick".
