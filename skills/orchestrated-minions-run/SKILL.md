---
name: orchestrated-minions-run
description: Plan work for Minions through an orchestrated run in the product-run style, ending in an accepted outline plan converted into Minions specs and a signed-off filing plan. Use only when explicitly invoked by the user.
disable-model-invocation: true
argument-hint: "<what to plan for Minions>"
---

# Orchestrated Minions run

This skill is user-invoked. Start it only when the user explicitly invokes
`orchestrated-minions-run`.

Minions builds in the cloud from specs filed verbatim. This run works in two
halves. First it plans the work as an ordinary engineering plan, aware only of
the constraints Minions sets, and the user accepts that outline plan. Then it
converts the accepted plan into Minions specs, checks them, and ends when the
user signs off a short filing plan.

It requires `/orchestrated-run`, `orchestrated-product-run`,
`orchestrated-plan`, `grill-to-done`, `user-response`, `public-docs`, and the
Minions plugin with its MCP server. Start one orchestrated run and apply this
skill as its process. The `orchestrated-run` skill and its references stay
authoritative except for the settings under Run settings.

Read these before acting, and record their paths in `WORKINGHINTS.md` as
required reads after compaction:

- this skill file, [PERSONAS.md](PERSONAS.md), [PLAN-FILE.md](PLAN-FILE.md)
  and [PROMPTS.md](PROMPTS.md);
- `orchestrated-product-run`'s `SKILL.md` (run settings and stages 1 to 3),
  `PERSONAS.md` and `PROMPTS.md`;
- `orchestrated-plan`'s `SKILL.md`, `PERSONAS.md`, `PLAN-FILE.md` and
  `PROMPTS.md`;
- the `grill-to-done`, `user-response` and `public-docs` skill files;
- the Minions references, under Minions references below.

If one cannot be read, report the blocker rather than proceeding from memory.

## Minions references

The plugin folder is the one that contains `skills/minions-plan/SKILL.md`:
three levels above the `minions-plan` skill file the client's skill list
loads; otherwise `~/.cursor/plugins/local/minions/`; otherwise the most
recently modified `~/.cursor/plugins/cache/*/minions/*/`. Skip any folder
without that file. When none is found, stop and tell the user this skill
needs the Minions plugin installed.

The Minions references are, inside that folder, `skills/minions-plan/SKILL.md`
and every file the section of it that lists its scripts and references
names, `skills/minions-spec/SKILL.md`, and `rules/minions.mdc`. The
orchestrator reads `minions-plan`, `minions-spec` and the rule in full at the
start, without invoking them, to write the planning constraints. Record the
folder, the version in `.cursor-plugin/plugin.json`, and the reference paths
in `WORKINGHINTS.md`.

Authority:

- The references win on what the specs, the tickets, the checks and the
  filing must satisfy. Follow every requirement they state, including ones
  written as steps, except where the next bullet names a replacement. When
  one is not mentioned in this skill, follow it and log it in `LOG.md`.
- This skill replaces these parts of `minions-plan`, on purpose:
  - discovery, mocks, proposal rounds and the accepted outline plan replace
    its explore, approaches and design steps, and `grill-to-done` rounds
    with no question cap replace its capped questions and its question-tool
    asks;
  - its question categories are answered from the outline plan; a default
    is taken only for a choice that changes nothing the outline delivers
    and is cheap to reverse, and every other choice goes to the user;
  - its shape confirmation before drafting moves to the sign-off: the user
    accepts the steps at direction and the outline, and the Minions shape
    and checkpoint waves at sign-off;
  - a cold read for every spec, which also gets the spec's attachments; one
    critic pass only for a high-risk spec; a drafter self-check of the
    narrow critic's categories for every other spec; and a final review of
    the whole set;
  - its user review is replaced by the sign-off of the plan's short
    `For you` part, which accepts the specs it links; specs are linked, not
    shown, and the lint results, cold-reader questions and critic outcomes
    stay in each spec's linked checks file;
  - only the accepted mocks and the files a spec uses are attached; each
    other mock made while planning is listed in the manifest as not
    attached, with why;
  - filing is a separate yes through `minions-spec` at every size, and
    `minions-spec` shows each spec in full then.

Never put `minions-spec` or the rule on a subagent's Reads; both direct
Minions MCP calls. The orchestrator copies what subagents need from them into
`minions-context.md`.

## Minions live data

Only the orchestrator calls Minions MCP tools, under the same rule that keeps
external ticket sources out of subagents. The run makes no call that changes
Minions work. Handle any Minions authentication in the main thread under the
user's authorization rules.

