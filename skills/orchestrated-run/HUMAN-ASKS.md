# Human ask pages

This file is part of the `orchestrated-run` contract. Read it before every
human-ticket presentation state change and after compaction when any human
ticket is presented. It is not a skill and must not be invoked.

## Purpose

Chat may bury a complete return-to-user ask when the orchestrator continues the
run. Durable ask pages keep every current ask actionable without requiring the
orchestrator to paste the full procedure into every later progress message.

Ask pages do not replace human tickets, presentation state, or first
presentation in chat. They are derived presentation artifacts. Tickets remain
the source of truth.

## Layout and ownership

Store ask pages under the run. Each run is registered in the device-level
action ledger:

```text
<run>/asks/
  T-005-DIS.html
  T-006-HUM.html
~/.agent-runs/action-ledger/
  index.html          ask index, copied from templates/ask-index.html
  port, pid           the ledger server's last port and process
  runs/<key>.json     one active or archived registration per run
```

`<key>` is `<project folder name>--<run folder name>`.

The orchestrator writes `asks/` as process work, like `LOG.md`. A subagent must
never create, edit, or delete these files or a registration.

Copy `templates/ask-detail.html` to `asks/<ticket-id>.html` for each human
ticket. Ask pages are static, self-contained HTML with an inline renderer. A
page the ledger serves also polls `/runs` for its unsettled checks. Opened as a
file or a copy, it is not live and shows only the unsettled snapshot written
into its data.

The ask index is shared by every run on the device. Use this skill's
`scripts/ledger.py` with Python 3.9 or later:

- `python3 <skill>/scripts/ledger.py code <run-dir>` prints the run code
  without starting or changing the ledger. It derives a short code such as
  `RUN-3F49A6C2DE` from the resolved run directory. The code survives changes
  to the display name, resuming, and archiving; moving the directory changes it.
- `python3 <skill>/scripts/ledger.py name <run-dir>` prints the registered
  display name, or a blank line if absent or still the directory ID. It
  does not start the ledger or change the registration.
- `python3 <skill>/scripts/ledger.py register <run-dir> "<title>"` registers
  the run and starts the ledger, printing the index URL. Omit the title on
  later registrations to keep the saved name.
- `python3 <skill>/scripts/ledger.py complete <run-dir>` archives the
  registration. The run leaves the active list, but its ticket and ask-page
  links remain available under Archived runs.

Starting the ledger creates its directory and index when missing, replaces the
index when the template's `ledger-version` is higher than the installed one,
and starts the ledger server in the background unless the same or a newer
server is running. It replaces an older server. The server listens on
`127.0.0.1` only, keeps using the port in `port`, and moves to the next free
port in its range when another program holds it. Never edit the device
`index.html` or a registration by hand. Beyond the bundled ledger script and
templates, do not add any other script, network request, build step, server,
dependency, or install.

Ask pages and the ledger are not a prepared human environment. A preview,
service, artifact, or other resource the ask refers to still follows
prepared-human-environment rules.

## Run name and Cursor chat

On start, choose a short title for the work, ideally 30 characters or fewer
including spaces. Use the user's wording, e.g. `ROLE email sign-in`. Include
a project or issue key if it distinguishes similar runs. Leave timestamps,
run codes, paths and status out of the title. Keep the directory ID and code
unchanged. On explicit resume, use `ledger.py name <run-dir>` first. Reuse
that name unless the user requests another or it is blank.

1. Register with the title as one argument. Use the identical text for
   `run.name` in ask page data. Keep using it on later presentations, including
   if registration failed and needs to be retried.
2. In Cursor, when the user has requested matching chat titles for their
   orchestrated runs, use `cursor-app-control`'s `rename_chat` with that exact
   title for the current orchestrator chat. Respect the tool's requirement for
   an explicit user request. Never rename another conversation, a worker chat
   or a separate CLI question. If unavailable or declined, keep the ledger
   name and carry on. Do not retry on each ask or after compaction.

## Template data

