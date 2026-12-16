# Minions run prompts

This file is part of the `orchestrated-minions-run` contract. Read it before
creating or assigning any ticket for this skill. It is not a skill and must
not be invoked. Never put it on a subagent's Reads.

In an assignment, put the persona brief, the shared agent rules and type
prompt from `TICKET-CONTRACTS.md`, and the block below, in that order. Where a
block says to include a section of a plan file, copy that section's text into
the prompt. Add both of these to every prompt:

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
`WORKINGHINTS.md` and the Discuss tickets that settled them. "The outline"
means `outline.md` at its accepted revision, plus any file-list additions
its Revisions line records.

## Discovery (product-partner, Research)

Copy the Problem discovery block from `orchestrated-product-run`'s
`PROMPTS.md` without its Wholesale product proposal, Optional extras and
refactors, and Draft implementation slices headings, and with "choose where
this work stops" for "approve a wholesale product proposal", then this
block. Reads add `minions-context.md` and each target checkout. When
`locator` surveys run first, add `MINIONS.md`, the rules and skills it binds,
and the tests of the project modules to change to their topics.

```text
Planning extension. This run writes an engineering plan that will later be
converted into tickets for an automated build pipeline. Plan the work
normally; meet the planning constraints in minions-context.md, including
the step budget, and do not group the work into pipeline tickets. Record
every path you read, grouped by the step it informs, and the branch and
commit you read each checkout at.

Understand widely and build narrowly. Read enough to settle every choice
the work depends on, such as a provider or a contract, but propose
building only the smallest piece that gives a working, tested, useful
result. Treat examples in the request as intent, not as deliverables.

Under Known unknowns, mark a decision settle now only when its answer
changes what is built at the recommended edge; a decision that matters
only for a later-list item waits on the edge decision.

Also record on the ticket, with these headings:
- Understand now: facts later work will need, recorded so it is not
  blocked, which build nothing now.
- Edge options: two or three nested places to stop, from the smallest
  useful one up, or one edge when the request is already one small,
  bounded change, saying so. For each: what the user can do when it lands, its rough
  number of steps, the open questions it brings, and what stays on the
  later list. Recommend the smallest edge that meets the repo's Definition
  of Done and reject criteria; if those reject code with no caller, the
  edge includes a real caller, and otherwise an entry point a test
  exercises is enough.
- Later list: each part of the request, and each worthwhile extra, outside
  the recommended edge, marked asked for or extra, with what it would
  deliver, the scope and engineering uncertainty it would add now, what
  it depends on, and what would make it worth bringing back. Include a
  design-system suggestion here, as an extra, only when the project lacks
  one and this work would clearly benefit.
- Assumptions: what the recommended edge assumes, with the cost of
  reversing each. A large refactor where a smaller change would be a hack
  goes inside the edge, with evidence of why the smaller change fails.
- Repo rules: for each repo, the Definition of Done items and Plan
  Reviewer reject criteria that apply, from MINIONS.md or an equivalent
  committed repo agent DoD, any hard cap on a spec's size or acceptance
  criteria, and the rules and skills they bind, with path:line, or "no repo
  DoD" and "no repo cap".
- Test conventions: for each project module to change, the framework, the
  suite and file to extend, fixtures and naming, with path:line.
- Engineering approaches: the real ones, each with what it needs and risks,
  the recommended one, a concrete reason for each rejection, and the
  pitfalls a builder is likely to hit.
- Contract: the schema, signature, payload or output that changes, quoted as
  it will look.
- Risk signals: for each draft step, each high-risk signal in the planning
  constraints that applies, with path:line, and what it requires: each
  affected caller with the behaviour it keeps, and each failure path the
  code can hit.
- Draft steps: the steps the recommended edge needs, each sized to the step
  budget, with its repo, what it delivers, its order and dependencies, its
  likely files, and a rough count of its acceptance criteria, including
  those its risk signals require.
```

## Outline (plan-author, Agent Task)