1. **Repos.** Call `list_repos` and run the repo-resolving script over every
   open workspace folder, matching checkouts to repos as `minions-plan` does.
   Record each repo in play as ingested, not ingested, or without a local
   checkout. A repo the request names that `list_repos` lacks may not be
   ingested yet; say so rather than that it does not exist. For each
   ingested repo, call `get_repo_setup`, and `get_repo_problems` when setup
   reports open problems.
2. **Filing data.** For each ingested repo in the accepted outline plan,
   call `list_board_fields` and `list_sprints`.

Write each result into `minions-context.md` as PLAN-FILE.md's Minions context
section says. A value that cannot be read because of a filing blocker is
recorded as `unavailable: <blocker>`, never guessed. Step 1 runs at the start
and step 2 at conversion; both run again before sign-off.

When the repos in play are unclear, or a repo in play has no local checkout,
open a `Discuss/Gather Inputs` ticket before discovery; a missing checkout
blocks discovery for that repo, because the plan may cite only code that was
read. A repo that is not ingested, cannot dispatch, has no board or has
blocking setup problems is a filing blocker: record it, name
`/minions-setup-repo` where it applies, and keep planning. When later work
brings another repo into play, repeat step 1 for it, and step 2 once
conversion has started.

## Run settings

Record these as user-confirmed working hints at the start. Invoking this skill
confirms them.

- **Planning settings.** Apply `orchestrated-plan`'s Planning depth is
  standard, Not implementation and Streaming settings to this run's
  `plan-author`, `plan-reviewer`, `plan-architect` and `spec-drafter`
  tickets, with these changes: there is no publish unit; a review unit's
  `Covers` line names the files it judges; checkpoints record
  `Snapshot: none (non-implementation; gitignored workspace)`; and
  `PERSONAS.md` says which persona has a second ticket at another level.
- **Gates.** A stage step that waits on a checkpoint waits for a reconciled
  `done` checkpoint. A `blocked` or `failed` one goes to Research, a
  `grill-to-done` round or the stage that owns the change it names, and
  the unit runs again.
- **Minions awareness.** The first half plans without Minions shapes: no
  tasks, features, waves, specs or dials. It meets only the planning
  constraints in `minions-context.md`, including the step budget, which
  every unit that shapes or reviews the outline plan reads.
- **Scope edges.** These replace `orchestrated-product-run`'s end-to-end
  minimal-complete baseline and its optional extras for this run.
  - The run understands widely and builds narrowly. A decision is settled
    now only when a different answer changes something built now. A fact
    later work will need is recorded, but builds nothing. Everything else
    waits on the build edge.
  - The build edge is where this work stops: the smallest piece that gives
    a working, tested, useful result for the user's outcome, without hacks
    and with nothing no test exercises. When the repo's Definition of Done
    or reject criteria forbid code with no caller, the edge includes a real
    caller. Examples in a request show intent; they are not deliverables
    until the user puts them inside the edge.
  - The later list holds each part of the request, and each worthwhile
    extra, outside the edge: `E1`, `E2`, marked asked for or extra, each
    with what it would deliver, the scope and engineering uncertainty it
    would add now, and what would make it worth bringing back. It is
    recorded in `NONGOALS.md`, and its questions are `parked` with that
    trigger. The user pulls an item back with `+E<n>`.
  - Definition of Done items that apply, and the criteria a high-risk signal
    requires, are never moved to the later list.
  - Frame every edge positively, as a trade-off the user controls, in this
    shape: "Doing X now adds about N steps and open questions about Y. We
    could set our edges at Z and keep X on the later list. Where would you
    like the edge?" Never call work scope creep, unnecessary, bloat or too
    big, or tell the user they do not need it.
  - Ask about the edge once, at the start of Direction, and skip it when
    the request is already one small, bounded change. Raise it again only
    when new evidence adds a step or an open question to what is built
    now. Once the user sets an edge or pulls an item back, do not push back
    on it; keep its steps small instead.
- **Review rounds.** These replace `orchestrated-plan`'s Review setting.
  - A file's first review is: the outline review for `outline.md`; the
    critic pass for a high-risk spec; the final review for every other spec
    and for `plan.md`. A cold read is not a review.
  - After a file's first review, its owner fixes every blocker, major and
    minor finding, and records each low finding as dropped.
  - After a later review or check, its owner fixes every blocker and major
    finding, and records each other one as dropped.
  - The outline review and the final review are each followed by one
    checking round, a `plan-reviewer` check at `senior` of the fixes, which
    raises only blocker or major findings. The final review checks a
    critic pass's fixes. Anything still open after a checking round goes to
    the next user ask as pending the user.
  - Send a review ticket's findings to each owner whole, as one fix
    request, saying whether it is the file's first review; do not triage
    them one by one. The owner blocks on a finding that needs a user
    decision under the shared test, changes a brief, or changes what the
    user accepted. Settle the user decisions from one review in one grouped
    `grill-to-done` round.
