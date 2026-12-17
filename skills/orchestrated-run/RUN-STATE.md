# Run-state contracts

This file is part of the `orchestrated-run` contract. Read it before creating or
updating run files and after compaction. It is not a skill and must not be
invoked.

Conversation context is temporary. Run files, tickets, ticket inboxes, change
plans, and project files are persistent memory. The orchestrator owns every run
file and inbox.
Subagents may identify changes on their tickets but must not write run files. A
change plan is written only by its Plan ticket's active worker.

## Unknowns

`UNKNOWNS.md` is the run-level log of unknowns. Tickets keep the discovery
record. Later tickets reference this file when their Objective is to close an
unknown.

Subagents record unknowns on their tickets with a suggested close:

- Research when a subagent can close it from project or existing evidence;
- Discuss/Gather Inputs when the user must provide a fact or decision;
- Human Task when the user must perform an external action;
- Human and Agent Task when closing it needs repeated branching interaction.

The orchestrator decides which gaps become run-level unknowns and which become
tickets. A gap is not an automatic Research ticket.

Use stable IDs:

```md
## U-001 - <name>

### Unknown
<what is not known>

### Suggested close
Research | Discuss/Gather Inputs | Human Task | Human and Agent Task

### Status
open | assigned | resolved | abandoned
Node state: settled | ready | waiting | fog | blocked | parked (when using grill-to-done)

### Related goals
- G-001

### Resolution tickets
- T-002-RES

### Evidence
- <result when resolved, with ticket ID>
```

When a run uses `grill-to-done`, `Node state` tracks where each unknown sits in
the questioning tree, including `fog` for unknown unknowns whose options cannot
be framed until an earlier decision, Research lookup, or Explore Options mock
clears what is possible.

Copy new unknowns during reconciliation without re-investigating them. When
creating a resolution ticket, list its ID under Resolution tickets, name the
unknown in ticket YAML, and put the exact `UNKNOWNS.md` entry on Reads. Closing
the unknown is part of Completion.

Set the unknown `assigned` while a resolution ticket is active, and `resolved`
only from evidence on a returned ticket. An unknown opened and closed in one
reconciliation pass may be written once as `resolved`. `abandoned` applies only
when the orchestrator decides it no longer matters, after Discuss when that is
a product decision.

## Run purpose

Start `GOALS.md` with a `## Run purpose` heading below the file title and
before the numbered goals. Write one plain-text paragraph of one or two
short sentences for the user. Say what the run should achieve and for whom.
Distinguish planning a change from delivering it. For example:

```md
## Run purpose
Plan how applicants can verify their identity and return to an unfinished application. Give the team a set of tickets ready to file.
```

Use the user's request at startup. On resume, fill a missing purpose from
the request and recorded goals. Revise it when the agreed outcome changes,
not as a progress log. Leave out internal IDs, file paths, sensitive details
and the current ask. This paragraph is display metadata, not a goal, approval
or completion criterion.

## Goals

Update `GOALS.md` when reconciled results change the wider run. When Research
returns goals that match the user's prompt, set them `active`. Open Discuss
when a proposed goal is incomplete, conflicts, or does not match that prompt.
Keep other new goals `proposed` until the user confirms them.

```md
## G-001 - <name>

### Outcome
<what must become true>

### Acceptance criteria
- <observable condition>

### Verification
Status: defined | deferred

Required:
- <method and success condition>

Optional:
- <additional verification>

Deferred because:
<reason, when deferred>

Resolution tickets:
- T-003-AGT

### Status
proposed | active | achieved | blocked | abandoned

### Evidence
- <verification result>
```

Outcome is the intended result. Acceptance criteria are what must be true for
the goal to count as complete. Verification is how those criteria are checked.

A ticket may propose a verification method. The orchestrator decides whether
it is enough from evidence already in tickets and run files. Implementation
Completion contains only that ticket's local done-checks. Put required
goal-level, repo-wide, and cross-area methods and success conditions in
Completion of the boundary validation ticket that covers implementation. For a
goal with no implementation ticket, put them on a dedicated verification or
human-acceptance ticket.

Use `deferred` when verification is not defined. Keep the goal unachieved until
verification is defined and completed.

Verification may use automated tests; build, lint, typecheck, or another
script; a defined scenario; artifact inspection; a metric; comparison with a
baseline; an external system; agent review; Adversarial Review; human
acceptance; or `not required`.

Use human acceptance only when the result needs judgement a subagent cannot
make, under the deterministic-check gate in Reconciliation in SKILL.md.
Product-facing does not itself require human acceptance. Fully specified
observables use agent review, validation, or scenario testing.

Use `not required` only when the user or a ticket said completion itself proves
the outcome. Do not waive verification because the work looks done.

## Non-goals

Update `NONGOALS.md` when reconciled results change scope. Non-goals are not
required. Accept simple guards. Keep a non-goal `proposed` and open Discuss only
when implementation is likely to struggle without that steering and the user
needs to decide it.

```md
## NG-001 - <name>

### Boundary
<what is outside this run>

### Scope check
<what would indicate that work is crossing this boundary>
```

## Working hints

`WORKINGHINTS.md` contains project and user guidance that should affect
multiple tickets. It starts empty. Update it from reconciled ticket results and
user answers. New hints that need a product decision stay `proposed` until the
user confirms them.