Include the sections `Banner`, `Part one: for you`, `Part two: for agents`
and `Consistency rules` of `orchestrated-plan`'s `PLAN-FILE.md`, then the
section `Outline plan` of this skill's `PLAN-FILE.md`. Reads: the
`user-response` skill file, `minions-context.md`, the discovery ticket, every
settled Discuss ticket, the accepted mocks and their contracts, `GOALS.md`,
`NONGOALS.md`, `UNKNOWNS.md` and the working hints. Add a survey ticket only
when the discovery ticket points to it for evidence. Exclusive scope:
`outline.md` and `files/`.

```text
This unit writes outline.md at the path in its Completion, with the banner,
the user's part and the agents' part. The direction on Reads fixes the
approach, the contract, the steps and their order; the outline fills them
in. If evidence requires changing any of them, block and name the change.

Write the user's part for a reader who has only that part. Follow the
user-response skill file on Reads for it: plain words, nothing named before
it is explained, and each step with the reason it sits where it does. Write
the agents' part so an implementer can follow it without the first part or
any conversation. Cite evidence as path:line.

Make every step meet the planning constraints in minions-context.md and fit
the step budget there. Give each step the criteria its high-risk signals
require, write each acceptance criterion as one short line an automated
test could check, put cases, variants and test data on the step's For the
spec line, and name what each step leaves alone. Write What this adds to
the direction by comparing the outline with the direction on Reads; never
change what the direction accepted without listing it there. Build only what the accepted
edge holds: put nothing from the later list in a step, and add no setting,
seam or option no criterion exercises. Do not group steps into pipeline
tickets or name tasks, features, waves, specs or dials.

Copy no product decision the settled tickets do not record. Where one is
open, list it under Decisions with options, and finish the rest. Put every
file the outline depends on under files/, and list it under Attachments.

Before you checkpoint, check the consistency rules yourself and fix every
break. Record on the ticket: the path, open decisions, any gap you blocked
on, and the classification of each step.
```

## Outline review (plan-reviewer, Adversarial Review)

Copy the Full review block from `orchestrated-plan`'s `PROMPTS.md`, as its
three units, reading `outline.md` for `plan.md` and the direction for the
accepted first pass, then this block. Include the same `PLAN-FILE.md`
sections as the Outline prompt. Reads: `outline.md`, `minions-context.md`, the discovery and
survey tickets, every settled Discuss ticket, the accepted mocks and their
contracts, `GOALS.md`, `NONGOALS.md` and the working hints, and for the third
unit the `user-response` skill file.