- **Models question.** Apply `orchestrated-product-run`'s setting, adding
  the `--personas` flags in `PERSONAS.md`.
- **Personas.** `PERSONAS.md` adds `plan-architect`, `spec-drafter`,
  `spec-cold-reader` and `spec-critic`, their parallel sessions, the levels
  this run uses, and its model rules.
- **Product settings.** Apply `orchestrated-product-run`'s Minimal
  non-hacky solutions and First-party mocks and scoped mock contracts
  settings. An accepted sign-off mock is also an artefact Minions builds to
  and checks against: it becomes an attachment of the specs that use it,
  with its accepted contract.
- **Plan workspace.** Create it as PLAN-FILE.md's Where it lives says. It is
  not published: Jira holds the filed text.
- **Coverage.** A live spec is covered at its current revision when it has:
  a clean lint and a DoD carve-out check at that revision, with every
  conflict fixed or pending the user; an applied cold read; for a high-risk
  spec, a critic pass, and otherwise the drafter's self-check; the final
  review and its checking round; a disposition for every finding (fixed,
  dropped, declined with a reason, or pending the user); `plan.md` updated
  from it after the final review's fixes; and the user's sign-off of the
  plan revision that names it, with an answer recorded for everything that
  was pending the user.
- **Writing.** The `user-response` skill governs the outline plan's
  `For you` part, the Minions plan's `For you` part and every ask. Spec text
  follows the Minions spec template and its rules, and `public-docs` only
  where they are silent. The outline plan's `For agents` part and the
  Minions plan's Filing part are engine text.

The goal is `G-001`: a signed-off Minions plan for the request exists in the
plan workspace, ready to file except for recorded filing blockers. It is the
run's only goal; reconciling discovery and proposal rounds records unknowns,
non-goals and mock contracts but adds no goal. Its acceptance criteria are the
direction acceptance, the outline acceptance and every live spec covered
under Coverage. Its Verification is `defined`: the direction, outline and
sign-off Discuss tickets resolved; every drafting, cold-read, critic, review
and check ticket for a live draft ID resolved, and the tickets of each
retired draft ID cancelled with its retirement logged; and each live spec
covered under Coverage. Non-goals: filing during the run, implementing the
work, and changing project files.

## Stages

Work through the stages in order. A stage may start before the previous one
finishes when its inputs are ready and tickets allow it.

### 1. Start

1. Run step 1 of `orchestrated-run`'s Start the run, then create
   `<run-dir>/mocks/` and the plan workspace.
2. Locate and read the Minions references, run step 1 of Minions live data,
   and write the planning constraints.
3. Run step 2 of Start the run.
4. Set `G-001` active. Decide, as `orchestrated-product-run`'s stage 1
   does, whether a `locator` survey runs before discovery. Create that wave,
   or else the discovery ticket, as this run's bootstrap and request
   Research, dispatch it, record `ROSTER.md` as provisional, then apply the
   Models question setting.

### 2. Discovery

Run stage 1 of `orchestrated-product-run` with the Discovery block from
`PROMPTS.md`, putting any survey tickets on its Reads. Reconcile as that
stage does, record the later list in `NONGOALS.md` as a draft until
Direction accepts it, and add the repo rules and risk signals the discovery
ticket records to the planning constraints.

### 3. Mocks and prototypes

Run stage 2 of `orchestrated-product-run` with these changes. Before the
edge is set, make a quick wireframe only when seeing a flow is needed to
choose the edge or a decision that is settled now. Make production-styled
sign-off mocks only after the edge is set, and only for what it builds; a
later-list item appears in a mock only as `Context only`. Work with no
interface to show needs no mock. A sign-off mock is made self-contained
before it is shown, because an accepted one becomes a Minions attachment.

### 4. Direction

Run stage 3 of `orchestrated-product-run` with its Proposal + Decisions
structure, and these changes:

- Unless Scope edges skips it, the first round leads with the edge: two or
  three nested places to stop, from the smallest useful one up, each with
  what the user can do when it lands, its rough number of steps, the open
  questions it brings, and what stays on the later list. Say when an
  option has more than about six steps in one repo or changes more than
  three repos, as a sign its edge is wide. Recommend the
  smallest edge that meets the repo's Definition of Done and reject
  criteria. Then ask only the decisions settled now at that edge; the
  questions of a wider edge wait on the edge decision. The later list
  replaces the optional extras, with the same `+E<n>` replies.