`ask-detail.html` starts with one `ORCHESTRATOR DATA` object. Copy the
template, then edit only that object. Do not regenerate the styles, markup, or
renderer for routine ask changes.

The ledger server derives every registered run's asks from its files; the
orchestrator writes no ask records for it. It reads ticket YAML `presentation`,
`status`, `type`, and `title` from `tickets/`, plus `may_withdraw_on` and the
`status` and `title` of the tickets it names, and `ask.summary`, `ask.why`, and
`presentation.presentedAt` from the ticket's ask page. For a matching presented
page, `/runs` also supplies its plain ask data, covered tickets and metadata for
the reading pane. A missing or unreadable detail leaves the ticket and any
original page available. The index polls every 5 seconds and on Refresh. It:

- makes a live row of each ticket with `presentation: presented` that is not
  `resolved` or `cancelled`;
- lists `upcoming` tickets separately by summary, or title before a page
  exists, without presenting their full ask;
- lists answered and withdrawn asks under a collapsed Previous asks section,
  and all recorded asks under Archived runs after completion;
- derives counts, the oldest-ask age, and links to `asks/<id>.html` and
  `tickets/<id>.md`;
- keeps a registered run whose directory no longer exists and marks its files
  unavailable, so the archive record does not silently disappear;
- marks a run as looking complete when every `GOALS.md` status is `achieved` or
  `abandoned` and no ask is open, and offers the user a button that archives its
  registration, as `complete` does. That is the user's choice, not run
  completion; a run still in progress registers again at its next ask;
- shows "May change" with a count on a live row while any ticket in its
  `may_withdraw_on` is not `resolved` or `cancelled`, or cannot be read;
- when the user opts in, raises one browser notification for each newly
  presented ask found while the page is in the background, labelled "May
  change" when the ask is unsettled, and one more when that ask stops being
  unsettled while still presented.

Notifications are a convenience for the user. They never replace the complete
first presentation in chat or count as a successful open in the current client.

`ask-detail.html` has one `askPageData` object. The one-sentence summary,
resources, ordered sections, steps, commands, expected reply, ticket metadata,
and presentation lifecycle all live in that object. Set `run.code` to the
output of `ledger.py code <run-dir>` on every page-data write, even if ledger
registration failed. `ask.summary` carries that sentence and `ask.why` why the
ask matters to the user. `expectedReply.body` states what the returned result
must contain. Its examples omit the run code and ask ticket ID because the
renderer displays and copies each as `<run-code> <ask-ticket-id>: <reply>`.

Give each decision its own `ask.sections` entry. Put the question in
`heading`, context in `body` and **one object per option** in `items`.

Show what the user is deciding **before the choices**, in both the ledger
and the complete chat ask. If an option adopts a proposal, model, rule or
set of changes, show the actual changes, not just their benefits or a
pointer such as "Use the model below".

- For short proposals, put the substance in that question's `body`.
- For a list, put a non-choice section immediately before the question.
  Name the question in its heading, e.g. `Proposed record changes for
  question 5`. Give each change its own `items` entry without `questionId`,
  `answer` or `reply`. State the scope of approval and any conditions
  before the choices. Name the proposal in the choice itself.

Do not leave required context after the answer controls, only in chat, in
the ticket, behind `detail`, or in the reply instructions. `note` after
the choices is for shared effects, not the proposal being decided.

For a numbered Discuss question with mutually exclusive answers, encode it
even when no example reply uses that combination:

- `questionId` is the question number as a string, unique within the ask.
- `answer` is the exact reply code for this option, the same number plus one
  lowercase letter. Use the same codes in the ticket and chat. Do not reuse
  `code` (a command) or `reply` (a whole reply) for an answer.
- `recommended: true` marks at most one option per question. Omit it when no
  recommendation was made. Never preselect or infer consent.
- Use `text` for the choice, `detail` for its consequences and `note` for
  shared effects after the list. Never pack options into `body`, a single
  item, or a string with line breaks. For example:

```json
{
  "questionId": "5",
  "heading": "5. What happens when the price changes?",
  "items": [
    {"answer": "5a", "recommended": true, "text": "Keep the draft.", "detail": "The old price is not guaranteed."},
    {"answer": "5b", "text": "Let the applicant update an unpaid draft.", "detail": "Recheck the charges."}
  ],
  "note": "Neither option creates another application."
}
```

The inbox and ask page automatically add a **Custom answer** text field to
every numbered choice. Do not add a fake option or reserve a letter for it.
The reply lists selected codes first, then each custom answer on its own
numbered line, e.g. `5b 7a` followed by `6: Keep the draft until Friday.`
Indented lines continue that answer. Treat the text as the user's answer
to that question, not as a preset or a general note. Ask for clarification
if it conflicts with another answer or cannot be applied.

Only selected answers go into the draft. Users can fill the remaining
recommendations explicitly without replacing custom answers, edit the draft
and add notes. A missing answer stays open. Do not enumerate combinations
in `expectedReply.examples`.
Keep useful commands such as `detail 5` and explain any shortcuts in
`expectedReply.body`. For an unnumbered choice, use `label` for display and
`reply` only for an exact example that answers the whole ask. Never encode
acceptance, evidence, inspection steps or free text as preset options.

On resources, use `kind` when known (`mock`,
`prototype`, `plan`, `spec`, `ticket` or `link`), with the label, URL, detail
and availability state. Prefer ledger URLs for run-local resources. Pages from
before run codes show the code next to the name when served by the ledger;
their saved files gain it on their next template update.
For Human and Agent Task, replace the current ask data rather than appending
earlier turns. `ticket.mayWithdrawOn` mirrors the ticket YAML IDs as history.
`presentation.unsettled` is a snapshot, `{ at, checks }`, recomputed from
current ticket statuses on every page-data write with the ledger's rules: `at`
is the ISO write time and `checks` holds each listed ticket not `resolved` or
`cancelled` as `{ id, title, status }`, with `status: null` when it cannot be
read. It is what a file or copy shows.

For a grouped inspection, put every covered implementation ticket or unit in
`ticket.covered`, group each result with its recorded outcomes into ordered
sections, and put useful complete replies in `expectedReply.examples`. The
template makes the ask ID, covered IDs, and each example response individually
copyable.

Use JSON for the value assigned to `askPageData` (double-quoted keys and
strings, no comments inside the object). The inbox also reads older pages
with bare keys and trailing commas. Keep data as plain text. Do not add HTML, executable values, secret values, or
unsupported information to the detail object. Keep its `ask.summary`, `ask.why`,
and `presentation.presentedAt` values double-quoted strings on one line so the
index can read them. If a template
or renderer itself needs changing, fix the bundled template first, then replace
affected run pages from ticket state. Raise `templateVersion` with every change
to `ask-detail.html`. A change to `ask-index.html` also raises its
`ledger-version` so the next `scripts/ledger.py` run replaces the device
index.

## Source of truth

Build the page mechanically from:

- Objective for Discuss/Gather Inputs and Human Task;
- the latest Interaction log entry for Human and Agent Task;
- Presentation for prepared-environment evidence, liveness, and ask-page path;
- ticket YAML for ID, type, presentation state, and related goal or module IDs.

Do not add findings, evidence, options, procedures, or conclusions that are not
already on tickets or run files. If an ask page and its ticket disagree, the
ticket is correct. Update its template data before the next user-visible
message.

The secret-values ban applies to every ask page and ticket title.

## Writing the ask

Write every ask for a reader who has only that ask. Name the thing, describe in
observable terms what it now does for the user, and state what is being decided
or done, without needing the ticket, the module, chat history, or the run.
Restating a name or label as its own purpose describes nothing.

Word every ask, wherever it appears, under the `user-response` skill. Worker
results reach the orchestrator as engine text; rewrite them in the user's
words, keeping every recorded fact, option, and recommendation. Leave persona
names, levels, ticket types, snapshot hashes, run-file names, and contract
terms such as checkpoint or boundary inspection out of the prose, except in
the models question and model ask. IDs the user replies with, such as covered
IDs in a grouped acceptance or defect IDs, stay as labels beside a plain
description.

