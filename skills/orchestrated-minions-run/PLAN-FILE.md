# Minions plan file

This file is part of the `orchestrated-minions-run` contract. Read it before
creating a drafting, cold-read or review ticket and before presenting the
plan. It is not a skill and must not be invoked. Never put it on a subagent's
Reads. Where `PROMPTS.md` says to include a section of this file, copy that
section's text into the assignment prompt.

A Minions plan is `plan.md`, with a part for the user and a Filing part, plus
one spec file per task or feature wave, which is the text filed verbatim.
They describe the same Minions tickets and must never disagree.

## Where it lives

The orchestrator creates the plan workspace at the start of the run:

`<project>/.agent-runs/orchestrated-minions-run/<same timestamp-short-name as the run>/`

```text
minions-context.md   live Minions data and the rules subagents need
brief.md             wave map, shared contracts, one drafting brief per spec
plan.md              the banner, For you and Filing
specs/               each spec file and its checks file
files/               attachments the specs use
```

`.agent-runs/` is gitignored, and nothing here is committed. Each file has
one owner while its ticket is active: the orchestrator owns
`minions-context.md`; the `plan-architect` owns `brief.md` and `files/`;
each `spec-drafter` owns its spec file and checks file; the `plan-author`
owns `plan.md`. After the `plan-author` ticket resolves, the orchestrator
edits only the banner's Status and Filed lines.

## Minions context

`minions-context.md` holds:

- the plugin folder and version, the paths of the references subagents may
  read (never `minions-spec` or the rule), the lint script path, and when
  the live data was read;
- from `minions-spec`, in its words: the attachment rules (limits, what may
  not be attached, epic or wave placement) and how a downstream ticket in a
  linked set is held, including whether a downstream feature can be;
- for each repo in play: label, state (ingested, not ingested, or no local
  checkout), and when ingested its `repoId`, `owner/repo`, local checkout
  path, default Build from and Merge into, tracked branches, auto-merge
  policy, board, required board fields with no default, the sprint new work
  goes to, default read-only repos, whether it can dispatch, and open setup
  problems.

## Draft IDs and spec files

Draft IDs name Minions tickets before filing gives them keys: `M1`, `M2` for
tasks and features, `M2.1`, `M2.2` for a feature's waves, and `S1` for a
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

1. **Wave map.** Each draft ID in filing order with its title, repo, theme,
   size, risk, whether it is a checkpoint wave, its dependencies, and every
   acceptance criterion it owns, one line each.
2. **Shared contracts.** Each schema, signature, payload, setting name or
   status set more than one spec uses, quoted exactly as every spec must pin
   it, with the specs that use it.
3. **One drafting brief per spec.** Its scope and what it must not do; the
   acceptance criteria it owns; the shared contracts it pins; what earlier
   waves give it and what later waves take from it; the paths to open, from
   the discovery and survey tickets; the decisions, assumptions and mock
   Binding that apply; its attachments; and its Out of Scope lines.

## Revisions

Each spec's checks file records its revision, `r<n>`, raised with every
change to the spec's text or its attachments. The banner's `Revision: R<n>`
rises with every change to the `For you` part or a manifest value, not for
the Checks summary, the Revisions list, or the banner's Status and Filed
lines. A check of a spec names the spec revision it covered and holds until
that spec changes; a reader-test check holds until the `For you` part
changes.

## Checks file

Headed by the spec's draft ID and current revision, then in order: each
lint result; the DoD carve-out result and any open conflict; each
cold-reader difference and question with how the spec now settles it; each
critic pass and final-review finding with its ID, severity and disposition
(fixed and verified, declined with the reason, or accepted by the user); and
the spec revision each entry covered.

## Banner

