---
name: orchestrated-minions-run
description: Plan work for Minions through an orchestrated run in the product-run style, ending in a signed-off plan that holds every Minions ticket's full spec and how to file it. Use only when explicitly invoked by the user.
disable-model-invocation: true
argument-hint: "<what to plan for Minions>"
---

# Orchestrated Minions run

This skill is user-invoked. Start it only when the user explicitly invokes
`orchestrated-minions-run`.

Minions builds in the cloud from specs filed verbatim. This run settles the
direction with the user early, then drafts and checks every Minions spec in
parallel, and ends when the user signs off a plain-language plan.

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
- `orchestrated-plan`'s `SKILL.md`, `PERSONAS.md` and `PROMPTS.md`;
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
names, `skills/minions-spec/SKILL.md`, and `rules/minions.mdc`. Read
`minions-plan`, `minions-spec` and the rule in full before discovery, without
invoking them. Record the folder, the version in
`.cursor-plugin/plugin.json`, and the reference paths in `WORKINGHINTS.md`.

Authority:

- The references win on what the specs, the tickets, the checks and the
  filing must satisfy. Follow every requirement they state, including ones
  written as steps, except where the next bullet names a replacement. When
  one is not mentioned in this skill, follow it and log it in `LOG.md`.
- This skill replaces these parts of `minions-plan`, on purpose:
  - discovery, mocks and proposal rounds replace its explore, approaches and
    design steps, and `grill-to-done` rounds with no question cap replace its
    capped questions and its question-tool asks;
  - a cold read before the critic at every size, two critic passes per spec
    at every size, and a final review of the whole plan;
  - the user signs off the plain-language plan, and that sign-off accepts
    the specs it links; specs are linked, not shown, before filing;
  - filing is a separate yes through `minions-spec` at every size, and
    `minions-spec` shows each spec in full then.

Never put `minions-spec` or the rule on a subagent's Reads; both direct
Minions MCP calls. The orchestrator copies what subagents need from them into
`minions-context.md`.

## Minions live data

Only the orchestrator calls Minions MCP tools, for setup and refresh, under
the same rule that keeps external ticket sources out of subagents. The run
makes no call that changes Minions work. Handle any Minions authentication in
the main thread under the user's authorization rules.

1. Call `list_repos` and run the repo-resolving script over every open
   workspace folder, matching checkouts to repos as `minions-plan` does.
   Record each repo in play as ingested, not ingested, or without a local
   checkout. A repo the request names that `list_repos` lacks may not be
   ingested yet; say so rather than that it does not exist.
2. For each ingested repo, call `get_repo_setup`, `list_board_fields` and
   `list_sprints`, and `get_repo_problems` when setup reports open problems.
3. Write `minions-context.md` as PLAN-FILE.md's Minions context section
   says.

When the repos in play are unclear, or a repo in play has no local checkout,
open a `Discuss/Gather Inputs` ticket before discovery; a missing checkout
blocks discovery and drafting for that repo, because a spec may cite only
code that was read. A repo that is not ingested, cannot dispatch, has no board
or has blocking setup problems is a filing blocker: record it, name
`/minions-setup-repo` where it applies, and keep planning. When later work
brings another repo into play, repeat steps 1 to 3 for it.

## Run settings

Record these as user-confirmed working hints at the start. Invoking this skill
confirms them.

- **Planning settings.** Apply `orchestrated-plan`'s Planning depth is
  standard, Not implementation and Streaming settings to this run's
  `plan-architect`, `spec-drafter`, `plan-author` and `plan-reviewer`
  tickets, with these changes: there is no publish unit; a review unit's
  `Covers` line names the units it judges; and checkpoints record
  `Snapshot: none (non-implementation; gitignored workspace)`.
- **Review rounds.** These replace `orchestrated-plan`'s Review setting:
  - Critic pass 1: the spec's drafter fixes every finding, low ones
    included.
  - Critic pass 2 checks those fixes and the spec as it now stands. The
    drafter fixes blocker and major findings and records the rest, which
    may be declined with a reason. A spec gets no third critic pass.
  - Final review: one `plan-reviewer` review of the whole plan. Its findings
    are fixed by each file's owner. Then one checking round: a critic check
    pass on each spec that changed, and a `plan-reviewer` check at `senior`
    when `plan.md` changed. Anything still open after it goes to sign-off.
  - Send a review ticket's findings to each owner whole, as one fix request;
    do not triage them one by one. The owner blocks on a finding that needs
    a user decision under the shared test, changes a brief, or changes what
    direction accepted. Settle the user decisions from one review in one
    grouped `grill-to-done` round.
