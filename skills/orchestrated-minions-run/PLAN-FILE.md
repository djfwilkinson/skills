# Minions plan files

This file is part of the `orchestrated-minions-run` contract. Read it before
creating a drafting, cold-read or review ticket and before presenting the
outline or the plan. It is not a skill and must not be invoked. Never put it
on a subagent's Reads. Where `PROMPTS.md` says to include a section of this
file, copy that section's text into the assignment prompt.

The run writes two plans. The outline plan, `outline.md`, is an ordinary
engineering plan with no Minions shapes in it, which the user accepts. The
Minions plan, `plan.md`, converts it: a short part for the user and a Filing
part, plus one spec file per task or feature wave, which is the text filed
verbatim. The Minions plan, its specs and the accepted outline must never
disagree.

## Where it lives

The orchestrator creates the plan workspace at the start of the run:

`<project>/.agent-runs/orchestrated-minions-run/<same timestamp-short-name as the run>/`

```text
minions-context.md   planning constraints, live Minions data, rules subagents need
outline.md           the outline plan
brief.md             the Minions shape, the map and one drafting brief per spec
plan.md              the Minions plan: banner, For you and Filing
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
Status, Signed off and Filed lines.

## Minions context

`minions-context.md` holds, in order:

1. **Source.** The plugin folder and version, the paths of the references
   subagents may read (never `minions-spec` or the rule), the lint script
   path, and when each part of the live data was read.
2. **Planning constraints.** What the outline must meet so that conversion
   is translation rather than replanning, each in the words of the
   reference or repo rule it came from, with its path:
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
   outline: its board, required board fields with no default, and the sprint
   new work goes to; and from `minions-spec`, in its words, how a
   downstream ticket in a linked set is held, including whether a downstream
   feature can be. A value that cannot be read is `unavailable: <blocker>`.

## Outline plan

`outline.md` uses the layout of `orchestrated-plan`'s plan file: its
`Banner`, `Part one: for you`, `Part two: for agents` and
`Consistency rules` sections, with these changes.

- **Banner.** Status is `draft | accepted <date>`, and there is no Plan home
  line.
- **Part one.** Step IDs are `S1`, `S2`. What happens next says the accepted
  outline is converted into Minions tickets, which the user signs off
  before anything is filed.
- **Part two, Steps.** Each step also gives: its repo; its acceptance
  criteria, `S<n>.<k>`, one line each, observable and checkable by an
  automated test, including the ones the planning constraints add; the test
  approach, naming the suite and file to extend from discovery's test
  conventions; and the repo's Definition of Done items that apply. Changes
  name paths and what changes in each, not code.
- **Part two, section 10.** Replace For the implementing run with
  **Minions constraints**: for each step, its repo, its acceptance criteria
  count against any repo cap, the high-risk signals that apply and the
  criteria they add, and how it meets each planning constraint. A step that
  cannot meet a constraint is listed with why and what the user accepted;
  a hard cap or Jira's limit cannot be accepted away, so such a step is
  split.
- **Consistency rules.** Replace the rule that matches What happens next
  with For the implementing run by one that matches it with the conversion
  and sign-off this skill runs. Add: every step meets the planning
  constraints or is listed under Minions constraints with what the user
  accepted; every accepted mock's Binding appears in the acceptance criteria
  of the steps that use it; and the outline names no Minions shape (task,
  feature, wave, spec, dial).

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

## Brief

`brief.md` holds, in order:

1. **Minions shape.** Task, chain, feature or linked set, with why, under
   `minions-plan`'s shape rules.
2. **Map.** Each draft ID in filing order with its title, repo, the outline
   steps and acceptance criteria it delivers by ID, size, risk with the
   signal and path behind it, whether it is a checkpoint wave and why, and
   its dependencies. Then each split or merge of outline steps, with why,
   and each acceptance criterion the spec template's rules add, with the
   spec that owns it.
3. **Shared contracts.** Each schema, signature, payload, setting name or
   status set more than one spec uses, quoted exactly as the outline's
   Interfaces and data gives it, with the specs that use it.
4. **Minions questions.** For each question category in `minions-plan`'s
   ask rules: the outline section or decision that settles it, or the
   default taken with its cost and an `Adds:` label where the rules require
   one, and the briefs it reaches. A default is only for a choice that
   changes nothing the outline delivers and is cheap to reverse.
5. **Attachments.** Each file in `files/`, where it came from, where it goes
   (a task, the wave whose spec uses it, or the feature's epic when several
   waves do), and for a mock its contract as the user accepted it:
   `Fidelity`, `Binding`, `Context only` and `Overrides`. Then each mock made
   while planning that is not attached, with why.
6. **One drafting brief per spec.** Its scope and what it must not do; the
   acceptance criteria it owns, by outline ID; the shared contracts it pins;
   what earlier specs give it and what later specs take from it; the paths
   to open, from its outline steps' Reads and Changes; the decisions,
   assumptions and mock Binding that apply; its Definition of Done items;
   its attachments; and its Out of Scope lines.

## Revisions

The outline keeps `orchestrated-plan`'s Revisions line. Each spec's checks
file records its revision, `r<n>`, raised with every change to the spec's
text or its attachments and never for a change to the checks file alone.
The Minions plan's `Revision: R<n>` rises with every change to its
`For you` part or a manifest value, not for the Checks summary, the
Revisions list, or the banner's Status, Signed off and Filed lines.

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

Status: draft | signed off <date> | partly filed <date> | filed <date>
Revision: R<n>
Signed off: R<n> <date> | none
Request: <the user's request, in one or two sentences>
Outline: outline.md (accepted <date>)
Minions plugin: <folder> (version <version>)
Run: <run folder>
Filed: <one line per draft ID, including a feature and each wave, and the linked set's ID: key and Minions link, or the result of a create that returned no key> | not filed
Revisions: <one line per revision: R<n>, what changed, which findings it answers>
```

