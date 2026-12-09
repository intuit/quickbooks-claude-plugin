# Step 2: the close policy and its checklist

Read this before calling `close_preferences_get` or `close_preferences_setup`, including: right
after Step 1, on a rerun, when the user attaches a close checklist or policy or pastes their close
steps, when a close policy card sends a message ("Here is how we close the month", "Read <file>
again"), and when the user asks to see or
change their close policy or checklist ("show my close checklist", "show my close policies",
"edit my close policy", "reconcile by the 10th instead").

The close policy says what the firm does every month end. It is saved for all clients (the firm
policy, for every client without its own) or for the clients the user picks on the card (a client
policy; each client follows one policy at most), versioned, and nothing in QuickBooks changes. The card
does the asking, the survey, the review and the Save. Your parts: open it, read what the user
attaches or types, pass which connectors you see, run the connectors step after the onboarding
Save, and make plain-words changes.

## Rules

- Only in the firm itself. A close policy tool that refuses because the conversation is in a
  client book: say in one line that close policies are set up in the firm, and offer to switch
  (Wrong firm). Never pass a realm id.
- Never ask the survey questions in chat while a card can show. The card asks them.
- One checkpoint per turn: the card, or one yes-or-no question. After a card shows, write at most
  one short line pointing to it, then end the turn.
- Never name a client book in the chat. The card names them; results carry realm ids only.
- **<firm>** in a line below is the firm the card saves for: `firm_name` from the
  `close_preferences_setup` result that opened the card, never a name from earlier in the chat.
  When it is null, use the name `company_directory` gave that firm's `realm_id`; with no name,
  write "your firm" ("Your firm" at the start of a sentence).
- Never call `close_preferences_save` on your own. The card saves. You save only a change the user
  asked for in chat, after showing it and getting a yes.
- `connected` is the connectors whose tools you can see in this conversation right now, from this
  list: `quickbooks_labs`, `gmail`, `google_drive`, `local_folder` (folder access in Claude
  Desktop), `microsoft_365`, `google_calendar`, `slack`. Pass only ones you actually see. Status is
  never stored.

## Open the card

1. Call `close_preferences_setup` with `connected` straight away; do not call
   `close_preferences_get` first. Setup returns the saved policies itself, and its reply says
   whether one is saved. With no saved policy the card asks "Do you have
   a close checklist or policy document?" with three ways in: attach it, type it, or answer the
   questions. With a saved policy it shows it with Keep it, Change something and Start over (a
   rerun). "show my close policies": pass `view: "policies"`.
2. Write: "Next, let's capture how **<firm>** closes the month, so I can follow it for every
   client. It takes about a minute." on first setup only (setup's reply says no policy is saved);
   on a rerun or a request to see the policies, write nothing more. End the turn.

Call `close_preferences_get` only when the user asks about the saved policy in chat (to show it,
or to change it in plain words, below), or after a `stale_object`.

## Read a file or typed text

The user attaches a file in the chat, or the card sends their typed text ("Here is how we close the
month: ..."). Read it yourself. A PDF of 10 pages or fewer: read the whole file at once, with no
page range (page ranges need a PDF tool that may not be installed). Longer: read it in page
ranges; when a page-range read fails, read the first pages you can without one, and never stop
before trying that. Only when nothing can be read, say so in one line and offer to paste the
steps or answer the questions. The file itself never reaches Intuit Accountant Suite; only the steps you
pass to setup do, and for typed text the text itself (`typed_text`, never stored).

1. Decide what it is: a checklist (steps), a policy (rules and standards), both, or neither. Neither
   (a bank statement, an invoice, a photo of something else): say in one line what it looks like
   and that it is not a close checklist or policy, and offer the questions instead. Do not call
   setup. Stop.
2. A file, with the Artifact tool available: build the checklist page instead of a card, as
   [Build the checklist page](#build-the-checklist-page) says, and stop here. Without the Artifact
   tool, pick only the **3 steps that matter most** for closing the month, so onboarding stays
   short. Prefer steps you do for them (categorizing, reconciling, reports) over manual steps and
   rules, and keep the firm's own words. Count roughly how many other steps the document has, for
   `more_in_document`. Do not list the rest or the lines you left out; they are added later.
   Typed text: every line becomes a step (the user typed only what they want).
   Turn each picked line or sentence into a step in the firm's own words (`title`), with the line
   it came from as a short `quote`:
   - categorizing or coding bank feeds: `categorize`; posting everything by month end:
     `post_by_month_end`; asking clients: `client_questions`; receipts: `receipts`; reconciling:
     `reconcile`; financial statements and other reports: `reports` (QuickBooks names
     `ProfitAndLoss`, `BalanceSheet`, `TrialBalance`, `AgedReceivables`, `AgedPayables`, anything
     else `{ custom }`); variance or flux review: `flux_analysis`. Each at most once: merge
     duplicates. A missing receipt the client is asked for: `receipts` `when_missing:
     "ask_client"` (just listed: `"list_for_me"`); flagged changes the client explains: flux
     `on_flagged: "ask_client"` (explained in notes: `"explain_in_notes"`). Statements kept in
     QuickBooks Online itself (statements in QBO): `statement_sources: [{ "custom": "QuickBooks
     Online" }]`, a saved preference only.
   - "always", "never", "all the time", "every time": a `rule`. Anything Claude cannot do itself:
     `manual`.
   - Days and dates become `schedule`: "every Monday" `{ frequency: "weekly", weekday: "mon" }`,
     "by the 5th" `{ frequency: "monthly", day_of_month: 5 }`, "month end" `{ frequency:
     "month_end" }`, "quarterly" `{ frequency: "quarterly" }`.
   - Settings only when the text says them; leave them out otherwise. `came_from` is `file` for a
     file and `text` for typed text.
3. Typed text only (a file's starter pick has no `unused_lines`): lines you leave out go in
   `unused_lines` with why ("Not monthly, so I left it out", "A rule I
   didn't turn into a step"), with the `step` it would become. Client names, emails and other
   client details: `unused_lines` with why "Client details are never saved" and no `step`.
   Per-client sections ("For Bayside Bakery: reconcile weekly") are not split into client policies
   in this version: list them as unused with why "Client-specific; set it up for that client from
   your policies".
4. Call `close_preferences_setup` with `connected` and `found`: `source` (`file` or `text`),
   `source_kind`, `file_name`, `file_type` and `more_in_document` (omit it when the document has no
   other steps) for a file, `typed_text` (what they typed) and `unused_lines` for text, and
   `steps`. When the card asked for this policy by name (its context says who it
   applies to), pass `target` with `applies_to` and `policy_id` as the context gives them.
5. Write one line: "I picked the 3 steps from **<file name>** that matter most, to get you started.
   Check them on the card." For typed text:
   "I turned that into <N> steps. Check them on the card and save." End the turn.

## Look again

The card sends "Read <file> again and look for: <hint>" or "Read <file> again from scratch." Its
context lists the steps on the card with the user's edits.

- The file is still in this conversation: read it again for that hint (or in full). Call
  `close_preferences_setup` with every step from the card's context, edits kept (same titles,
  schedules, settings and `came_from`), plus the new ones with `second_look: true`. Write one
  line: "I read it again and found <N> more steps, marked Found on second look. Your edits are
  kept."
- Nothing new: call setup the same way with no new steps and write "I read it again and didn't
  find anything else about <hint>. If it's there, tell me roughly where, or add it with + Add a
  step."
- The file is no longer in the conversation: ask the user to attach it again. Do not call setup.

The card sends "Read <file> again and add the rest of the steps." (Add the rest now), or later the
user says "add the rest of my close policy" with the document attached: read the whole document.
Call `close_preferences_setup` with the steps from the card's context, edits kept, plus every other
step with `second_look: true` and the lines you left out as `unused_lines`; no `more_in_document`.
Outside the card (a later chat), first call `close_preferences_get` and pass the saved steps
instead, with `target` naming that policy. Write one line: "I added the other <N> steps from
<file name>, marked Found on second look." 

## Build the checklist page

For an attached file. The accountant reviews it in a private Artifact page (the document beside an
editable checklist), not on the card, then presses **Send to Claude**: the page sends you the
checklist as a comment (it arrives like a message from the user) and saves itself with the
reviewed checklist in its data (`review`). Where it cannot send a comment, it only saves, and the
user says "done". Where it can do neither, it offers Copy prompt and the user pastes the prompt
back. Nothing reaches Intuit Accountant Suite until you open the card from that checklist.

1. Tag every line of the document once, in order, at most 300 (each at most 300 characters; past
   300 set `truncated: true`):
   - a heading: `{ "kind": "heading", "text" }`;
   - a monthly close step: put it in `steps` (in document order, mapped as in step 2 of
     [Read a file](#read-a-file-or-typed-text), `came_from: "file"`) and tag the line `{ "kind":
     "step", "text", "step": <its index in steps> }`. Each structured type at most once: a second
     categorize, reconcile and so on is a suggestion, not a step;
   - a line that could be a step but you are not sure, or a duplicate type: `{ "kind":
     "suggestion", "text", "why": "Would become a receipts step", "step": { ... } }`;
   - quarterly or annual work: `{ "kind": "left_out", "text", "why": "Not monthly, so it stays out
     of the close" }`; a context sentence: `left_out` with why "Context, not a step".
   - **A line with client names, emails or phone numbers is never put in the page.** Count those
     lines in `client_lines_left_out`.
2. Build the file from `assets/close-checklist.html` (this skill's folder): a `<title>` ("<firm>
   close checklist", with `&` `<` `'` escaped), the template unchanged, then this JSON with every
   `<` written `\u003c`, then `</script>`:

   ```text
   { "title": "<firm> close checklist", "file_name": "<file name>", "client_lines_left_out": <n>,
     "truncated": <bool>, "steps": [ ... ], "lines": [ ... ] }
   ```

   ```bash
   T="<this skill's base directory>/assets/close-checklist.html"
   [ -r "$T" ] || T=$(find "$HOME/.claude" /sessions -path '*/skills/onboard-accountant/assets/close-checklist.html' -print -quit 2>/dev/null)
   [ -r "$T" ] && {
     echo '<title><escaped title></title>'
     cat "$T"
     sed 's/</\\u003c/g' <<'CLAUDEBOOKS_JSON'
   <the JSON>
   CLAUDEBOOKS_JSON
     echo '</script>'
   } > "<output path>.html" && wc -c "<output path>.html"
   ```

   No byte count: find the template and rebuild; never publish an empty file.
3. Publish it with the Artifact tool, with `capabilities: { "artifact": {}, "comments": {} }` (Send
   to Claude sends the checklist as a comment and saves the page) and icon `checklist`. It is
   private to the accountant. Keep its `url`.
4. Write one line, then end the turn: "I put **<file name>** beside the checklist I read from it.
   Change anything there, then press Send to Claude." Never repeat the document's text in chat and
   never name a client.
5. A change asked in chat ("add the fixed assets section"): the page may hold edits you have not
   seen. First read the page (Artifact `read` with its `url`) and take its data JSON (the
   `claudebooks-data` script). Start from the checklist the user gave you last, never an older one:
   - correcting a step setup refused: the exact checklist setup refused (the comment or prompt you
     passed it), not the page's saved `review`, which may be older;
   - otherwise, whichever came later in this conversation: a prompt the user pasted (or a comment
     sent from the page), or the page's sent `review` (its `items`). From pasted steps, build
     `items`, each `{ "step": <pasted step>, "title": <its title>, "from": "typed" when came_from is
     "added" else "file", "line_at": -1 }`;
   - neither (sent nothing yet): `steps` and the line tags that point at them, as your first read.
   Change only what was asked (a new step is `{ "step": { "step_type": "manual", "title",
   "came_from": "added" }, "title", "from": "typed", "line_at": -1 }`); a checklist holds at most 60
   steps. Set `review` to those `items`, `checklist` rebuilt from them (as the prompt's JSON), and no
   `sent_at`. Saving reloads the page and replaces anything changed there and not sent, which you
   cannot see. So unless the user just sent it, ask first in one line: "Did you change anything on
   the page since you last sent it? Send it first, or say go ahead and I'll replace it." End the
   turn, and rebuild only after they send it or say go ahead. Then rebuild the page from the template
   with that JSON (step 2), publish to the same `url`, and say in one line what changed, then "Check
   it on the page and press Send to Claude."

## The page was sent

- **A comment from the page** reaches you (sent to Claude from the checklist page) with the text
  "Use this close checklist for my firm, reviewed in the checklist page. …" and its JSON: it is the
  checklist itself. Go on as in [Steps pasted back from the page](#steps-pasted-back-from-the-page)
  with its steps; do not read the page for it. Answer in the chat (the card is there); in the
  comment thread, at most one line pointing to the chat.
- **The user says they sent it**, or "done", "sent", "it's ready" while the page is open, or your
  host reports a new version of the page:

1. Read the page (Artifact `read` with its `url`) and take `review.checklist` from its data JSON:
   `source`, `file_name` and `steps`. A `review` without `sent_at` was rebuilt by you and not sent
   yet, so it counts as no `review`. No sent `review`: say "I don't see a sent checklist yet. Press
   Send to Claude on the page (or Copy prompt and paste it here)." and end the turn.
2. Go on as in [Steps pasted back from the page](#steps-pasted-back-from-the-page) with those steps.
   A refused step there is corrected as in step 5 above, published to the same `url`, and the user
   is asked to check it and send again.
3. The same checklist again: do nothing more than one line pointing to the card. That is a
   `sent_at` you already opened the card for; a "done" right after a comment you already handled;
   or a new version of the page right after such a comment (the page saves itself after sending
   the comment) whose `review.checklist.steps` match the comment's steps (same titles, types and
   order).

## The sample

The card sends "Show me the sample close policy and checklist." (Start from a sample), or the user
asks for a sample or an example close policy.

1. With the Artifact tool: build the page as in [Build the checklist page](#build-the-checklist-page)
   step 2, with the `<title>` "Sample close checklist" and `assets/sample-close-checklist.json`
   (this skill's folder) as the JSON, unchanged: `sed 's/</\\u003c/g' "<skill dir>/assets/sample-close-checklist.json"`
   in place of the heredoc. Do not read, rewrite or shorten the sample. Publish it with
   `capabilities: { "artifact": {}, "comments": {} }` and icon `checklist`.
2. Write one line, then end the turn: "Here's a sample close policy beside its checklist. Use it as
   it is or change anything, then press Send to Claude."
3. A sent or pasted checklist is handled as in [The page was sent](#the-page-was-sent), like any
   reviewed checklist.
4. Without the Artifact tool: call `close_preferences_setup` with `connected` and `found`:
   `source: "file"`, `file_name` "Sample month-end close policy and checklist", `reviewed: true`
   and the sample's `steps` (each as `{ "step": ... }`). The card asks what the sample leaves open
   and shows the review.

## Steps pasted back from the page

The user pastes "Use this close checklist for my firm, reviewed in the checklist page. Open the
close policy card on the review." with a JSON block: `source`, `file_name` and `steps`.

- Call `close_preferences_setup` with `connected` and `found`: `source: "file"`, `file_name`,
  `reviewed: true` and `steps` (each pasted step as `{ "step": ... }`, unchanged). When the card
  asked for this policy by name, pass `target` as its context gave it. The card opens on the
  review: anything the file didn't say, who it applies to, then Save (and, during onboarding, the
  connectors step in the chat).
- Setup refuses a step (a setting that doesn't fit): the page cannot edit settings. Say in one line
  which step and why, and ask how they want it (for a reports step, which reports). Then correct
  that step in the page as in [Build the checklist page](#build-the-checklist-page) step 5, publish
  to the same `url`, and ask them to check it and send again (or copy the prompt again). Do not
  guess a fix.
- Write one line: "Here's the checklist for **<firm>** on the card. Choose who it applies to and save."

## After Save

### Onboarding: the connectors step

On the firm's first policy the card's button reads "Save and send to Claude". However the steps
came in (survey, attached file, typed text, the checklist page), it saves, then posts "I saved my
close policy. Which connectors does my close need?" Its context lists the connectors the saved
policy needs, each with what it is for, and the `policy_id`. The card cannot see connectors; you
can.

1. Check your own tools for each connector listed. Intuit Accountant Suite is always there.
2. **All there:** one line, for example "Gmail and Google Drive are connected, so your close can
   run." Then go to step 5.
3. **Some missing:** name only those, one per line with what the close uses it for, then: "Connect
   <it/them> in Settings, then Connectors (in Claude Code, /mcp). Tell me when you're done, or say
   'skip for now'." Write nothing else, call no other tool, and wait.
4. **The user replies** ("done", "ok", anything): check your tools again. Never take "done" as proof.
   Still missing: name what is still missing in one line and ask again; offer "skip for now" once
   more. "Skip for now": a run that needs a missing connector asks for the files first; say that in
   one line.
5. Call `close_preferences_setup` with `view: "wrap_up"`, `policy_id` from the card context, and
   `connected` (what you see now). It opens Finish setup, onboarding's last step. Then read
   [schedule-and-finish.md](schedule-and-finish.md).

Sources no connector covers (a client portal) are listed in the context too: say once that the run
asks for those files, and never ask the user to connect them.

### Any other save

The card posts no message after Save or Keep it; its context says what happened ("saved a
version", "kept the saved policy"). Write nothing about it on your own.

The next time you reply in this conversation after such a save, check your own tools for the
connectors the saved policy needs (Gmail for email drafts; the receipt and statement sources) and,
only when one is missing, add one line: "To run your close I still need <connectors>. Connect
<it/them> in Settings, then Connectors (in Claude Code, /mcp)." Never claim a connector is
connected without seeing its tools.

## Change it in plain words

A change asked in chat while a card's review is open and not saved (its context says "review, not
saved yet"): say to use Edit on that step in the card, then Save. Do not save from chat over it.

The user asks for a change to a saved policy in chat ("reconcile by the 10th instead", "turn off
the flux analysis", "add a step: review loan schedules", "apply it to all clients").

1. Call `close_preferences_get`. Find the policy: the firm policy unless the user names a client's.
2. Show the change in one or two lines: the step as it is now and as it would be. Ask "Save this as
   version <N+1>?" and end the turn.
3. On yes: call `close_preferences_save` with `firm_realm_id` (from `close_preferences_get`),
   `action: "save"`, `policy_id`, `expected_version`
   (its `live_version`), the same `applies_to` (`{ kind: "firm" }`, or `{ kind: "clients",
   client_realm_ids }` with the policy's `client_realm_ids`), `version: { source: "edit" }` and every step,
   keeping each `step_key` and changing only what was asked (`came_from: "edited"` on a changed
   step, `"added"` on a new one). "apply it to all clients" for a client policy: `action:
   "make_firm_default"` with that policy's `expected_version` and `firm_policy`, the live firm
   policy as `close_preferences_get` showed it (`{ policy_id, expected_version }`), or null when
   there is none.
   To change which clients a client policy covers ("use it for Bayside too"): client names are
   only on the card, so open it with `close_preferences_setup` and `view: "policies"`, and say to
   press Edit on that policy and pick the clients under "Apply it to". Never guess a realm id.
4. `stale_object`: someone else saved first. Call `close_preferences_get`, show the newer policy in
   one line, and ask again.
5. A saved change to when a scheduled step runs (the day or cadence of categorize, reconcile or
   reports): each run re-reads the policy, but the scheduled task itself still fires on the old day.
   A task runs every client in its scope, so offer to move it only when the changed policy is the
   one the tasks were scheduled from (the firm policy, or the client policy whose clients the tasks
   run for). Any other client policy: say in one line that its clients still run on the shared
   task's day, and change no task. Otherwise, after the save, add one line: "Your scheduled <task> still runs on <old schedule>. Update it to
   <new schedule>?" and end the turn. On yes:
   - List your host's scheduled tasks first, then update the one with the same name: only its
     schedule changes; its name, time, time zone and prompt stay as they are. Never create a second
     task, and change no other task.
   - Confirm in one line: "Your <task> task now runs on <new schedule>." Call no close preferences
     tool and open no card.
   - No scheduled-task tool here: say so and give the new schedule to change by hand.
   Other changes (settings, titles, a new manual step) need no task change: say nothing about tasks.

"show my close checklist": call `close_preferences_get` and show the live steps however the user
asks (a list, a table, or a page). Do not open the card unless they ask to change it.

## Without cards

When the host cannot show cards (Claude Code in a terminal), or the user says the card did not
appear, ask in one chat message, numbered, answered in one reply:

1. How often should I categorize and match bank and card activity, and on which day? (Weekly, Monday)
2. When a transaction needs the client: an email draft I write and you send, leave it in the feed
   for you to follow up with the client, or your own process (tell me how)? (Email draft)
3. Where do receipts come from, or do you not collect them? When one is missing, should I ask the
   client for it (the way you reach clients) or list it for you? (Google Drive; ask the client)
4. Where do bank statements come from? A scheduled reconciliation needs at least one. (Google
   Drive)
5. Reconcile and run reports monthly once statements are in, or by a day of the month? (By the 5th)
6. If a reconciliation doesn't balance: find the difference and report it to you, ask you first,
   or fix it and propose an adjusting entry for your approval? (Find it and report it)
7. Which reports: Profit and Loss, Balance Sheet, Trial Balance, variance and flux analysis, A/R
   and A/P aging? With flux, when a change is flagged: explain it in your notes, or draft a
   question to the client? (P&L and Balance Sheet; explain in notes)
8. Anything else your firm does every close?

Say suggested answers stand for anything left out. "Our own process" needs their description
(`process_note`, saved but never repeated in chat beyond what they wrote); without one, ask for
it before saving. Show the checklist that makes in a short list,
ask "Save this for all your clients?", and on yes call `close_preferences_save` with `source:
"survey"` and the questions left unanswered in `skipped_questions` (`categorize`,
`client_questions`, `receipts`, `statements`, `close_timing`, `variance`, `reports`, `manual`).
After that save, schedule the close in chat as
[schedule-and-finish.md](schedule-and-finish.md) says for no cards.
