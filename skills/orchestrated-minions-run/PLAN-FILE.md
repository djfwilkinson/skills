# Minions plan files

This file is part of the `orchestrated-minions-run` contract. Read it before
creating a drafting, cold-read or review ticket, before presenting the
outline, and before asking the filing question. It is not a skill and must not be invoked. Never put it
on a subagent's Reads. Where `PROMPTS.md` says to include a section of this
file, copy that section's text into the assignment prompt.

The run writes two plans. The outline plan, `outline.md`, is an ordinary
engineering plan with no Minions shapes in it, which the user accepts, or
which the direction acceptance stands for when it changes nothing. The
Minions plan, `plan.md`, converts it into what filing needs: a banner and a
Filing part, plus one spec file per task or feature wave, which is the text
filed verbatim. It has no part for the user; the filing question is the
user's view of it. The Minions plan, its specs and the accepted outline must never
disagree.

## Where it lives

The orchestrator creates the plan workspace at the start of the run:

`<project>/.agent-runs/orchestrated-minions-run/<same timestamp-short-name as the run>/`

```text
minions-context.md   planning constraints, live Minions data, rules subagents need
outline.md           the outline plan
brief.md             the Minions shape, the map and one drafting brief per spec
plan.md              the Minions plan: banner and Filing
specs/               each spec file and its checks file
files/               attachments the outline and the specs use
```

`.agent-runs/` is gitignored, and nothing here is committed. Each file has
one owner while its ticket is active: the orchestrator owns
`minions-context.md`; the `plan-author` owns `outline.md`, `plan.md`, and
`files/` until the outline is accepted; the `plan-architect` ticket that
`PERSONAS.md` names for the current brief work owns `brief.md`, and `files/`
from then on; each `spec-drafter` owns its spec file and checks file. After
the `plan-author` ticket resolves, the orchestrator edits only the banner's
Status, Approved and Filed lines.

## Minions context

`minions-context.md` holds, in order:

1. **Source.** The plugin folder and version, the paths of the references
   subagents may read (never `minions-spec` or the rule), the lint script
   path, and when each part of the live data was read.
2. **Planning constraints.** What the outline must meet so that conversion
   is translation rather than replanning. The step budget comes first, as
   this run's own rule; every other constraint is in the words of the
   reference or repo rule it came from, with its path:
   - the step budget, so each step can become one small spec that a
     literal builder finishes without improvising:
     - one behaviour per step: its outcome is one sentence that does not
       join two independent behaviours with "and"; a behaviour keeps its
       own failure paths and tests;
     - aim for three to six acceptance criteria, counting criteria for
       behaviour kept, failure paths and risk signals; seven or eight needs
       a sentence under Minions constraints on why it is not two steps;
       above eight, split the step or record why the behaviour cannot be
       split; fewer than three is fine when the step meets the floor;
       never add a criterion to reach a count, and never fold a failure
       path, an affected caller or a separate behaviour into another
       criterion or the For the spec line to get under one; a lower repo
       cap wins;
     - a closed list of the files it changes, including its test files and
       the files its Definition of Done items need, with about five other
       files in one module; a second unrelated module, or a change to a
       contract file another module already reads, is a reason to split; a
       new contract stays with the first behaviour that uses it; a file
       the step creates is marked `(new)`, and when its folder does not
       exist yet the step says so, because the Minions spec lint accepts
       a `(new)` path only in an existing folder;
     - nothing speculative: no symbol, setting, flag, parameter, column or
       branch that no criterion exercises, and a seam only where the repo
       already uses that pattern;
     - a floor: each step still merges on its own, leaves its repo building
       with its tests passing, and delivers a behaviour a test observes, so
       no step is empty scaffolding;
   - each step changes one repo; steps in different repos become separate
     Minions tickets that wait on each other;
   - each step merges on its own and leaves its repo building with its
     tests passing;
   - each step's acceptance criteria are observable and checkable by an
     automated test in that repo, under `minions-plan`'s acceptance-criteria
     rules;
   - `minions-plan`'s high-risk signals, each with how to tell it applies
     and what the work then needs, such as a criterion per affected caller
     and per failure path, so discovery and the outline settle them before
     acceptance; never the size and risk dials themselves;
   - size: each repo's hard cap on acceptance criteria or spec size, or
     `no repo cap`; `minions-plan`'s size guidance on criteria counts, as
     guidance and not a limit; and the spec text limits, a warning above
     28,000 characters and Jira's hard limit of 32,767, as `minions-plan`
     and the spec template state them;
   - each repo's Definition of Done items that add work to a step, from
     `MINIONS.md` or the equivalent committed repo agent DoD `minions-plan`
     accepts;
   - from `minions-spec`, in its words: what is attached, what is never
     attached, the size and count limits, how a ZIP is treated, and where a
     file goes in a feature (the wave whose spec uses it, or the epic when
     several waves do).
