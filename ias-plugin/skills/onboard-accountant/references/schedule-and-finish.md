# Step 3: schedule the close, review the setup, finish

Read this after the connectors step of onboarding (see "After Save" in close-policy.md), and before
you schedule, create or show any scheduled task.

During onboarding you open **Finish setup** with `view: "wrap_up"`: the progress so far (close
policy, connectors, schedule, review, done) and the schedule. Outside onboarding ("schedule my
close"), `view: "schedule"` opens the plain schedule. Either way, Create locks the schedule and
sends "Create my scheduled close tasks."; you create the tasks, then open **Review your setup** with
`view: "finish"` and build the close dashboard in that same turn, with a portfolio overview of the
clients on its Advisory tab. There the accountant can still
change the policy, then presses **Finish setup**: the card shows "Onboarding complete" with the
summary and sends nothing. Not now on the schedule goes straight to Review your setup with no turn
of yours, so its Finish setup sends "Onboarding finished. Open my close dashboard.". The card tells you what
happened through its context, silently; it posts a message only when you have to act.

## Rules

- Scheduled tasks live in your host (Cowork's scheduled tasks, or Claude Code's `/schedule`
  routines). Intuit Accountant Suite never stores them, and its tools cannot create them.
- Never claim a task was created unless your host's tool said so for that task. A task your tool
  updated (same name, step 1 of Create the tasks) was updated, not created.
- **<firm>** in a line below is the firm the tasks are for: `firm_name` from the latest
  `close_preferences_setup` result, never a name from earlier in the chat. When it is null, use the
  name `company_directory` gave that firm's `realm_id`; with no name, write "your firm" ("Your
  firm is set up." at the start of a sentence).
- Never use a tool that lasts only for this session (Claude Code's `CronCreate` ends with it).
- Each task only prepares work: nothing posts, sends or reconciles without the accountant's yes.
- The tasks come from the saved policy, derived by the card or by `close_preferences_setup`: never
  write your own task list or prompt. The one exception is a schedule the accountant changes in
  chat (below).
- Never name a client book in the chat, and never write tool, argument or field names. A task's
  prompt is shown in chat only when there is no tool to create it (below).
- While the card is on screen, open no other close policy card, except Review your setup after you
  create the tasks (below).

## Create the tasks

**"Create my scheduled close tasks."** The card's context lists each task to create: name,
schedule, cron, time zone, who it runs for (realm ids) and the full prompt. The card shows these
tasks locked; nothing on it says they exist yet.

Never call `close_preferences_setup` with `view: "schedule"` for this message: the tasks are in the
context, and a second schedule card would offer Create again.

1. When your host's tool can list scheduled tasks, list them first: a task with the same name (a
   rerun, or a second Create) is updated with the new schedule and prompt, never created again.
2. For each other task, call your host's scheduled-task tool once with that name, schedule and time
   zone, and the prompt exactly as given. Never stop to ask about a schedule or a prompt.
3. Call `close_preferences_setup` with `view: "finish"`, `policy_id` (from the context),
   `scheduled` (only the tasks your tool confirmed, with the schedules they were created with; []
   for none) and `scheduled_for` (the tasks' `runs_for`). It opens "Review your setup", where the
   accountant checks everything, can still edit the policy, and presses Finish setup (which sends
   nothing). Also pass `connected`: the connectors the card's context lists (what you checked).
   When an edit there changes a task's timing, the card blocks Finish setup until the accountant
   presses Update the schedule and Create again; you then update the tasks with the same names
   (step 1) and open Review your setup again.
4. Write one line about the tasks, counting each by what your host's tool reported for it: "I
   created <N> scheduled tasks for **<firm>**, for <all its clients, or N clients>." When some were
   updated: "For **<firm>**, I created <N> scheduled tasks and updated <M>." (leave out a part
   that is zero). When some failed: "For **<firm>**, I created <these>; <that one> failed because
   <reason>." Always name the firm: this line confirms what was created and where.
5. In this same turn, build the close dashboard as in [Finish](#finish): load
   `books-close-dashboard` with its defaults. Do not wait for the user or ask first. Its own
   closing message follows your line.

- **No scheduled-task tool here** (none in your tools, or it fails for all): say so plainly, for
  example "I can't create scheduled tasks here, so here they are to add yourself, for example in
  Cowork's scheduled tasks." For each task show its name, schedule and time zone, then its prompt
  in a code block (the only place a prompt or a realm id appears in chat). Then open the summary
  as in step 3 with `scheduled: []`.
- **Claude Code `/schedule`** creates cloud routines. They need the Intuit Accountant Suite connector
  reachable from the cloud; say that once, and that the first run will show whether it is.
- **Not now** on the card goes straight to Review your setup with no tasks, and sends nothing. When the
  card's context says "skipped scheduling", do not ask about scheduling again.

## If setup fails

When `close_preferences_setup` with `view: "wrap_up"` or `"finish"` returns an error
(`not_found`: the saved close policy is gone), setup did not finish. Then:

- Never retry it without `policy_id`, open no other close policy card, and do not build the close
  dashboard.
- Write at most two lines, for example: "Setup didn't finish: your close policy isn't saved
  anymore. The scheduled tasks I created stay in place. Run /onboard-accountant to set it up
  again." Leave out the tasks sentence when you created none.
- Then stop: no next-step line about onboarding a client.

## In the chat

The host shows no cards, or the card did not appear: call `close_preferences_setup` with
`view: "schedule"` and read the tasks in its result. List them in chat, one line each (name and
schedule), say they run for all clients (or the policy's clients) and only prepare work, and ask
"Create these <N> tasks?" Never show the prompts here. A change: "skip reports" leaves that task
out; "run it on Tuesdays" or another day or time keeps the task's name, time zone and prompt
exactly as that result gives them, and gives your host's scheduled-task tool the schedule the
accountant asked for in place of the result's. Show the changed list and ask again. On yes, create
them as above, then call `close_preferences_setup` with `view: "finish"`, `policy_id` (the
schedule result's `schedule.policy_id`), `scheduled` (only the
tasks your tool confirmed, with the schedules they were created with; [] for none) and
`scheduled_for`. Then build the close dashboard as in Finish below, which ends with "**<firm>** is
set up."

"schedule my close" later in a conversation: call `close_preferences_setup` with `view:
"schedule"` and write one line pointing to the card.

## Finish

Onboarding finishes in one of three ways: you create the tasks and open Review your setup (step 5
of [Create the tasks](#create-the-tasks)); the card sends "Onboarding finished. Open my close
dashboard." after Finish setup (after Not now); or, with no card, you write "**<firm>** is set up." in the
chat path above. Without the close-policy tools, Step 2 comes straight to the chat finish below. Only
these are the finish.

- **Right after opening Review your setup**, and on **"Onboarding finished. Open my close
  dashboard."**: load the `books-close-dashboard` skill and follow it
  with its defaults (last finished month, default steps and title): do not ask what to change.
  Build it once per conversation: when it is already built, write one line pointing to it. Then the
  [portfolio overview](#portfolio-overview) and the next-step line below.
- **The chat finish** ("**<firm>** is set up." in the chat path): build the close dashboard the same way,
  then the portfolio overview and the next-step line below.
- When `books-close-dashboard` is missing at the finish, write: "**<firm>** is set up. Ask me any time to
  change your close policy or schedule." (without the close-policy tools: "**<firm>** is set up.") Then the next-step line below, with no portfolio overview.
- **"show my dashboard"** or "open my close dashboard" at any other time, before or after the
  finish: load `books-close-dashboard` and only open the dashboard. That is not the finish: no
  next-step line, and the dashboard skill's own ending applies.

## Portfolio overview

Right after the close dashboard is published at the finish, in the same turn, fill its Advisory
tab: load the `advisory` skill and follow its portfolio overview (its `references/portfolio.md`)
"At the onboarding finish", with the dashboard page file you just built and the Artifact you just
published. Do not ask first: it only reads, and the Advisory tab is part of the dashboard. It
writes one line about the overview, or one line on why it could not be added; never a client's
name in the chat.

- Once per conversation. Skip it only when a portfolio overview was already added in this
  conversation. When the dashboard was built earlier (a "show my dashboard" before the finish)
  without one, add it to that same dashboard Artifact now.
- When the dashboard was not published (it stopped, or the Artifact tool refused it), or the
  `advisory` skill is missing, skip it and say nothing about it; the next-step line below still
  ends the turn.

## Next: onboard a client

The firm is set up; onboarding a client is the next job. Only at the finish above, end the turn
with this line, as the turn's only question (the dashboard skill makes no pin offer at the
finish). It comes after the portfolio overview line when the overview ran, and otherwise right
after the dashboard's own lines or the missing-dashboard line:

"Next, you can onboard a client: I'll set up a shared folder for their documents, draft the
request email and create their QuickBooks company. Want to start now? You can also run
/onboard-accountant-client any time."

- **Yes** (or "onboard a client", "add a client"): load `onboard-accountant-client` and follow it
  from its first step. This conversation stays in the firm; that skill creates and opens the
  client's company itself.
- **Not now**, or anything else: say nothing more about it, and do not offer it again in this
  conversation.
- When `onboard-accountant-client` is missing, leave the line out.
