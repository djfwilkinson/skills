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
from `minions-context.md` in the Objective as a command to run.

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
  and Plan Reviewer reject criteria that apply, and the rules and skills
  they bind, with path:line, or "no MINIONS.md".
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
  feature), any checkpoint waves with why, and the contracts linked-set
  members share.
- Dials: one size for the work (large for a feature or linked set) and the
  risk of each ticket, under minions-plan's dial rules, each with the signal
  and the path where you saw it.
```

## Draft (plan-author, Agent Task)

Include the sections `Where it lives`, `Minions context`,
`Draft IDs and spec files`, `Revisions`, `Banner`, `Part one: for you`,
`Part two: filing` and `Consistency rules` of `PLAN-FILE.md`. Reads: the
`user-response` and `public-docs` skill files, `minions-context.md`,
`minions-plan`, the spec template, the explore and ask rules, the paths the
discovery and survey tickets recorded, each `MINIONS.md` and the rules and
skills it binds, the discovery and survey tickets, every settled Discuss
ticket, `GOALS.md`, `NONGOALS.md`, `UNKNOWNS.md`, the accepted mocks and
their contracts, and the working hints. Completion: every spec lints with no
error or over-limit warning, the checks below are recorded, and the
consistency rules hold.

```text
This unit writes plan.md and one spec file per task or feature wave in the
plan workspace. The direction accepted on Reads fixes the approach, the
contract, the Minions tickets, their order and the checkpoint waves. If
evidence requires changing any of them, block and name it.

Open each path on Reads that a spec cites, and every caller a high-risk spec
must keep working, and cite only paths you opened, or mark a path (new).
When a spec needs code no path on Reads covers, block and name it for
Research.

Write each spec from the spec template, following its rules and
minions-plan's drafting rules for the spec's size and risk. Record the dials
in Assumptions; if a signal minions-plan lists calls for a higher dial, block
and name it. Carry every settled decision, accepted assumption and accepted
mock Binding into each spec it affects. Every question category answered by
a default goes into Assumptions with its cost. Put declined extras a builder
might add under Out of Scope.

Copy each file a spec needs into files/ as a self-contained copy: inline or
bundle any CSS, tokens and assets a mock links through ../project/, and check
the copy still shows its Binding. Follow the attachment rules in
minions-context.md.

Write the user's part following the user-response skill file. Write spec
prose the template leaves open following the public-docs skill file. Fill
the manifest from minions-context.md.

For each spec, before you checkpoint:
1. Lint it with the command in your Objective, passing every flag its --help
   lists that applies: always --repo and --size, --draft when the spec has a
   Cross-repo PENDING line, --depends-on when it names an existing
   same-repo key, and --bug when it applies. Do not read the
   script's source. Fix every error and any warning that the spec is over
   Jira's limit. Record a near-limit size warning; it is cleared after
   review. Resolve each other warning or record why it stands.
2. Run the DoD carve-out check minions-plan describes, against MINIONS.md
   and the rules and skills it binds. Fix a waiver of an item that applies
   unless a settled decision names that waiver; a default or assumption does
   not clear it. Record every other conflict as open.
3. Record the results in plan.md's Checks section.

Record on the ticket, per spec: the paths you read, the lint command and
result, and open DoD conflicts.
```

## Cold read (spec-cold-reader, Research)

One ticket per spec. Objective names only the spec path and the repository
root, and says nothing about intent. Reads hold exactly those two.

```text
This unit is deep. Its Reads are only the spec and the repository it would
change. Read nothing else from the run: no run files, other tickets or plan
files. The spec is all you have.