Model choices the user states for the run go under a `Models` heading, as
described under Model database and choices in `PERSONAS.md`. `ROSTER.md` records what they
produce.

Record confirmed planning depth (`standard`, `smart`, or `reviewed planning`)
as a working hint, with the active ticket source (`filesystem` by default), the
end user, and canonical docs or spec when known. When the user accepts a mock
or concept from `mocks/`, record its confirmed mock contract (`Mock`,
`Fidelity`, `Binding`, `Context only`, and `Overrides`) on the goal in
`GOALS.md` or in `WORKINGHINTS.md`. A proposed or recommended depth is not
confirmed and does not satisfy a Plan or Plan Review gate.

If a working hint conflicts with a goal, the subagent records the conflict on
its ticket. The orchestrator decides whether it needs Discuss or a process
change.

Put `WORKINGHINTS.md` on Reads when it has entries that apply. Do not paste it
as the ticket's main context. Name exact hint, goal, and unknown IDs or headings
when only those entries apply. Do not add growing run files by default.

## Roster

`ROSTER.md` records which model each slot, a work type at a level, uses and
the state of each persona session. `PERSONAS.md` owns how models are chosen, confirmed, and
changed.

```md
# Roster

Status: provisional | confirmed
Source: machine models | <model ask ticket ID> | working hints | no per-subagent model choice
Confirmed: <ISO time>
Model database: <machine model database path and version>
Model choices: <machine model choices path, or none>

| Slot | Personas | Model | Effort | Cost | Basis |
| --- | --- | --- | --- | --- | --- |
| coding/standard | engineer, planner | <model or inherit> | <effort or default> | <cost per task> | pin / model database / near target / below target / over ceiling / working hint / stand-in |

## Sessions

### engineer/standard
Session: <client agent ID, or none>
State: running | parked | idle | closed
Ticket: <active ticket ID, or none>
Model: <model and effort the session started with>
Chosen by: pin | model database | near target | below target | over ceiling | working hint | stand-in
Tickets carried: <count>
```

Keep one Sessions entry per persona and level that has had a session. Update it
on every dispatch, resume, checkpoint return, and ticket return. A session that
starts on a model other than its slot's roster entry, or a user change,
adds a row note with its time and reason, and a `LOG.md` entry.

## Ticket inboxes

`inbox/<full-id>.md` holds what the orchestrator sent an active agent ticket
after assignment. Its format and the worker's responses are in
`TICKET-CONTRACTS.md`. It is persistent memory: units added through it count as
the ticket's units, and recovery reads it with the ticket. Keep it after the
ticket ends.

## Change plans

A change plan is persistent memory at `plans/<plan-ticket-id>.md`, but not a
run file or source of run state. Its sections and prompt live in
`TICKET-CONTRACTS.md`; wider state stays in run files.

The active Plan ticket's worker owns the file. When no Plan ticket is active,
the orchestrator may write only the Status and revisions banner, marking the
plan accepted, superseded, or dropped with its change set. Content changes
require reassigning the Plan ticket.

`SKILL.md` owns planning coverage and completion.

## Mocks

A mock or concept is persistent memory at `mocks/<filename>.html` (or related
assets under `mocks/`) written by an active `Explore Options` worker to give
the user a rough wireframe or production-styled interactive concept to judge
before implementation.

The active `Explore Options` worker owns the mock files named in its Objective.
Every mock carries a mock contract (`Mock`, `Fidelity: wireframe | sign-off`,
`Binding`, `Context only`, `Overrides`). Once the user accepts a mock through
`Discuss/Gather Inputs`, the orchestrator records the accepted mock contract
(including any user `Overrides`) in `GOALS.md` or `WORKINGHINTS.md` and places
it on `Reads` for governed planning, implementation, inspection, product-check,
and review units. Downstream workers and reviewers are bound by `Binding` at
the recorded `Fidelity` and must ignore `Context only` scaffolding.

## Pillars

`PILLARS.md` lists substantial areas of the run. Each pillar has stable ID,
name, purpose, related goals, and status. Put cross-cutting guidance in
`WORKINGHINTS.md`, not a pillar.

## Modules

`MODULES.md` groups related run work. Each module has stable ID, name, purpose,
related goals and pillars, known dependencies, and status:

`proposed | active | complete | blocked | retired`

Modules may be added, split, merged, or retired when reconciliation says the
run needs that. Set a module `complete` only when every covered implementation
unit and fix in it has implementation coverage, planning depth is
recorded, planning coverage is satisfied when that depth is reviewed planning,
and required module review is resolved.

## Log

`LOG.md` records concise run history. For each reconciled ticket, record:

- what was attempted;
- execution result;
- persistent ticket status;
- important decisions;
- evidence pointers;
- unknown IDs opened or closed;
- blockers;
- ticket ID.

For each reconciled checkpoint, record the unit or fix ID, its outcome, the
review or inbox items it led to, and whether the session was resumed or held
and why. Record roster confirmation, substitutions, and changes, and each
inbox item sent with its kind and source.

For planning, also record the depth choice (`standard`, `smart`, or `reviewed
planning`) or no-offer basis; under `smart`, whether each qualifying change set
took a Plan and how many review lenses (`0`, `1`, or `2`) and why; plan
acceptance; choice reclassifications; declined findings and reasons;
revision-round ticket IDs; departures from plan-need classifications and
reasons; and the record cited for Plan cancellation.

Detailed investigation and implementation notes stay on tickets.