In the ticket and chat, put each alternative in its own list item or form
choice, even for a short decision in a grouped round. Before presenting,
check that every option has its own item on the page, each numbered choice
has the same answer code as in chat, and shared effects sit outside the last
option. A combined reply such as `5a 6b 7a` is one example, not an option.

When the ask needs judgement, state exactly what to inspect or compare and
which observable results distinguish the possible replies. Explain every
proposal, option, and consequence in as few plain words as possible while
keeping the picture complete; let the user reply `detail <item>` when they want
deeper evidence or knock-on traces on a specific item before deciding. For a
decision, describe what the user would observe under each option, its known
knock-on effects for other product areas, later development, compatibility, or
scope, and whether it can be deferred to a named later goal, module, or
project-plan step. Say why it must be decided now when deferral is unsafe or
would block current work. When an ask presents a mock or concept from
`<run-dir>/mocks/`, link its served URL (`<index URL>r/<key>/mocks/<file>`) in
`askPageData.resources` and chat, and state its mock contract (`Fidelity:
wireframe | sign-off`, what is `Binding`, and what is `Context only`
scaffolding that will not be built or tested against). Use only recorded
evidence; if these consequences or mocks are not known, prepare them before
making the ticket `ready`.

Lead with one sentence stating the ask in the words the user uses for their own
product, then give the detail under it. Technical terms belong in an ask whose
product or judgement is technical; say what one means for the product when that
is not already plain.

From the recorded evidence, say why the ask comes now, what is already settled
or checked, the recommendation and its reason when one exists, and what each
reply leads to. A simple yes-or-no or short pick stays short: the question, a
sentence of context, the recommendation, and the reply. Every ask offers
`detail`, or `detail <item>` for one part, before answering; list them in the
ask page's `expectedReply` examples, and add a `Tell me more first` option when
using a structured question tool. For a direct question with no ticket, such
as the models question, answer the request and ask the same question again;
nothing is recorded until the user picks one of its options.

Do not ask the user to judge an aggregate from its name. `Accept module 04 is
complete` fails because it says nothing about what that module was meant to
deliver. Name the aggregate when it helps, then state each result being judged.

Never ask the user to accept an artifact that exists only for agents, such as an
evidence file or a change plan. When a document, report, design, or prepared environment is
itself the deliverable, ask about what it gives the user: say what it holds, why
it exists, and when it will matter.

Put a result to the user only when the deterministic-check gate in
Reconciliation in SKILL.md says it needs their judgement; being visible is not
enough. Do not present code, tests, configuration, or docs outside the product
as items to review or judge, and do not offer a diff as an inspection method.
When a batch has no result needing user judgement, it has no human ask.
`The text is visible, so please confirm it` and `Nothing visible changes, so
the judgement is on the code and docs` both fail.

A Human and Agent Task turn after the first is the current observation or step,
what to look at, and the expected reply. It does not restate the task.

## Per-ticket page

One page represents one human ticket. It contains:

- the run code and run name;
- full ticket ID, type, and ticket path;
- every covered implementation ticket ID for a grouped inspection;
- the one-sentence summary of the ask;
- the complete current return-to-user ask for that type;
- why the ask matters to the user, from the ticket's Objective, never the
  process or Interactive reason, except the model ask, whose subject is how
  the run works;
- what to inspect or compare and which results distinguish the available
  replies;
- any prepared resource path or URL and its current state;
- the expected reply, result, or evidence;
- the presentation state and time recorded in Presentation.

For acceptance, include the exact result or path, inspection method, what
successful and change-needed results look like, acceptance basis, and request
to accept or describe changes.

For Human and Agent Task, the page contains only the current ask from the latest
Interaction log entry, not previous turns.

## Index

