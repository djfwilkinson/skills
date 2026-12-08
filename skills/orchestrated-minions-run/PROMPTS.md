# Minions run prompts

This file is part of the `orchestrated-minions-run` contract. Read it before
creating or assigning any ticket for this skill. It is not a skill and must
not be invoked. Never put it on a subagent's Reads.

In an assignment, put the persona brief, the shared agent rules and type
prompt from `TICKET-CONTRACTS.md`, and the block below, in that order. Where a
block says to include a section of `PLAN-FILE.md`, copy that section's text
into the prompt. Add both of these to every prompt:

```text
Never start or wait on a login, device code, browser authorization or
credential prompt. If a source or tool needs one, stop that step, record
exactly what needed authorizing on the ticket, checkpoint the unit blocked,
and return.
```

```text
Never call a Minions MCP tool, change anything in Minions or Jira, or invoke
a Minions skill. Minions files on your Reads are there for their rules: do
not follow their steps, ask the user nothing, and file nothing.
```

Name each reference by its absolute path from `WORKINGHINTS.md`. Below,
`minions-plan` is `skills/minions-plan/SKILL.md`, and the spec template, the
explore and ask rules and the critic are the files of those kinds that
`minions-plan` lists; where it lists no separate explore and ask file, use
`minions-plan` for them. The lint script is never put on Reads: name its path
from `minions-context.md` in the Objective as a command to run. "The
direction" means the Direction decisions and acceptance recorded in
`WORKINGHINTS.md` and the Discuss tickets that settled them.

## Discovery (product-partner, Research)

Copy the Problem discovery block from `orchestrated-product-run`'s
`PROMPTS.md` without its Draft implementation slices heading, then this
block. The unit is `deep`, replacing the copied block's depth. Reads add
`minions-context.md`, each target checkout, `minions-plan`, the explore and
ask rules, and the spec template. When `locator` surveys run first, add
`MINIONS.md`, the rules and skills it binds, and the tests of the project
modules to change to their topics.

```text
Minions extension. This run plans work the Minions pipeline will build from
specs filed verbatim. Use the Minions files on Reads to decide what
discovery must find, and explore each target checkout in minions-context.md
as their explore rules require. Record every path you read, grouped by the
Minions ticket it informs, and the branch and commit you read each checkout
at.

Also record on the ticket, with these headings:
- Minions repo rules: for each repo, the MINIONS.md Definition of Done items
  and Plan Reviewer reject criteria that apply, any limit on a spec's size
  or acceptance criteria, and the rules and skills they bind, with
  path:line, or "no MINIONS.md".
- Test conventions: for each project module to change, the framework, the
  suite and file to extend, fixtures and naming, with path:line.
- Question categories: for each category the ask rules list, the evidence
  that settles it or the decision it leaves, with each recommended answer's
  cost and an `Adds:` label where the rules require one.
- Engineering approaches: as many as minions-plan requires for the size,
  each with what it needs and risks, the recommended one, a concrete reason
  for each rejection, and the pitfalls a builder is likely to hit.
- Contract: the schema, signature, payload or output that changes, quoted as
  it will look. At high risk, also each affected caller with the behaviour it
  keeps, and each failure path the code can hit.
- Proposed Minions shape: the tickets under minions-plan's shape rules, the
  repo each changes, their order and dependencies (a same-repo chain or a
  feature), any checkpoint waves with why, the contracts linked-set members
  share, and a count of acceptance criteria per ticket against any limit.
- Dials: one size for the work (large for a feature or linked set) and the
  risk of each ticket, under minions-plan's dial rules, each with the signal
  and the path where you saw it.
```

## Brief (plan-architect, Agent Task)

Include the sections `Where it lives`, `Minions context`,
`Draft IDs and spec files` and `Brief` of `PLAN-FILE.md`. Reads:
`minions-context.md`, `minions-plan`, the spec template, the paths the
discovery and survey tickets recorded, each `MINIONS.md` and the rules and
skills it binds, the discovery and survey tickets, every settled Discuss
ticket, `GOALS.md`, `NONGOALS.md`, `UNKNOWNS.md`, the accepted mocks and
their contracts, and the working hints. Completion: `brief.md` holds every
item under Brief, and every acceptance criterion the direction implies is
owned by exactly one spec.