## Part one: for you

Heading `## For you`, with one `###` subsection per item below, in order.
Written for a developer who has read the accepted outline; the
`user-response` skill governs it. It covers only what conversion adds, and
links the outline rather than repeating it.

1. **What this is.** That it turns the accepted outline, linked, into
   Minions tickets. Say what a Minions task, feature, wave, spec and
   checkpoint wave are before using the words.
2. **The Minions tickets, in order.** For each, by draft ID: a link to its
   spec file, the outline steps it delivers, the repo it changes, and which
   tickets it waits on. Name the checkpoint waves (they pause for the user
   to review and merge before later waves build on them) and why each sits
   where it does, and say that every other wave merges on its own.
3. **What conversion changed or assumed.** Each split or merge of outline
   steps with why; each acceptance criterion Minions' rules added; each
   Minions question answered by a default, with its cost.
4. **Before you sign off.** Each open DoD carve-out conflict, each open or
   declined blocker or major finding, the files attached to each ticket,
   and the filing blockers.
5. **What happens next.** Filing, what it shows and asks, then what Minions
   does with each ticket and what it will ask of the reader and when.

## Part two: filing

Heading `## Filing`, with one `###` subsection per item below, in order,
named as in bold. Engine text, complete enough that an agent in a new
conversation can file from it alone.

1. **Authority.** The spec files are the filed text; this part says how to
   file them; part one and the outline explain intent. Where they differ,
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
   - required board fields with no default: `ask at filing`;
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
   2. Check the banner's Signed off line names the current revision, its
      Status is signed off or partly filed, and each spec is at the
      revision the manifest names. If not, file nothing and say so.
   3. Check each filing blocker, and each `file after` condition, against
      live data. File nothing for a ticket whose blocker or condition still
      holds, and say why.
   4. Read `rules/minions.mdc` and `skills/minions-spec/SKILL.md`, and follow
      `minions-spec`. Pass it, from the manifest, every item the part of
      `minions-plan` that says what to hand to `minions-spec` lists, and
      every title, summary, type, linked-set title, `waveAutoMerge` value,
      dependency and `autoMerge` value.
   5. The plan's sign-off is not consent to file, and this request is not
      the yes. `minions-spec` shows each spec and the resolved choices, and
      asks; values marked `ask at filing` are asked there.
   6. Replace each `PENDING` with the key `minions-spec` says to use, on a
      copy, and lint the copy with `--depends-on` for a same-repo key.
   7. After each create, record its key and Minions link on the Filed line,
      and the linked set's ID when `minions-spec` returns one. When resuming
      a partly filed plan, check each recorded key against live data first.
      A draft ID with a recorded create is never created again: continue a
      partly filed feature with its remaining waves, and for a create that
      returned no key, follow `minions-spec`'s lost-response steps. Set
      Status to `partly filed <date>` until every Minions ticket has a key,
      then `filed <date>`.
   8. If the user asks to change the plan, file nothing more and follow
      Changes after completion in the `orchestrated-minions-run` skill.
7. **Filing blockers.** Each repo that is not ingested, cannot dispatch,
   lacks a board or has blocking setup problems, with what clears it.

## Consistency rules

These apply to the Minions plan and its specs.

- Every acceptance criterion in the accepted outline is owned by exactly one
  spec, and every other criterion a spec holds is one the brief's map lists
  as added.
- Every Minions ticket in the map, part one, the manifest and `specs/`
  appears in all four, one spec per wave for a feature.
- Each spec pins each shared contract it uses exactly as `brief.md` quotes
  it.
- Each spec's Dependencies section matches its manifest entry.
- Each spec's size and risk lines match its manifest entry, and every spec in
  a feature or linked set is large.
- Every outline decision and accepted assumption, and every Minions default
  in the brief, appears in each spec it affects.
- Every accepted mock's Binding is carried into acceptance criteria of the
  specs that use it, its attachment is self-contained and shows the
  contract the user accepted, including `Overrides`, and it goes where the
  brief's Attachments says.
- Every file in `files/` is listed in the manifest or the outline's
  Attachments, and every listed file exists.
- Part one's next steps match How to file.
- No spec or filed manifest value contains an em dash.