The ask index opens on All runs. Active run folders show the chat title,
project, run ID, copyable run code and last update. Only runs with presented
asks show a count badge. Runs sort by latest ticket
update and asks by presentation time, newest first by default. The lists sort
independently. Selecting a folder filters the inbox, upcoming work and history.
Above that run's ask list, the ledger shows `run.purpose` from the
`## Run purpose` paragraph in `GOALS.md`, even when there are no asks.
Older runs fall back to the first numbered goal's title. All runs does
not display a single run's purpose.
Selecting a row opens its reading pane with ticket and ask-page links. Archived
runs and notifications include the same run code. The row and pane show:

- the ask page's summary sentence;
- why the ask matters to the user;
- ticket ID, linked to the ticket, and type;
- a "May change" tag and check count while the ask is unsettled;
- presentation time;
- a link to the ask page.

More than six days after the last ticket update, the ledger groups an
unarchived run under Active runs > Stale. Before the first ticket it uses
the update time of `GOALS.md` if available. An unknown age stays visible.
All runs excludes stale asks, including upcoming and previous asks. Stale
asks do not contribute to the Dock badge or trigger notifications. Each
stale run shows its own pending count when nonzero. Selecting it immediately
shows its asks, upcoming work and history just like any other run.
A ticket update brings it back automatically. This is a view filter, not
withdrawal, completion or permission to archive. Never touch a ticket to
change its age.

The inbox keeps drafts in memory for the run key, ticket ID and presentation
time. A draft or clipboard copy is not a reply. Copy to chat includes the run
code and ticket ID. The user pastes it into the original conversation. Drop
the draft when the presentation changes or leaves the live list. Questions
in a separate CLI session never count as answers.

Do not describe `upcoming` tickets as waiting. The index may list upcoming
human involvement in a separate section, but it must not present the ask or
imply that the user can complete it yet.

## Lifecycle

Immediately before first presentation:

1. perform the allowed liveness check;
2. record the page path, source, liveness result, and presentation time in
   Presentation;
3. copy the bundled template when the page file is missing or its
   `templateVersion` is lower than the bundled template's, then populate or
   replace its `ORCHESTRATOR DATA` object. Apply the same rule wherever page
   data is updated;
4. **Check the ask in reading order.** Compare the saved `ask.sections`
   with the ticket's current ask and the full first chat message you plan
   to send. For each question, stop at its first option. Can a reader
   already identify every proposed change, condition and limit on what
   they would approve? Check lists item by item, including text that
   follows the options in the ticket. If anything is missing or comes too
   late, fix the page data and chat before presenting. This is a content
   check, not a browser or server check;
5. set `may_withdraw_on` under Unsettled asks, mirror it into
   `ticket.mayWithdrawOn`, and write `presentation.unsettled`;
6. set `presentation: presented`, which makes it a live row;
7. run `scripts/ledger.py register <run-dir> "<title>"` with the same run
   name as the page; the ledger's notifications tell
   the user the ask is waiting. Do not open the ask page or index in a browser,
   wait, verify, retry, or treat a script failure as a blocker;
8. send the complete first ask in chat with links to the page and the ledger
   index, using the served URLs when the script succeeded and the absolute page
   path otherwise.

Every later user-visible message that mentions an open ask, including each
condensed line and every model text output that reports run progress while an
ask is open, repeats a clickable link to the ledger index so the user can open
it when it is not already open.

When a Human and Agent Task produces a new current ask, update its page before
presenting that ask.

Whenever presentation leaves `presented`, the index drops the live row on its
own; the ask page still needs updating. When a Human and Agent Task
changes to `upcoming` while the orchestrator works, update the detail data so
the page says it is not awaiting a reply. When presentation becomes `answered`,
mark the detail data answered and record the answer time in Presentation. When
it becomes `withdrawn`, mark the detail data withdrawn with its time and reason
and record both in Presentation. Keep those pages as presentation history; a
late response to a withdrawn page cannot complete the ticket.
Re-presentation replaces the detail data with the new current ask.