```text
This unit writes brief.md and the attachments in files/. The direction on
Reads fixes the approach, the contract, the Minions tickets, their order and
the checkpoint waves. If evidence or a limit in the repo rules requires
changing any of them, write the wave map you would propose, then block and
name the change.

List every acceptance criterion the work needs under the spec template's
rules for each ticket's size and risk, one line each, and give each to one
spec. Quote each contract more than one spec uses exactly once, and make each
brief name it rather than restate it. Give each brief only the paths its
drafter needs, from the paths on Reads; open each to confirm it. Carry every
settled decision, accepted assumption and accepted mock Binding into each
brief it affects, and every question category answered by a default into
that brief's assumptions with its cost.

Copy each file a spec needs into files/ as a self-contained copy: inline or
bundle any CSS, tokens and assets a mock links through ../project/, check the
copy still shows its Binding, and follow the attachment rules in
minions-context.md.
```

## Draft spec (spec-drafter, Agent Task)

One ticket per spec. Include the sections `Draft IDs and spec files`,
`Revisions` and `Checks file` of `PLAN-FILE.md`. Reads: `brief.md` (its
brief, the wave map and the shared contracts), `minions-context.md`,
`minions-plan`, the spec template, the `public-docs` skill file, the paths its
brief names, each `MINIONS.md` and the rules and skills it binds, and the
attachments its brief names. Exclusive scope: its spec file and checks file.
Completion: the spec lints with no error or over-limit warning, and its
checks file records the checks below.

```text
This unit writes one spec and its checks file from your brief. Write the
spec from the spec template, following its rules and minions-plan's drafting
rules for the spec's size and risk. Own exactly the acceptance criteria your
brief gives you, and pin each shared contract exactly as brief.md quotes it.
Record the dials in Assumptions; if a signal minions-plan lists calls for a
higher dial, block and name it. Open each path your brief names before you
cite it, and cite only paths you opened, or mark a path (new). When the spec
needs code or a decision your brief does not cover, block and name it. Write
prose the template leaves open following the public-docs skill file.

Before you checkpoint:
1. Lint the spec with the command in your Objective, passing every flag its
   --help lists that applies: always --repo and --size, --draft when the
   spec has a Cross-repo PENDING line, --depends-on when it names an existing
   same-repo key, and --bug when it applies. Do not read the script's
   source. Fix every error and any warning that the spec is over Jira's
   limit. Record a near-limit size warning; it is cleared after pass 2.
   Resolve each other warning or record why it stands.
2. Run the DoD carve-out check minions-plan describes, against MINIONS.md
   and the rules and skills it binds. Fix a waiver of an item that applies
   unless a settled decision names that waiver; a default or assumption does
   not clear it. Record every other conflict as open.
3. Record the revision, the paths you read and both results in the checks
   file.
```

## Cold read (spec-cold-reader, Research)

One ticket per spec. Objective names only the spec path and the repository
root, and says nothing about intent. Reads hold exactly those two, plus the
spec's attachments.

```text
This unit is deep. Its Reads are only the spec, its attachments and the
repository it would change. Read nothing else from the run: no run files,
other tickets or plan files. The spec is all you have.

Work as your brief says, reading the repository as much as you need. Change
no repository or plan file. Write your ticket's worker-maintained sections
as the shared rules say: record FILES, TESTS and QUESTIONS exactly in your
brief's form under Findings, and return the one-line message, not the
blocks. Draft no follow-up tickets.
```

## Cold read follow-up (spec-drafter, added unit)

Reads: the cold-read ticket and the paths its FILES and TESTS name.

```text
This unit applies one cold read. Compare the reader's FILES and TESTS with
the files and tests the spec intends, and read its QUESTIONS. Wherever the
reader would touch a different file, write a different test or needed to
ask, change the spec so its text alone settles it. Never answer the reader
instead. Then lint and run the DoD carve-out check again as the Draft spec
unit does, raise the revision, and record in the checks file each
difference and question with how the spec now settles it.
```

## Spec critic (spec-critic, Adversarial Review)

One ticket per spec, resumed for pass 2. Reads: the spec, its attachments,
the critic, its repository, its `MINIONS.md` and the rules and skills it
binds, and the paths its checks file records. The Objective gives the pass,
the spec's shape (task, wave `M<n>.<w>` of a feature, or member of a linked
set), the repo, size and risk, the mode, and the open DoD conflicts. The mode
is `full` for a large spec or high risk, and `narrow` only for a small or
medium spec at normal risk.

```text
This unit reviews one Minions spec as your brief describes, in the mode in
your Objective. Read nothing from the run beyond your Reads. Check every
claim against the repository. Skip what the lint checks. Do not edit the
spec. On pass 2, first check that each pass-1 finding is fixed, then review
the spec as it now stands. Record your verdict in your brief's form under
Findings, with each finding given an ID such as <ticket ID>/F-001, a
severity of blocker, major, minor or low, its quoted line, and whether it
needs a user decision under the shared test. Mark a finding that would add
behaviour the user did not accept.
```

