# Snapshot dashboard

Read this only when the user asked for a snapshot, or to refresh or change a `"kind": "snapshot"`
page (SKILL.md ground rules). A snapshot embeds the figures read in this conversation; the page
never calls QuickBooks, and reopening it does not update it. Sections 1 and 2 of SKILL.md apply
as written.

## Read the figures in chat

Call only `firm_get_context`, `company_list` when needed, `firm_list_closes`, `firm_check_closes`,
the shell and the Artifact tool. Retry a failed or pending read at most once; never poll.

1. Call `firm_list_closes` with the firm's realm id, and the chosen `period` when it is not the
   current close. If `clients_unavailable` is true or the call fails, stop. If `total` is 0, say so
   and stop. Follow each `next_offset` with the same realm and period until it is null, and
   combine `clients` in order. Every page must have the same firm, period, server date and total,
   and the combined list exactly `total` unique clients; otherwise stop.
2. Call `firm_check_closes` for those clients in batches of at most 8, with the same firm realm
   id and the list's exact `period`. Keep each row unchanged. Retry `pending` rows once; if still
   pending, record `{ "realm_id": "<id>", "state": "error", "error_code": "timeout", "retriable": true }`.
   Retry a failed batch once, then record each of its clients as `error` with the tool's error
   code. A client you could not reach in the host's call limit is
   `{ "realm_id": "<id>", "state": "unchecked" }`. A firm or permission error for the whole
   request: explain it and stop.
3. Run `date -u '+%Y-%m-%dT%H:%M:%SZ'` after the last call for `captured_at`.

## Build and publish

Build with section 4's command, using this JSON (leave out unchanged customization keys):

```text
{
  "kind": "snapshot",
  "realm_id": "<the list's company.realm_id>",
  "company": "<the list's company.name>",
  "title": "<the title>",
  "snapshot": {
    "captured_at": "<captured_at>",
    "list": <the combined firm_list_closes object, next_offset null>,
    "rows": <the firm_check_closes rows>
  }
}
```

Publish it declaring only `db`: the page itself never calls Intuit Accountant Suite. To refresh a snapshot page or change its period, or
to turn a live page into one, read the figures again and run section 4's change command with
`{"snapshot": <the new snapshot object>}` (add `"kind": "snapshot"` for a live page). `change_invalid`
there means the snapshot is for another company, or `kind` is missing for a live page: fix it
or stop.

## Tell the user

Give the close period and the snapshot's date and time. Reopening the page does not update it; ask
Claude in chat for a new one. Anyone who can open it sees these clients' figures without
QuickBooks access, so keep it private unless the user asks to share it. Then the Ask Claude, marks
and pin points of SKILL.md section 5.