Every withdrawal of a presented ask sets ticket YAML presentation to
`withdrawn`, marks the page withdrawn, records the reason
and time in Presentation and `LOG.md`, and tells the user that the previous ask
is no longer actionable. The cause-specific process also sets ticket status,
owner, and dependencies before new work starts.

Keep the run registered while it is open, even when it has no live rows. Run
`scripts/ledger.py complete <run-dir>` when the run completes. Completion
archives the registration; it never deletes tickets, inboxes, ask pages, or
other run files. Registering the same run again restores it to the active list.

## Unsettled asks

A presented ask is unsettled while any ticket in its `may_withdraw_on` is not
`resolved` or `cancelled`, or cannot be read. The ledger derives this. It is not
a presentation state, and settling does not withdraw, re-present, or rewrite
anything.

Set the field immediately before first presentation. List only unresolved agent
tickets whose result could withdraw that exact ask, never unrelated running
work, and write full ticket IDs such as `T-011-REV`; the shorthand `T-011` reads
as status unavailable. Write it as a one-line inline list. A block list or a
trailing comment reads as unavailable, never as safe. You may append an ID while
the ask is presented, and must then update the page data, snapshot included,
before the next user-visible message. Remove an ID only to correct a mistaken
entry, and log that in `LOG.md`. A settled link stays listed as presentation
history. On an `upcoming` ticket the field may be prepared but is not shown.

What the user sees: on a ledger-served page, a notice naming each open check
with its ID, name, and status, and a warning above the reply; on the index, the
"May change" tag and two notifications. Only the served page is live. A file or
copy shows the snapshot from when its data was written. An open page whose ask
has left `presented`, or been presented again, hides the notice, the warning,
and the reply, and asks the user to reload. Clearing needs no page or ticket
write.

Reply intake for a presented Discuss or Human Task ask with a non-empty
`may_withdraw_on`, in order:

1. record the raw reply in Evidence;
2. reconcile every return already received for a listed ticket;
3. re-read the ask's presentation and every listed status;
4. if the ask is `withdrawn`, the reply is steering or new evidence and does not
   complete the ticket;
5. if every listed ticket is `resolved` or `cancelled`, handle the reply
   normally;
6. otherwise accept it as a provisional answer: record "provisional pending
   <IDs>" in Evidence, mark the presentation answered, and reconcile.

A return that arrives after this check is late invalidation. It cannot erase
the recorded reply.

Provisional answers:

- They never count as human acceptance, implementation coverage, or goal
  verification until every listed ticket is `resolved` or `cancelled` without
  invalidating the ask.
- Whenever a listed ticket's status changes to `resolved` or `cancelled`, for
  any reason (a reconciled return, or a cancellation without a return), check
  the human ticket. If every listed ticket is now `resolved` or `cancelled` and
  no invalidation is recorded, record `provisional cleared <time>` in the human
  ticket's Evidence and in `LOG.md`.
- Before coverage, goal verification, or run completion uses a provisional
  answer that has no `provisional cleared` record, check the same condition and
  write the record first when it holds.
- Supersession follows the late-invalidation rule in SKILL.md for a provisional
  answer. A superseded provisional decision is steering that invalidates work in progress: send
  `hold` or `stop` to the active dependents built on it, apply accepted-plan
  supersession where a change plan used it, and re-ask in a new Discuss.

Withdrawal precedence: a listed result that invalidates a presented ask uses the
existing withdrawal flow and the cause-specific process. `withdrawn` hides the
notice, the reply, and the row.

Inspection freeze: listing a ticket does not exempt it from a presented
inspection's freeze. Findings follow the existing withdraw-then-fix order.

Specializations: listing a ticket never permits presenting earlier than a
governing skill's stricter gate.

Human and Agent Task: the field drives the display and the withdrawn re-check
only. A turn is an interaction, not a return, so it is never marked provisional
and needs no `provisional pending` or `provisional cleared` record.

## Chat contract

First presentation of an ask remains complete in chat. A link alone is not a
presentation. The complete ask is the turn's last visible text, or a
structured question form whose prompt holds all of it. Text before a tool
call in the same turn does not count, because the client may fold it into
the agent's working steps; an ask too long for a form's prompt goes in chat
text with no form, under Answer before asking in `user-response`.