Work as your brief says, reading the repository as much as you need. Change
no repository or plan file. Write your ticket's worker-maintained sections
as the shared rules say: record FILES, TESTS and QUESTIONS exactly in your
brief's form under Findings, and return the one-line message, not the
blocks. Draft no follow-up tickets.
```

## Cold read follow-up (plan-author, added unit)

Reads: the cold-read ticket, the spec it read, `plan.md`, and the paths its
FILES and TESTS name.

```text
This unit applies one cold read. Compare the reader's FILES and TESTS with
the files and tests the spec intends, and read its QUESTIONS. Wherever the
reader would touch a different file, write a different test or needed to
ask, change the spec so its text alone settles it. Never answer the reader
instead, and never choose a behaviour no settled ticket records: block and
name it. Keep part one and the manifest consistent, then lint and run the
DoD carve-out check again as the Draft unit does. Record in the Checks
section each difference and question with how the spec now settles it, and
on the ticket the paths you read.
```

## Spec critic (spec-critic, Adversarial Review)

One ticket per spec per pass. Reads: the spec, the critic, its repository,
its `MINIONS.md` and the rules and skills it binds, and the paths the
plan-author recorded for that spec. The Objective gives the spec's shape
(task, wave `M<n>.<w>` of a feature, or member of a linked set), the repo,
size and risk, the mode, and the open DoD conflicts. The mode is `full` for
a large spec or high risk, and `narrow` only for a small or medium spec at
normal risk.

```text
This unit reviews one Minions spec as your brief describes, in the mode in
your Objective. Read nothing from the run beyond your Reads. Check every
claim against the repository. Skip what the lint checks. Do not edit the
spec. Record your verdict in your brief's form under Findings, with each
finding given an ID such as <ticket ID>/F-001, its quoted line, and whether
it needs a user decision under the shared test. Mark a finding that would
add behaviour the user did not accept.
```

## Full review (plan-reviewer, Adversarial Review)

One ticket, two units in this order. Include the sections
`Draft IDs and spec files`, `Revisions`, `Banner`, `Part two: filing` and
`Consistency rules` of `PLAN-FILE.md`, and for unit 2 also
`Part one: for you`. Unit 1 Reads: `plan.md`, every spec file, `files/`,
`minions-context.md`, `minions-plan`, the discovery and survey tickets,
every settled Discuss ticket, the accepted mocks, the cold-read tickets,
`GOALS.md`, `NONGOALS.md`, `UNKNOWNS.md` and the working hints. Unit 2 Reads:
`plan.md` and the `user-response` skill file.

```text
This ticket reviews the Minions plan at the revision each unit names. Do not
edit it. Try to show it is wrong. Each unit has one lens.

Unit 1, coverage and shape: check that every settled decision, accepted
assumption and accepted mock Binding is carried into the specs it affects,
that nothing goes past the accepted scope or the non-goals, and that every
dial matches the evidence. Check the Minions tickets against minions-plan's
shape rules, the manifest against minions-context.md and the specs, then the
consistency rules in order. Check that spec text, not an answer, settles
each cold-reader difference in FILES and TESTS and each question.

Unit 2, reader test: read only the user's part, as a developer who has read
nothing else. Find every term, label or ID used before it is explained,
every complex concept without an example where one would help, every
Minions ticket whose reason or behaviour is missing, and every claim the
reader could not check. Check the part against the user-response skill
file, then against the manifest and specs ticket for ticket.

Record each finding with an ID such as <ticket ID>/F-001, its location, the
quoted line, evidence, severity, and whether it needs a user decision under
the shared test. Mark a finding that would add behaviour the user did not
accept. Record per unit the revision covered, the checks that found
nothing, and the remaining uncertainty.
```

## Amend (plan-author, added unit or fix request)

Reads name the review tickets and finding IDs, the user's change request, or
the decision items, and the paths any fix needs.

```text
Apply every finding and change request named in the inbox item. Change only
what they require and what must follow for part one, the manifest and the
specs to stay consistent. For a retired draft ID, delete its spec file and
any attachment no live ticket uses. Raise the revision under the Revisions
rule and add a Revisions line naming what changed and which findings it
answers. Record each fixed finding in the Checks section as fixed, pending
verification. For a decision item that records a verification, a declined
finding or the user's acceptance, record that disposition. If applying a
finding needs a fact or decision you do not have, block and name it. Lint
and run the DoD carve-out check again on every spec you changed. When the
inbox item says it is the last round, also clear every near-limit size
warning.
```

## Re-review (plan-reviewer, added unit)

Sent after an amendment. `Covers` names the amendment units and the finding
IDs they answer. Reads: those units, the review tickets, `plan.md`, the
changed specs, and what that lens's Full review unit reads. Send unit 1's
lens when a shared contract, dependency or acceptance criterion changed or a
spec was added or retired, and unit 2's lens when part one changed. A
changed spec also gets a new Spec critic pass.

```text
This unit checks that each named finding is fixed as its finding asks, and
that the change broke nothing else under your lens, including in every spec
that pins the same contract or dependency. Record each finding as verified
or still open, with evidence, and any new finding as the Full review prompt
says.
```

## Refresh (plan-author, added unit)

Reads: `minions-context.md` and `plan.md`.

```text
This unit updates the Filing part from the live data on Reads: the manifest
values that differ, the Minions source time, and the filing blockers. Raise
the revision under the Revisions rule. If a change would alter spec text or
part one, block and name it.
```