## Fix (spec-drafter or plan-author, fix request)

Reads: the review tickets and finding IDs, and the paths any fix needs.

```text
Apply the findings named in the inbox item to the file you own. After critic
pass 1, fix every finding. After critic pass 2 or the final review, fix
every blocker and major finding, and record each other finding in the checks
file as fixed, or declined with a one-line reason. Change only what the
findings require and what must follow to keep your file consistent with
brief.md. Do not answer a finding by changing a shared contract or another
owner's file: block and name it. On a spec, raise the revision, lint and run
the DoD carve-out check again, and after pass 2 also clear any near-limit
size warning. Record each finding's disposition in the checks file, or for
plan.md in its Revisions list.
```

## Plan (plan-author, Agent Task)

Include the sections `Draft IDs and spec files`, `Revisions`, `Banner`,
`Part one: for you`, `Part two: filing` and `Consistency rules` of
`PLAN-FILE.md`. Reads: the `user-response` skill file, `brief.md`,
`minions-context.md`, the discovery ticket, every settled Discuss ticket,
`GOALS.md`, `NONGOALS.md` and the working hints. Exclusive scope: `plan.md`.

```text
This unit writes plan.md from the brief, before the specs exist. Write the
user's part following the user-response skill file, and the Filing part from
brief.md and minions-context.md. Mark each manifest entry's spec revision as
pending. Further units arrive through the inbox.
```

The Update unit, sent when every live spec has finished critic pass 2, adds
every spec and checks file to Reads:

```text
Update plan.md from the specs as they now stand: each ticket's part-one
entry, each manifest entry's spec revision and attachments, and the Checks
summary. Check the consistency rules in order and record any you cannot meet
as a blocker.
```

## Final review (plan-reviewer, Adversarial Review)

One ticket, two units. Include the sections `Brief`,
`Draft IDs and spec files`, `Revisions`, `Banner`, `Part two: filing` and
`Consistency rules` of `PLAN-FILE.md`, and for unit 2 also
`Part one: for you`. Unit 1 Reads: `plan.md`, `brief.md`, every spec and
checks file, `files/`, `minions-context.md`, `minions-plan`, the discovery
ticket, every settled Discuss ticket, the accepted mocks, `GOALS.md`,
`NONGOALS.md`, `UNKNOWNS.md` and the working hints. Unit 2 Reads: `plan.md`
and the `user-response` skill file.

```text
This ticket reviews the whole Minions plan. Do not edit it. Try to show it
is wrong. Each unit has one lens.

Unit 1, the whole set: check that the specs together deliver what the
direction accepted and nothing past it or the non-goals; that each shared
contract is pinned identically everywhere it is used; that each wave
leaves the next what its brief says; that every settled decision, accepted
assumption and accepted mock Binding reaches the specs it affects; that
every dial matches the evidence; and the manifest against
minions-context.md and the specs, then the consistency rules in order. Do not
repeat the per-spec critic's review: look for what no single spec shows.

Unit 2, reader test: read only the user's part, as a developer who has read
nothing else. Find every term, label or ID used before it is explained,
every complex concept without an example where one would help, every
Minions ticket whose reason or behaviour is missing, and every claim the
reader could not check. Check the part against the user-response skill
file, then against the manifest and specs ticket for ticket.

Record each finding with an ID such as <ticket ID>/F-001, its owner's file,
the quoted line, evidence, a severity of blocker, major, minor or low, and
whether it needs a user decision under the shared test. Mark a finding that
would add behaviour the user did not accept. Record per unit the checks that
found nothing and the remaining uncertainty.
```

## Check pass (spec-critic, resumed)

Sent once per spec that changed after the final review. Reads add the final
review ticket.

```text
This unit checks the fixes to your spec since your pass 2: that each named
final-review finding is fixed as it asks, and that the change broke nothing.
Raise only blocker or major findings, in the form your pass used.
```

## Plan check (plan-reviewer at senior, Adversarial Review)

Sent once when `plan.md` changed after the final review. Reads: `plan.md`,
the final review ticket, the `user-response` skill file, and the specs the
changes touch.

```text
This unit checks the fixes to plan.md since the final review: that each
named finding is fixed as it asks, and that the change broke nothing. Raise
only blocker or major findings, in the Final review prompt's form.
```

## Refresh (plan-author, added unit)

Reads: `minions-context.md` and `plan.md`.

```text
This unit updates the Filing part from the live data on Reads: the manifest
values that differ, the Minions source time, and the filing blockers. Raise
the revision under the Revisions rule. If a change would alter spec text or
part one, block and name it.
```