- **Models question.** Apply `orchestrated-product-run`'s setting, adding
  the `--personas` flags in `PERSONAS.md`.
- **Personas.** `PERSONAS.md` adds `plan-architect`, `spec-drafter`,
  `spec-cold-reader` and `spec-critic`, their parallel sessions, and the
  levels this run uses.
- **Product settings.** Apply `orchestrated-product-run`'s Minimal
  non-hacky solutions and First-party mocks and scoped mock contracts
  settings.
- **Plan workspace.** Create it as PLAN-FILE.md's Where it lives says. It is
  not published: Jira holds the filed text.
- **Coverage.** A spec is covered at its current revision when it has a
  clean lint and DoD carve-out check, an applied cold read, both critic
  passes, the final review and its checking round, and a disposition for
  every finding, and the user has signed off the plan revision that names
  it.
- **Writing.** The `user-response` skill governs the user's part of the plan
  and every ask. Spec text follows the Minions spec template and its rules,
  and `public-docs` only where they are silent. The Filing part is engine
  text.

The goal is `G-001`: a signed-off Minions plan for the request exists in the
plan workspace, ready to file except for recorded filing blockers. It is the
run's only goal; reconciling discovery and proposal rounds records unknowns,
non-goals and mock contracts but adds no goal. Its acceptance criteria are the
direction acceptance and every spec covered under Coverage. Its Verification
is `defined`: the direction and sign-off Discuss tickets resolved, every
drafting, cold-read, critic and review ticket resolved, and each spec's last
lint clean with no size warning. Non-goals: filing during the run,
implementing the work, and changing project files.

## Stages

Work through the stages in order. A stage may start before the previous one
finishes when its inputs are ready and tickets allow it.

### 1. Start

1. Run step 1 of `orchestrated-run`'s Start the run, then create
   `<run-dir>/mocks/` and the plan workspace.
2. Locate the Minions references and read the live data.
3. Run step 2 of Start the run.
4. Set `G-001` active. Create the discovery ticket as this run's bootstrap
   and request Research, dispatch it, record `ROSTER.md` as provisional, then
   apply the Models question setting.

### 2. Discovery

Run stage 1 of `orchestrated-product-run`, including its `locator` survey for
large or unfamiliar projects, with the Discovery block from `PROMPTS.md`.
Reconcile as that stage does.

### 3. Mocks and prototypes

Run stage 2 of `orchestrated-product-run` as written. A mock whose assets sit
outside the run's project root is made self-contained before it is shown.

### 4. Direction

Run stage 3 of `orchestrated-product-run` with its Proposal + Decisions
structure, and these changes:

- The proposal weighs the engineering approaches as `minions-plan` requires
  for the size, recommends one with why, and gives each rejection's concrete
  reason. It quotes the contract that changes as it will look. At high risk,
  it names each affected caller with the behaviour it keeps, and each failure
  path.
- It gives the Minions shape in plain words: the Minions tickets and what
  each delivers, the repo each changes, their order and which wait on others,
  and for a feature which waves are checkpoint waves (they pause for the user
  to review and merge before later waves build on them), with why. Unmarked
  waves merge on their own.
- It states the dials as facts, with the signal and path behind each, and
  does not ask about them. A feature or linked set is large.
- Ask each of Minions' question categories the code does not settle that
  passes the worth-asking test, following the references' rules on cost and
  `Adds:` labels.

There is no stop mode. Once no product decision or `fog` entry that shapes
the plan remains open, ask the user to accept the current proposal: the
approach, the contract, the Minions tickets, their order and the checkpoint
waves. That resolved acceptance is the direction acceptance. It is not
acceptance of spec text. Drafting starts only after it, and any later change
to what it accepted comes back to this stage first.

### 5. Build-out

1. Create a `plan-architect` Agent Task with the Brief prompt. When it
   checkpoints, check the wave map against what direction accepted; a
   change to the accepted Minions tickets, order or checkpoint waves, such
   as a split to fit a size or criteria limit, goes back to Direction first.
2. Once the brief is accepted, create one `spec-drafter` ticket per spec
   with the Draft spec prompt, all at once, and a `plan-author` ticket with
   the Plan prompt.

- A unit blocked on a missing fact gets Research; one blocked on a decision
  gets a `grill-to-done` round, with options prepared first as
  `grill-to-done` requires. A gap in a brief goes to the `plan-architect` as
  an added unit, and the change to each affected drafter. Route each answer
  back through the inbox.
- Turn a dial up when new evidence matches a signal the references list, say
  so in the next progress update, and redo the checks it controls. Turn one
  down only when the user asks.