- When the user picks a wider edge or pulls an item back, move that work
  from the later list into the edge in `NONGOALS.md`, reopen its parked
  questions, and send Research for any steps, contract, risks, tests or
  repo rules discovery did not cover for it, before asking for acceptance.
  Do not repeat discovery for unchanged work.
- The proposal weighs the real engineering approaches, recommends one with
  why, and gives each rejection's concrete reason. It quotes the contract
  that changes as it will look. Where a step meets a high-risk signal in
  the planning constraints, it names each affected caller with the
  behaviour it keeps, and each failure path.
- It gives the steps in plain words: what each delivers, the repo it
  changes, their order and which wait on others. It names a planning
  constraint only where a step would break it.

There is no stop mode. Once no product decision or `fog` entry that shapes
what is built now remains open, ask the user to accept the current
proposal: the edge and the later list, the approach, the contract, the
steps and their order. An open question about a later-list item does not
hold it up. That resolved acceptance is the direction acceptance. Any later change to what it accepted comes back
to this stage first.

### 5. Outline plan

1. Create a `plan-author` Agent Task with the Outline prompt.
2. When it checkpoints, create the `plan-reviewer` ticket with the Outline
   review prompt, then run its fixes and checking round under Review rounds
   with the Fix and Check prompts.
3. Settle any decision the outline lists as open in one `grill-to-done`
   round, and have the `plan-author` apply the answers.
4. Present the outline in one `Discuss/Gather Inputs` ticket, as
   `orchestrated-plan`'s stage 7 presents a plan: lead with the acceptance
   request, open `outline.md` where the client allows it, and ask the user
   to read its `For you` part. Add any blocker or major finding pending the
   user, and say that accepting adopts the edge and the later list, the
   approach, the steps and their order, and that conversion into Minions
   specs follows. That resolved
   acceptance is the outline acceptance. Send the `plan-author` a
   `decision` to set the outline's Status to `accepted <date>`.

On changes, amend through the `plan-author`'s inbox, check the changed parts
with the Check prompt, and present again. A change to what direction accepted
goes back to Direction first.

### 6. Conversion

1. Run step 2 of Minions live data.
2. Create a `plan-architect` Agent Task with the Brief prompt. It turns the
   accepted outline into the Minions shape and one drafting brief per spec,
   and records on its ticket how the map compares with the outline.
3. When it checkpoints, reconcile that comparison; do not reread the plans
   to make it. A split or merge of steps, the Minions shape and the
   checkpoint waves are conversion choices that the sign-off shows. A
   change to the approach, a contract, the behaviour a step delivers or the
   order goes back to stage 5 as an outline change. When the architect
   flags that splits pushed the map past the spec budget's count signal,
   `plan.md` shows it under what conversion changed; do not ask about the
   edge again.
4. Create one `spec-drafter` ticket per spec with the Draft spec prompt, all
   at once, and send the open `plan-author` the Minions plan unit.

- A unit blocked on a missing fact gets Research; one blocked on a decision
  gets a `grill-to-done` round, with options prepared first as
  `grill-to-done` requires. A gap in a brief goes to the `plan-architect`
  that `PERSONAS.md` names for later brief work, and the change to each
  affected drafter. A file a criterion needs that its outline step's
  Changes lack is an outline gap: the `plan-author` adds it to the step
  and records it under the outline's Revisions line as a file-list
  addition, the architect adds it to the brief, `plan.md` lists it under
  what conversion changed, and the final review checks it. It goes back to
  stage 5 only when it changes the approach, a contract, a step's behaviour
  or the order. Route each answer
  back through the inbox.
- Turn a dial up when new evidence matches a signal the references list, say
  so in the next progress update, and redo the checks it controls. Turn one
  down only when the user asks.
- When the map changes, send it to that `plan-architect` as a `decision`
  naming the new and retired draft IDs, then open drafters for the new ones.
  Discard late results for a retired draft ID and cancel its pending units.

### 7. Checks

Each spec goes through these in order, independently of the others:

1. When its drafter checkpoints, create its `spec-cold-reader` ticket with
   the Cold read prompt.
2. Send the result to its drafter with the Cold read follow-up prompt.
3. When the spec is high risk, create its `spec-critic` ticket with the Spec
   critic prompt, and send the findings to its drafter with the Fix prompt.