```md
# <Plan title, in the user's words>

Status: draft | signed off <date> | partly filed <date> | filed <date>
Revision: R<n>
Request: <the user's request, in one or two sentences>
Minions plugin: <folder> (version <version>)
Run: <run folder>
Filed: <one line per draft ID, including a feature and each wave: key and Minions link> | not filed
Revisions: <one line per revision: R<n>, what changed, which findings it answers>
```

## Part one: for you

Heading `## For you`, with one `###` subsection per item below, in order.
Written for a developer who has read nothing else; the `user-response` skill
governs it. Give an example wherever a complex concept needs one.

1. **What this plan is for.** The outcome, in the user's words, then what is
   out of scope.
2. **How things stand today.** Only what the rest needs.
3. **The approach, and why.** The idea, the alternatives weighed and why each
   lost, then the decisions made and defaults accepted, each with its reason.
4. **The work Minions will do, in order.** Say what a Minions task, feature,
   wave and spec are before using the words. For each Minions ticket, by
   draft ID: a link to its spec file, what it delivers, the repo it changes,
   why it comes where it does, each behaviour it adds or changes with an
   example, what it keeps working, and what the reader will see when it
   lands. Name the checkpoint waves and why, and which tickets wait on
   others.
5. **What could go wrong.** Each risk, its cost and how it would show up.
6. **How we will know it worked.** The checks, as the reader observes them.
7. **What happens next.** Filing, what it shows and asks, then what Minions
   does with each ticket and what it will ask of the reader and when.

## Part two: filing

Heading `## Filing`, with one `###` subsection per item below, in order,
named as in bold. Engine text, complete enough that an agent in a new
conversation can file from it alone.

1. **Authority.** The spec files are the filed text; this part says how to
   file them; part one explains intent. Where they differ, the plan is
   wrong: report it and file nothing.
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
   - for each attachment: its file under `files/` and whether the user
     provided it or it was made for this plan;
   - required board fields with no default: `ask at filing`;
   - the lint flags for each spec beyond the file.
5. **Checks.** One line per spec: its revision, a link to its checks file,
   and any open DoD conflict, declined finding or finding the user
   accepted.
6. **How to file.**
   1. Locate the plugin folder that contains `skills/minions-plan/SKILL.md`:
      the one the client's skill list loads, otherwise
      `~/.cursor/plugins/local/minions/`, otherwise the most recently
      modified `~/.cursor/plugins/cache/*/minions/*/`. If its version differs
      from Minions source, say so.
   2. Check the banner says signed off at the current revision, and each
      spec is at the revision the manifest names. If not, file nothing and
      say so.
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
   7. After each create, record its key and Minions link on the Filed line.
      A draft ID with a key is never created again: continue a partly filed
      feature with its remaining waves, and on a create that returned
      nothing, follow `minions-spec`'s lost-response steps. Set Status to
      `partly filed <date>` until every Minions ticket has a key, then
      `filed <date>`.
   8. If the user asks to change the plan, file nothing more and follow
      Changes after completion in the `orchestrated-minions-run` skill.
7. **Filing blockers.** Each repo that is not ingested, cannot dispatch,
   lacks a board or has blocking setup problems, with what clears it.

## Consistency rules

- Every Minions ticket in the wave map, part one, the manifest and `specs/`
  appears in all four, one spec per wave for a feature.
- Each spec owns exactly the acceptance criteria its brief gives it, and
  pins each shared contract it uses exactly as `brief.md` quotes it.
- Each spec's Dependencies section matches its manifest entry.
- Each spec's size and risk lines match its manifest entry, and every spec in
  a feature or linked set is large.
- Every decision and accepted assumption appears in each spec it affects.
- Every behaviour a spec adds or changes appears in plain words in that
  ticket's part-one entry.
- Every accepted mock's Binding is carried into acceptance criteria of the
  specs that use it, and its attachment is self-contained.
- Every file in `files/` is listed in the manifest, and every listed file
  exists.
- Part one's checks match the specs' acceptance criteria, and its next steps
  match How to file.
- No spec or filed manifest value contains an em dash.