3. **Repos.** For each repo in play: label, state (ingested, not ingested,
   or no local checkout), and when ingested its `repoId`, `owner/repo`, local
   checkout path, default Build from and Merge into, tracked branches,
   auto-merge policy, default read-only repos, whether it can dispatch, and
   open setup problems. A value that cannot be read is `unavailable: <blocker>`.
4. **Filing data.** Written at conversion. For each ingested repo in the
   outline: its board, each required board field with the value its default
   sets or none, and the sprint new work goes to; and from `minions-spec`, in its words, how a
   downstream ticket in a linked set is held, including whether a downstream
   feature can be. A value that cannot be read is `unavailable: <blocker>`.

## Outline plan

`outline.md` uses the layout of `orchestrated-plan`'s plan file: its
`Banner`, `Part one: for you`, `Part two: for agents` and
`Consistency rules` sections, with these changes.

- **Banner.** Status is `draft | accepted <date> | accepted <date> by
  direction`, and there is no Plan home line. The `plan-author` sets it
  back to `draft` on any change other than a file-list addition, and
  records each acceptance on the Revisions line with its source:
  `accepted by direction (<direction ticket>)` or
  `accepted (<outline ticket>)`.
- **Part one.** Step IDs are `S1`, `S2`. Section 1 ends with
  **Where this stops** instead of what is out of scope: the edge, then the
  later list, each item with what it would deliver, what it would add now,
  and the reply that brings it back. Before What happens next, add **What
  this adds to the direction**, written to stand on its own for a reader
  who has seen only the direction ask: each change from the accepted
  direction with why, including any decision, mock contract or exact
  wording, or `No change to the direction you accepted.`; then, in a few
  plain lines, the checks the direction did not mention. What happens next
  says the
  outline is converted into Minions tickets, and that the user is asked
  once which tickets will be filed and how they merge before anything is
  filed. Keep the part short: explain each thing once,
  in the fewest words that let the reader check it.
- **Part two, Steps.** Each step also gives: its repo; its acceptance
  criteria, `S<n>.<k>`, each one short line naming one behaviour and its
  observable result, checkable by an automated test, including the ones the
  planning constraints add; the test approach, which is the step's
  Verification field, naming only the suite, the file to extend and the
  existing pattern to follow, from discovery's test conventions; a **For
  the spec** line holding the cases, variants, test data and what a test
  must assert where a criterion line does not pin it, one short item each
  naming the criterion it serves, such as `S2.7: token verifies to the new
  party`; the repo's Definition of Done items that apply; and a
  **Leaves alone** line naming the nearby files, modules and later-list
  items it must not touch. Changes are the closed list of files the step
  changes, with what changes in each, not code.
- **Part two, section 10.** Replace For the implementing run with
  **Minions constraints**: for each step, its repo, its acceptance criteria
  count and files against the step budget and any repo cap, the high-risk
  signals that apply and the criteria they add, and how it meets each
  planning constraint. A step that
  cannot meet a constraint is listed with why and what the user accepted;
  a hard cap or Jira's limit cannot be accepted away, so such a step is
  split.
- **Consistency rules.** Read the rule that every goal's acceptance
  criteria are covered by a step's verification as covered by a step's
  acceptance criteria and For the spec items together. Replace the rule
  that matches What happens next
  with For the implementing run by one that matches it with the conversion
  and filing question this skill runs. Add: every step meets the planning
  constraints or is listed under Minions constraints with what the user
  accepted; every step fits the step budget or records why not, holds one
  behaviour, and has criteria of one short line each; What this adds to
  the direction lists every change from the direction; Interfaces and data
  quotes each contract the direction quoted unchanged, or What this adds
  lists the change; Where this stops matches the edge and the later list
  in `NONGOALS.md`; no step
  delivers a later-list item, and no criterion exists only to serve one;
  every accepted mock's Binding appears in the acceptance criteria of the
  steps that use it; and the outline names no Minions shape (task, feature,
  wave, spec, dial).