```text
In the correctness unit, also check each step against the planning
constraints in minions-context.md: its repo, that it merges on its own, that
each acceptance criterion could be checked by an automated test, that it
has the criteria each high-risk signal that applies requires, and that it
fits the step budget and holds one behaviour. A missing case, variant,
test datum or assertion is fixed by an item on that step's For the spec
line naming its criterion, never by widening a criterion, the test
approach or the user's part, and never by folding a failure path or a
caller into another criterion to stay under a count. Judge goal coverage,
and whether each step's checks could fail, from its criteria, its For the
spec items and the goal's Verification together; check its test approach
only for a fitting suite, file and pattern. Check that What this
adds to the direction lists every change from the direction. Record
any behaviour, setting or generality beyond
the accepted edge as a major finding; its fix removes it, so it needs no
user decision. Do not argue for widening the edge: a finding that would
need work beyond it is raised only when correctness or a Definition of Done
item needs it. In the reader-test unit, also flag text longer than the
reader needs, and wording in the user's part that frames the edge or the
later list negatively, such as calling work scope creep, unnecessary or
bloat. A reader-test fix replaces or cuts text; when a needed explanation
adds words, it cuts as much elsewhere in the part. Record on the ticket the
user part's word count: the words from the `## For you` heading to the
next `## ` heading. Give each finding a severity of
blocker, major, minor or low.
```

## Fix (any file owner, fix request)

Reads: the review tickets and finding IDs, and the paths any fix needs. The
inbox item says whether this is the file's first review or a later one.

```text
Apply the findings named in the inbox item to the file you own. After the
file's first review, fix every blocker, major and minor finding, and record
each low one as dropped. After a later review or check, fix every blocker
and major finding, and record each other one as dropped. Decline a finding
only with a one-line reason. Change only what the findings require and what must follow to keep
your file consistent with the outline and brief.md. Do not answer a finding
by changing a shared contract or another owner's file: block and name it.
On the outline's user part, a fix replaces or cuts text; when a needed
explanation adds words, cut at least as much elsewhere in that part, and
never move For the spec content into it.
On a spec, raise the revision, then lint and run the DoD carve-out check
again as the Draft spec unit does. Record each finding's disposition in the
spec's checks file, or in the Revisions list of outline.md or plan.md.
```

## Check (plan-reviewer at senior, Adversarial Review)

Sent once after each review's fixes, and after stage 5's decision round
changes the outline. Include the section `Spec budget` of `PLAN-FILE.md`
when a spec or `plan.md` changed. Reads: the review ticket, the files that
changed since it, `minions-context.md`, the `user-response` skill file when
the outline's `For you` part changed, and, whenever `outline.md` changed,
the direction, the decision tickets since it and the accepted mock
contracts.

```text
This unit checks the fixes since the review on Reads: that each finding
the owner had to fix is fixed as it asks, that every other finding has a
disposition the review rules allow (dropped, declined with a reason, or
pending the user), and that the change broke nothing. When the outline's
user part changed, count its words as the review ticket records and check
the count is no higher than the review's, apart from text the user asked
for. When outline.md changed, confirm that What this adds to the
direction lists every change from the direction and decision tickets on
Reads, and record the outline revision you checked. Do not review the rest again. Raise only blocker or major findings, in the review's form.
```

## Brief (plan-architect, Agent Task)

Include the sections `Where it lives`, `Minions context`,
`Draft IDs and spec files`, `Spec budget` and `Brief` of this skill's
`PLAN-FILE.md`. Reads:
the outline, `minions-context.md`, `minions-plan`, the explore and ask rules,
the spec template, each `MINIONS.md` and the rules and skills it binds, the
paths the outline's steps cite, every settled Discuss ticket, the accepted
mocks and their contracts, and the working hints. Completion: `brief.md`
holds every item under Brief, every acceptance criterion in the outline is
owned by exactly one spec, and the ticket records the comparison below.

```text
This unit converts the accepted outline on Reads into brief.md and the
attachments in files/. Keep the outline's approach, behaviour and order. If
the Minions rules or a repo limit require changing any of them, write the
map you would propose, then block and name the change.

Choose the Minions shape under minions-plan's shape rules. Map each outline
step to one spec. Split a step when it would break the spec budget or
leave a builder room to infer a second behaviour; merge steps only when one
cannot land on its own, never to save a ticket; say why for each. Put a
high-risk surface in its own small spec where it separates cleanly. If the
map passes the spec budget's count signal, say so in the comparison below.
Set each spec's size and risk under minions-plan's dial rules, with the
signal and path behind each. Make every wave the user asked to see a
checkpoint wave. Propose another only where later waves build on a
contract, schema or visible design the user should review first, with
why.

Add each acceptance criterion the spec template's rules require that the
outline lacks, and list it in the map. Answer each of minions-plan's
question categories from the outline. Take a default only for a choice that
changes nothing the outline delivers and is cheap to reverse, with its
cost, and carry it into each brief it reaches. An answer that would need an
Adds: label is not a default. Block and name every other choice.

Give each brief the For the spec items for the criteria it owns. Quote each contract
more than one spec uses once, exactly as the outline
gives it, and make each brief name it rather than restate it. Give each
brief only the paths its drafter needs, from its steps' Reads and Changes,
with the files it changes as a closed list apart from the paths to read;
open each existing one to confirm it, and the folder of each new one. When
a new file's folder does not exist yet, tell the drafter to cite the
folder as new and name the files inside it in plain words. Give each brief its do-not-change list and Out of
Scope lines, and name other waves by title only, never by how they work.
The closed list includes test files and the files each Definition of Done
item needs; the do-not-change list never names a file on it.

Copy each file a spec needs into files/ as a self-contained copy: inline or
bundle any CSS, tokens and assets a mock links through ../project/, make its
contract banner show the contract the user accepted, including Overrides,
and check the copy still shows its Binding. Attach only accepted mocks and
files a spec uses, place each under the attachment rules in
minions-context.md, and list every other mock made while planning as not
attached, with why.