- When Direction accepts a changed wave map, send it to the `plan-architect`
  as a `decision` naming the new and retired draft IDs, then open drafters
  for the new ones. Discard late results for a retired draft ID and cancel
  its pending units.

### 6. Checks

Each spec goes through these in order, independently of the others:

1. When its drafter checkpoints `done`, create its `spec-cold-reader` ticket
   with the Cold read prompt.
2. Send the result to its drafter with the Cold read follow-up prompt.
3. Create its `spec-critic` ticket with the Spec critic prompt for pass 1,
   and send the findings to its drafter with the Fix prompt.
4. Resume the same critic for pass 2, and send the findings to its drafter
   with the Fix prompt, saying it is pass 2.

When every live spec has finished pass 2, send the `plan-author` its Update
unit, then create the `plan-reviewer` ticket with the Final review prompt.
Run the final review's fixes and checking round under Review rounds, using
the Fix, Check pass and Plan check prompts. The stage ends when every live
spec meets Coverage except sign-off.

### 7. Sign-off

Repeat steps 2 and 3 of Minions live data. When a manifest value or filing
blocker changed, send the Refresh prompt and wait for its checkpoint; a
refresh that would change spec text or part one goes through Checks first.

Present the current revision in one `Discuss/Gather Inputs` ticket. Lead with
the sign-off request in the user's words, open `plan.md` where the client
allows it, and ask them to read the `For you` part. Then give, in plain
words:

- each open DoD (Definition of Done) carve-out conflict in its own block: the
  spec line, the repo rule it waives, and that signing off tells the Minions
  builder to skip that work;
- assumptions taken from questions not asked, with their cost;
- each blocker or major finding the run declined, with the spec line, the
  reason, and that signing off leaves it out; and each finding the user
  accepted;
- the files to be attached to each Minions ticket, and filing blockers;
- a link to each spec by its full path, and that signing off accepts them as
  the text Minions builds from, while filing still shows each spec and asks
  for its own yes.

The basis is whether the outcome, the approach, the Minions tickets, their
order and the reasons are what the user wants. Do not use a structured form.
Change nothing in the plan while the ask is open; when a change is needed,
withdraw the ask first. A change to what direction accepted goes back to
Direction; other changes go through Checks; then present the new revision.

### 8. Complete

Send `closing` to every open streaming ticket and reconcile each to
`resolved`. Set the banner's Status to `signed off <date>`, then complete
under the `orchestrated-run` completion rules. The completion message opens
with `**This orchestrated run is complete.**`, then gives the plan's path,
what the Minions tickets deliver, the decisions and assumptions, and any
filing blocker.

End with one filing offer: Minions will get the listed tickets, and filing
shows each spec and the resolved branches, fields and sprint for a final yes.
Give the reply that starts it. Offer once and do not wait on it. A yes is the
user asking to file, not the filing yes: follow the plan's How to file
section. To file later, the user can ask: `File the Minions plan at
<plan-path>. Follow its How to file section.`

## Changes after completion

When the user asks to change a completed plan, before or during filing, file
nothing more. Register the run again, set `G-001` active and the banner's
Status to `draft`, and open new tickets for the owners of what changes, with
the earlier tickets on Reads; this is an exception to `orchestrated-plan`'s
one-ticket rule, because the earlier tickets are closed. Take the change
through the stages it needs and sign off again. A Minions ticket already
filed changes only through Minions, with its own consent.

## Recovery

After compaction, read the required reads in `WORKINGHINTS.md`, then rebuild
from the run files, the plan workspace and the tickets. Restore pending inbox
items and any presented ask before sending or presenting anything again. The
stage is the earliest one whose evidence is missing:

- start: the plugin folder or version is not recorded, the plan workspace or
  `ROSTER.md` is missing, or `minions-context.md` lacks a repo in play;
- discovery: the discovery ticket, or a survey it waits on, is not resolved;
- mocks: a mock the next round relies on has no `done` checkpoint;
- direction: a shaping decision or `fog` entry is open in `UNKNOWNS.md`, or
  no resolved Discuss ticket accepts the current approach, contract, Minions
  tickets, order and checkpoint waves;
- build-out: `brief.md` has no accepted wave map, or a live draft ID has no
  spec or no clean lint at its current revision;
- checks: per spec, the first of cold read, critic pass 1, critic pass 2 or
  the final review and its checking round that has not finished, or a size
  warning;
- sign-off: live data was not refreshed after the last change, or no
  resolved Discuss ticket signs off the current revision;
- complete: a streaming ticket is not resolved, the banner is not signed off,
  or the completion message has not been sent.