## Draft IDs and spec files

Draft IDs name Minions tickets before filing gives them keys: `M1`, `M2` for
tasks and features, `M2.1`, `M2.2` for a feature's waves, and `L1` for a
linked set. They never appear in spec text and are never reused.

- A task's spec is `specs/M<n>-<slug>.md`.
- A feature's waves are `specs/M<n>-<slug>/<n>.<w>-<slug>.md`, one full spec
  per wave. The feature's title and summary live in the manifest.
- Each spec has a checks file beside it with `.checks` before `.md`.
- A spec's Dependencies section uses the template's forms. A key that does
  not exist yet is `PENDING`: `Cross-repo: PENDING (<repo label>) must be
  Done first.` across repos, or `PENDING must be Done first.` for a
  same-repo chain. The manifest maps each `PENDING` line to its upstream
  draft ID.
- Same-repo work is a chain of tasks when each must wait until the one
  before is Done, or a feature when its waves build on one feature branch.
- When a draft ID is retired, its spec and checks files are deleted, and the
  plan's Revisions list records it.

## Spec budget

Each spec meets the step budget, with an Implementation outline of five
steps or fewer, and aims for about 12,000 characters. Above 15,000 is a
reason to split or narrow it, well before the lint's 28,000 warning. Never
fit a spec under a limit by compressing it: do not fold a separate behaviour
into another criterion's examples. Variants of one behaviour stay as extra
`Example:` lines under its criterion, as the spec template says.

The `Size:` line stays as `minions-plan` sets it, so every spec in a feature
or linked set says large. That is Minions' label for the work, not a size
to write to; the spec budget is the limit.

More than about six waves in one feature, or more than three tickets in a
linked set, suggests the edge is wide. Direction shows the same sign in
outline terms: more than about six steps in one repo, or more than three
repos. When splits push the map past it, the architect flags it rather than
packing waves fuller, and the filing question notes it in one line.

## Brief

`brief.md` holds, in order:

1. **Minions shape.** Task, chain, feature or linked set, with why, under
   `minions-plan`'s shape rules.
2. **Map.** Each draft ID in filing order with its title, repo, the outline
   steps and acceptance criteria it delivers by ID, its criteria and file
   counts against the spec budget, size, risk with the signal and path
   behind it, whether it is a checkpoint wave and why, and its
   dependencies. Then each split or merge of outline steps, with why,
   and each acceptance criterion the spec template's rules add, with the
   spec that owns it.
3. **Shared contracts.** Each schema, signature, payload, setting name or
   status set more than one spec uses, quoted exactly as the outline's
   Interfaces and data gives it, with the specs that use it.
4. **Minions questions.** For each question category in `minions-plan`'s
   ask rules: the outline section or decision that settles it, or the
   default taken with its cost, and the briefs it reaches. A default is
   only for a choice that changes nothing the outline delivers and is cheap
   to reverse; an answer that needs an `Adds:` label adds behaviour, so it
   is not a default: the architect blocks and names it.
5. **Attachments.** Each file in `files/`, where it came from, where it goes
   (a task, the wave whose spec uses it, or the feature's epic when several
   waves do), and for a mock its contract as the user accepted it:
   `Fidelity`, `Binding`, `Context only` and `Overrides`. Then each mock made
   while planning that is not attached, with why.
6. **One drafting brief per spec.** Its scope; the acceptance criteria it
   owns, by outline ID; the shared contracts it pins; what earlier specs
   give it and what later specs take from it, named by title only; the
   files it changes, as a closed list including test and Definition of
   Done files, and the paths to read for context, listed separately, both
   from its outline steps; a **Do not change** list of the nearby files
   and modules, and the areas of other waves, never naming a file on its
   own closed list; the decisions,
   assumptions and mock Binding that apply; the For the spec items for the
   criteria it owns;
   its Definition of Done items;
   its attachments; and its Out of Scope lines, naming the later-list items
   and sibling waves a builder could reach for, as behaviours or files and
   never as Definition of Done items.