Before you checkpoint, record on the ticket the comparison of the map with
the outline: each outline step and criterion ID and the spec that owns it,
each split or merge with why, and whether the approach, a contract, a
step's behaviour or the order changed. Write unchanged, or block and name
the change.
```

## Draft spec (spec-drafter, Agent Task)

One ticket per spec. Include the sections `Draft IDs and spec files`,
`Spec budget`, `Revisions` and `Checks file` of `PLAN-FILE.md`. Reads: `brief.md` (its
brief, the map and the shared contracts), the outline, `minions-context.md`,
`minions-plan`, the spec template, the `public-docs` skill file, the paths
its brief names, each `MINIONS.md` and the rules and skills it binds, and the
attachments its brief names. Exclusive scope: its spec file and checks file.
Completion: the spec lints with no error or size warning, and its checks
file records the checks below.

```text
This unit writes one spec and its checks file from your brief and the
outline steps it names. Write the spec from the spec template, following its
rules and minions-plan's drafting rules for the spec's size and risk. Own
exactly the acceptance criteria your brief gives you, and pin each shared
contract exactly as brief.md quotes it. Record the dials in Assumptions; if
a signal minions-plan lists calls for a higher dial, block and name it. Open
each path your brief names before you cite it, and cite only paths you
opened, or mark a path (new). Carry each For the spec item in your brief
into the criterion it names: a case or variant as an extra Example: line,
and a fixture, setup or assertion into that criterion's one Test Plan
entry. Put your brief's do-not-change list under Out
of Scope, and end Technical Notes with your closed file list as "Change only
these files:". When the spec needs code or a decision your brief and the
outline do not cover, block and name it. Write prose the template leaves
open following the public-docs skill file.

Before you checkpoint, check and fix in this order, so the lint and the DoD
check cover the final text:
1. Check the spec is enclosed: it meets the spec budget; it changes only
   the files your brief lists; its Out of Scope names the do-not-change
   list, the later-list items and sibling waves your brief gives, without
   waiving a Definition of Done item; its Technical Notes describe no other
   wave's work; it adds nothing no criterion exercises; and each criterion
   holds one behaviour. If it cannot meet the budget, block and name the
   split. Never compress it to fit.
2. When the spec is not high risk, also check it as the critic's narrow mode
   would: every failure path the code can reach has a criterion; every
   claim about the code is one you verified; every behaviour the change
   must keep is stated and tested; and every criterion's example would fail
   for a wrong implementation. Fix what you find.
3. Lint the spec with the command in your Objective, passing every flag its
   --help lists that applies: always --repo and --size, --draft when the
   spec has a Cross-repo PENDING line, --depends-on when it names an existing
   same-repo key, and --bug when it applies. Do not read the script's
   source. Fix every error and size warning. Resolve each other warning or
   record why it stands.
4. Run the DoD carve-out check minions-plan describes, against MINIONS.md
   or the equivalent committed repo agent DoD, and the rules and skills it
   binds. Fix a waiver of an item that applies unless a settled decision
   names that waiver; a default or assumption does not clear it. Record
   every other conflict as pending the user. If a fix for steps 3 or 4
   changes the spec, run both again.