When every live spec has finished these, send the `plan-author` its Update
unit, then send the `plan-reviewer` the Final review prompt. When its fixes
have checkpointed, send the `plan-author` the Update unit again for the specs
that changed, then run the checking round. The stage ends when every live
spec meets Coverage except sign-off.

### 8. Sign-off

Run both steps of Minions live data again. When a manifest value or filing
blocker changed, send the Refresh prompt and wait for its checkpoint; a
refresh that would change spec text or the `For you` part goes through
Checks first.

Present the current revision in one `Discuss/Gather Inputs` ticket. Lead with
the sign-off request in the user's words, open `plan.md` where the client
allows it, and ask them to read its `For you` part. Say it covers only what
conversion added to the outline they accepted; the edge is not asked about
again. Then give, in plain words:

- each open DoD (Definition of Done) carve-out conflict in its own block: the
  spec line, the repo rule it waives, and that signing off tells the Minions
  builder to skip that work;
- each blocker or major finding pending the user or declined, with the spec
  line, the reason in plain words (never a critic category label), and
  that signing off leaves it out;
- the checkpoint waves, and that every other wave merges into the feature
  branch on its own, which signing off approves; the feature's own
  auto-merge stays off unless the user asked for it;
- a link to each spec by its full path, and that signing off accepts them as
  the text Minions builds from, while filing still shows each spec and asks
  for its own yes.

The basis is whether the Minions tickets deliver the accepted outline, and
whether the checkpoint waves pause where the user wants to review. Do not
use a structured form. Change nothing in the plan while the ask is open; when
a change is needed, withdraw the ask first. A change to the outline goes back
to stage 5; other changes go through Checks; then present the new revision.
When the user signs off, have each owner record the user's answer on every
item that was pending the user.

### 9. Complete

Send `closing` to every open streaming ticket and reconcile each to
`resolved`. Set the banner's Signed off line to the revision and date, and
its Status to `signed off <date>`, then complete under the `orchestrated-run`
completion rules. The completion message opens with
`**This orchestrated run is complete.**`, then gives the paths of the outline
and the plan, what the Minions tickets deliver, the decisions and
assumptions, any filing blocker, and the later list, with the reply that
starts a new run for any item.

End with one filing offer: Minions will get the listed tickets, and filing
shows each spec and the resolved branches, fields and sprint for a final yes.
Give the reply that starts it. Offer once and do not wait on it. A yes is the
user asking to file, not the filing yes: follow the plan's How to file
section. To file later, the user can ask: `File the Minions plan at
<plan-path>. Follow its How to file section.`

## Changes after completion

When the user asks to change a completed plan, before or during filing, file
nothing more. Register the run again, set `G-001` active, the banner's Status
to `draft` and its Signed off line to `none`, and open new tickets for the
owners of what changes, with the earlier tickets on Reads; this is an
exception to `orchestrated-plan`'s one-ticket rule, because the earlier
tickets are closed. Take the change through the stages it needs, from the
outline when it changes what the outline says, and sign off again. A Minions
ticket already filed changes only through Minions, with its own consent.

## Recovery

After compaction, read the required reads in `WORKINGHINTS.md`, then rebuild
from the run files, the plan workspace and the tickets. Restore pending inbox
items and any presented ask before sending or presenting anything again. The
stage is the earliest one whose evidence is missing:

- start: the plugin folder or version is not recorded, the plan workspace or
  `ROSTER.md` is missing, or `minions-context.md` lacks the planning
  constraints or a repo in play;
- discovery: the discovery ticket, or a survey it waits on, has no `done`
  checkpoint;
- mocks: a mock the next round relies on has no `done` checkpoint;
- direction: a decision or `fog` entry that shapes what is built now is
  open in `UNKNOWNS.md`, the later list (or `later list: none`) is not in
  `NONGOALS.md`, or no resolved Discuss ticket accepts the current edge and
  later list, approach, contract, steps and order;
- outline: `outline.md` is missing, its review or checking round has not
  finished, a decision it lists is open, or no resolved Discuss ticket
  accepts it since its last change other than a file-list addition;
- conversion: a filing-data value for a repo in the outline is neither read
  nor recorded unavailable, the `plan-architect` has no `done` checkpoint
  with a comparison for the accepted outline revision, or a live draft ID
  has no spec, no `plan.md` entry, or no clean lint at its current revision;
- checks: a live spec lacks any Coverage evidence short of sign-off, in the
  order Coverage lists it;
- sign-off: live data was not refreshed after the last change, no resolved
  Discuss ticket signs off the current revision, or an item pending the user
  has no recorded answer;
- complete: a streaming ticket is not resolved, the banner is not signed off,
  or the completion message has not been sent.