Show the run code in the first presentation, including inside the prompt of
a structured question form. Keep it as a label outside the ask sentence.
Use the same code in later mentions and progress updates, once per run in
each message. If the user includes a run code with a reply, check it against
the current run before treating the reply as an answer. A reply without the
code is still valid when its run is clear.

Build it from the ticket, not earlier chat. Writing the ask governs every type
below; each list is the extra payload that type carries, not a substitute:

- Human Task: what to do, applicable steps, commands, URLs and paths, expected
  result, evidence to return, ticket path, and evidence-backed hints or
  recovery steps when they apply.
- Discuss/Gather Inputs: the question or decision (and any wholesale product
  proposal), essential context, options and recommendation when present, each
  option's observable behavior, known knock-on effects and deferral point or
  reason it must be decided now, any linked mock URL with its `Fidelity` and
  `Binding` versus `Context only` boundary, expected reply (including `accept`
  / `recs` where applicable, and `detail` and `detail <item>`), and ticket
  path.
- Model ask: the payload under The model ask in `PERSONAS.md`, with the
  slots as one ordered section, one complete reply example each for `lean`,
  `quality`, naming a model and effort for a slot, and excluding a model,
  and the ticket path.
- Acceptance: exact result or path, inspection method, successful and
  change-needed observations, acceptance basis, request to accept or describe
  changes, and ticket path.
- Grouped acceptance: group each result that needs user judgement with its
  recorded evidence under its covered ticket or unit IDs, then request one reply
  accepting all or naming IDs needing changes.
- Grouped decisions: number each decision, give each its own options,
  observable behaviour, knock-on effects, and recommendation, then request one
  reply answering each by number. Encode each single-choice question with
  `questionId` and `items[].answer` on the ask page. Do not list checks a subagent can run for the
  user to perform; a product workflow the user runs to judge behaviour is the
  inspection method only when the deterministic-check gate requires human
  judgement, not a substitute for a scenario-tester check.
- Human and Agent Task: only the current ask from its latest Interaction log
  entry under that type's contract.

For an unsettled ask:

- First presentation adds one sentence: the ask can be answered now and may be
  withdrawn if a named check (ID and title) finds a problem. For a Discuss or
  Human Task it also says a reply given now is provisional. A Human and Agent
  Task turn does not.
- The condensed line adds that it may change and names the open IDs.
- Each message re-derives this from current ticket statuses, because chat cannot
  clear itself.
- Acknowledging a provisional reply to a Discuss or Human Task says it is
  provisional until the named checks finish.
- Send no all-clear message.

Do not add unsupported hints. Do not paste ticket metadata, Reads, internal
run IDs, or the process reason. The model ask is the only exception.
Acceptance is not an options question; present it directly and wait for the
user's reply.

After that same ask has been presented once, later user-visible messages may
replace the full repeat. The condensed line for each presented ticket
contains:

- the action and its object;
- the ticket path;
- a working link to the per-ticket page, and the ledger index link.

A reader who does not open the link must still know what action is requested
and what it applies to. These are invalid even with an index link:

- `still waiting`;
- `as above`;
- `previously requested`;
- `T-012 is still open for user review`;
- `waiting for user review(s)`.

Present several human tickets together only when their complete first
presentations remain usable. Otherwise present one and leave the others
`upcoming`. For several presented tickets, use one condensed line per ticket
and one index link.

Each Human and Agent Task turn has a new ask. Present that current ask under its
type contract and refresh the page. A later unrelated progress message may use
the condensed line only when that exact ask has already been presented.

## Recovery

After compaction, reload every presented human ticket first. Rebuild or repair
its pages from the bundled template using Objective, the latest Interaction log
entry, Presentation, and `may_withdraw_on` before another user-visible message.
A page whose `templateVersion` is lower than the bundled one counts as stale. Never infer
presentation state or the current ask from HTML or the index alone.