## Revisions

The outline keeps `orchestrated-plan`'s Revisions line. Each spec's checks
file records its revision, `r<n>`, raised with every change to the spec's
text or its attachments and never for a change to the checks file alone.
The Minions plan's `Revision: R<n>` rises with every change to a manifest
value, not for recording the filing question's answers, the Checks
summary, the Revisions list, or the banner's Status, Approved and Filed
lines.

Lint and the DoD carve-out check hold only for the revision they ran on. A
cold read, critic pass or review holds once each of its findings has a
disposition; the changes made to settle them are checked by the next review
or check, not by repeating it. A spec change made for any other reason
needs the reviews that change touches run again, and the run says which.

## Checks file

Headed by the spec's draft ID and current revision, then in order: each lint
result; the DoD carve-out result and any conflict pending the user; each
cold-reader difference and question with how the spec now settles it; for a
spec that is not high risk, the drafter's self-check; each critic,
final-review and check finding with its ID, severity and disposition (fixed,
and the review or check that verified it; dropped; declined with the reason;
or pending the user, then the user's answer); and the spec revision each
entry covered.

## Banner

```md
# <Plan title, in the user's words>

Status: draft | approved <date> | partly filed <date> | filed <date>
Revision: R<n>
Approved: R<n> <date> | none
Request: <the user's request, in one or two sentences>
Outline: outline.md (accepted <date> | accepted <date> by direction)
Minions plugin: <folder> (version <version>)
Run: <run folder>
Filed: <one line per draft ID, including a feature and each wave, and the linked set's ID: key and Minions link, or the result of a create that returned no key> | not filed
Revisions: <one line per revision: R<n>, what changed, which findings it answers>
```

## Filing part

Heading `## Filing`, with one `###` subsection per item below, in order,
named as in bold. Engine text, complete enough that an agent in a new
conversation can file from it alone.

1. **Authority.** The spec files are the filed text; this part says how to
   file them; the outline explains intent. Where they differ,
   the plan is wrong: report it and file nothing.
2. **Minions source.** The plugin folder and version the specs were checked
   against, and the time of the live data.
3. **Shape and order.** Task, feature, chain or linked set. For a linked set,
   its title and members in order, upstream to downstream. The filing order,
   and how each downstream ticket is held, from `minions-context.md`. A
   downstream feature with no way to be held is marked
   `file after <draft ID> is Done`.
4. **Manifest.** One entry per Minions ticket, by draft ID:
   - kind (task or feature), title, type (story or bug), and linked set if
     any;
   - repo label, `repoId` and local checkout; Build from, Merge into and the
     sprint as planning read them; `autoMerge`: false unless the user asked
     for it and the repo allows it; and read-only repos only when the user
     opted out of the repo default;
   - for a task: its spec file and revision, size, risk, dependencies (an
     existing key, or each `PENDING` line with its upstream draft ID) and
     attachments;
   - for a feature: its one- or two-sentence summary and epic attachments,
     then one sub-entry per wave in order with title, spec file and
     revision, `waveAutoMerge` (false for a checkpoint wave, true otherwise),
     size, risk, dependencies and attachments;
   - for each attachment: its file under `files/`, whether the user
     provided it or it was made for this plan, and where it goes; then each
     mock not attached, with why;
   - each required board field: the value its default sets, or the answer
     the filing question recorded;
   - the lint flags for each spec beyond the file;
   - a value marked `unavailable: <blocker>` is never filed; filing reads it
     from live data before that ticket's create.
5. **Checks.** One line per spec: its revision, a link to its checks file,
   and any open DoD conflict, declined finding or finding the user
   accepted.
6. **How to file.**
   1. Locate the plugin folder that contains `skills/minions-plan/SKILL.md`:
      the one the client's skill list loads, otherwise
      `~/.cursor/plugins/local/minions/`, otherwise the most recently
      modified `~/.cursor/plugins/cache/*/minions/*/`. If its version differs
      from Minions source, say so.
   2. Check the banner's Approved line names the current revision, its
      Status is approved or partly filed, and each spec is at the revision
      the manifest names. If not, file nothing and say so.
   3. Check each filing blocker, and each `file after` condition, against
      live data. File nothing for a ticket whose blocker or condition still
      holds; record it on the Filed line as `not filed: <reason>; clears
      when <condition>`, and say why.
   4. Read `rules/minions.mdc` and `skills/minions-spec/SKILL.md`, and follow
      `minions-spec`. Pass it, from the manifest, every item the part of
      `minions-plan` that says what to hand to `minions-spec` lists, and
      every title, summary, type, linked-set title, `waveAutoMerge` value,
      dependency and `autoMerge` value.
   5. The approved filing question is `minions-spec`'s consent already
      given, and the Minions rule's confirmation, for every ticket it
      listed, including one a blocker held back that has since cleared, and
      it covers each spec as written: do not show spec text. Build
      `minions-spec`'s summary from live data. When every value matches the
      manifest, file without asking; when one differs, show the difference
      and ask. Still ask for every decision `minions-spec` or the rule
      requires, such as a filing-time lint error, a failed attachment
      upload, or a failed, lost or stale submission. Report each substituted
      Dependencies line; do not ask about it.
   6. Replace each `PENDING` with the key `minions-spec` says to use, on a
      copy, and lint the copy with `--depends-on` for a same-repo key.
   7. Before each create, write `pending <clientRequestId>` for that draft
      ID on the Filed line; before each wave added to a filed feature,
      write `pending wave <title> on <epic key> at version <n>`. After
      each, record the key and Minions link there, the linked set's ID when
      `minions-spec` returns one, and each step `minions-spec` takes right
      after it (pausing a downstream task, attaching files, adding to the
      linked set, assigning) as `done` or `pending`.
   8. When resuming, check each recorded key and step against live data
      first, a downstream task's pause before anything else, and report a
      task that is running unheld. A draft ID with a recorded create is
      never created again, and a step live data shows done is not repeated.
      For a `pending` request ID or a create that returned no key, call
      `get_submission` and follow `minions-spec`'s lost-response steps; for
      a `pending` wave, read the feature and match its waves before adding
      it again.
   9. A create or wave that fails, or that the user declines when a value
      differs, is recorded as `not filed: <reason>; clears when
      <condition>`. A failed `create_task` or `create_feature` keeps its
      request ID, for a retry with the same payload, which the manifest and
      spec revision rebuild. Status stays `approved <date>` until a ticket
      is filed, is `partly filed <date>` while any approved ticket has no
      key, and becomes `filed <date>` when every approved ticket has one.
   10. If the user asks to change the plan, file nothing more and follow
      Changes after completion in the `orchestrated-minions-run` skill.
7. **Filing blockers.** Each repo that is not ingested, cannot dispatch,
   lacks a board or has blocking setup problems, with what clears it.

## Consistency rules

These apply to the Minions plan and its specs.

- Every acceptance criterion in the accepted outline is owned by exactly one
  spec, and every other criterion a spec holds is one the brief's map lists
  as added.
- Every Minions ticket in the map, the manifest and `specs/` appears in all
  three, one spec per wave for a feature.
- Each spec pins each shared contract it uses exactly as `brief.md` quotes
  it.
- Each spec's Dependencies section matches its manifest entry.
- Each spec's size and risk lines match its manifest entry, and every spec in
  a feature or linked set is large.
- Every spec meets the spec budget, or the brief's map records why not.
- No spec implements, requires or tests a later-list item; naming one
  under Out of Scope is expected. No two specs change the same behaviour.
- Each spec's closed file list matches its brief. The briefs' closed lists
  for an outline step together match that step's Changes, with no file
  outside them.
- Each spec's Out of Scope and do-not-change lines match its brief, and none
  waives a Definition of Done item that applies, except a conflict its
  checks file records as pending the user or accepted by them.
- Every outline decision and accepted assumption, and every Minions default
  in the brief, appears in each spec it affects.
- Every For the spec item appears in the spec that owns its criterion: a
  case or variant as an `Example:` line under that criterion, and a fixture,
  setup or assertion in that criterion's one Test Plan entry.
- Every accepted mock's Binding is carried into acceptance criteria of the
  specs that use it, its attachment is self-contained and shows the
  contract the user accepted, including `Overrides`, and it goes where the
  brief's Attachments says.
- Every file in `files/` is listed in the manifest or the outline's
  Attachments, and every listed file exists.
- No spec or filed manifest value contains an em dash.