5. Record the revision, the paths you read and each result in the checks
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
blocks. Under QUESTIONS, also name each behaviour you took from an
attachment that the spec text does not state, and each place where you had
to choose how much to build. Draft no follow-up tickets.
```

## Cold read follow-up (spec-drafter, added unit)

Reads: the cold-read ticket and the paths its FILES and TESTS name.

```text
This unit applies one cold read. Compare the reader's FILES and TESTS with
the files and tests the spec intends, and read its QUESTIONS. Wherever the
reader would touch a different file, write a different test or needed to
ask, change the spec so its text alone settles it. Never answer the reader
instead. Where the reader would touch files outside your brief's list or
build more than the criteria need, tighten the Out of Scope and
do-not-change lines, or block and name a split; never widen the spec to
match. When an extra file is needed for a criterion, block and name the
gap, saying whether the outline step's Changes list the file, so the
architect corrects the brief or the outline is amended first. When the spec changed, raise the revision and lint and run the
DoD carve-out check again as the Draft spec unit does. Record in the checks
file each difference and question with how the spec now settles it.
```

## Spec critic (spec-critic, Adversarial Review)

One ticket per high-risk spec, one pass. Include the section `Spec budget`
of `PLAN-FILE.md` and the step budget from `minions-context.md`. Reads: the spec, its attachments,
the critic, its repository, its `MINIONS.md` and the rules and skills it
binds, and the paths its checks file records. The Objective gives the spec's
shape (task, wave `M<n>.<w>` of a feature, or member of a linked set), the
repo, size and risk, the mode `full`, and the open DoD conflicts.

```text
This unit reviews one Minions spec as your brief describes, in full mode.
Read nothing from the run beyond your Reads. Check every claim against the
repository. Skip what the lint checks. Do not edit the spec. Record your
verdict in your brief's form under Findings, with each finding given an ID
such as <ticket ID>/F-001, a severity of blocker, major, minor or low, its
quoted line, and whether it needs a user decision under the shared test.
Judge scope and size against the spec budget in this prompt: anything a
literal builder could over-build is a finding. Mark a finding that would add behaviour the user did not accept.
```

## Minions plan (plan-author, added unit)

Include the sections `Draft IDs and spec files`, `Spec budget`,
`Revisions`, `Banner`, `Filing part` and `Consistency rules` of this
skill's `PLAN-FILE.md`. Reads: the outline, `brief.md`,
`minions-context.md`, every settled Discuss ticket and the working hints.
Exclusive scope: `plan.md`.

```text
This unit writes plan.md from brief.md and minions-context.md, before the
specs exist: the banner and the Filing part. Mark each manifest entry's
spec revision as pending. Further units arrive through the inbox.
```

The Update unit, sent when every live spec has finished its cold read and
any critic pass, and again for the specs that changed after the final
review's fixes, adds those specs and checks files to Reads, and `brief.md`
and the outline when they changed since `plan.md` was written:

```text
Update plan.md from the specs, brief.md and the outline as they now stand:
the manifest entries for added or retired draft IDs, each manifest entry's
spec revision and attachments, the Checks summary and the Revisions list.
Check the consistency rules in order and record any you cannot meet as a
blocker.
```

## Final review (plan-reviewer, added unit)

One unit on the `plan-reviewer` ticket that reviewed the outline. Include
the sections `Brief`, `Draft IDs and spec files`, `Spec budget`,
`Revisions`, `Banner`, `Filing part` and `Consistency rules` of this
skill's `PLAN-FILE.md`. Reads: `plan.md`, the outline, `brief.md`, every
spec and checks file, `files/`, `minions-context.md`, `minions-plan`, every
settled Discuss ticket, the accepted mocks, `GOALS.md`, `NONGOALS.md`, the
working hints, and for each critic finding a checks file marks fixed, the
critic ticket that raised it and the paths it cites.

```text
This review checks that the Minions plan delivers the accepted outline. Do
not edit it. Try to show it is wrong.

Check the whole set: that every outline acceptance criterion is owned by
exactly one spec and says what the outline says; that no spec goes past the
outline or the non-goals, beyond the additions brief.md lists; that each
shared contract is pinned identically everywhere it is used; that each spec
leaves the next what its brief says; that every outline decision, accepted
assumption, Minions default and accepted mock Binding reaches the specs it
affects; that every spec meets the spec budget or its reason is in the map,
no spec implements, requires or tests a later-list item, no two specs change
the same behaviour, each spec's closed file list matches its brief and
outline steps, every For the spec item appears in the spec that owns its
criterion, and no split left a gap or shared ownership; that every dial
matches the evidence; and the manifest against minions-context.md and the
specs, then the consistency rules in order. For each critic finding a checks
file marks fixed, check that the changed lines settle it, using the finding
and the evidence it cites. Do not otherwise repeat the cold reads or critic
passes: look for what no single spec shows.

Record each finding with an ID such as <ticket ID>/F-001, its owner's file,
the quoted line, evidence, a severity of blocker, major, minor or low, and
whether it needs a user decision under the shared test. Mark a finding that
would add behaviour the user did not accept. Record the checks that found
nothing and the remaining uncertainty.
```

## Refresh (plan-author, added unit)

Reads: `minions-context.md` and `plan.md`.

```text
This unit updates the Filing part from the live data on Reads: the manifest
values that differ, the Minions source time, and the filing blockers. Raise
the revision under the Revisions rule. If a change would alter spec text,
block and name it.
```
