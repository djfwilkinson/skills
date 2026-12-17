# Language

Canonical terms for this skills library. Each entry defines a concept. Paths are examples, not the definition.

This checkout's **project skills** are checkout-only and not published. They are not the same as a **target project's** project skills in project-alignment (that project's own agent-facing skills).

When naming, describing, or changing project concepts, use these terms.

## Contents

- [Packaging and authoring](#packaging-and-authoring)
- [Writing](#writing)
- [Orchestrated-run and project-alignment](#orchestrated-run-and-project-alignment)
- [Orchestrated planning and questioning](#orchestrated-planning-and-questioning)
- [Defect capture and defect runs](#defect-capture-and-defect-runs)
- [UX/UI review](#uxui-review)
- [Git stage and commit](#git-stage-and-commit)
- [Checkout extras](#checkout-extras)

## Packaging and authoring

### Library skill

A skill this library publishes so it can be installed on another machine. It exists as a repo copy and, after install, as a user copy.

Related:
- project skill (checkout-only, not published)

Avoid:
- calling a project skill a library skill
- listing project-skill ids in the changelog of skill ids

### Repo copy

The git-tracked source of a library skill in this repository. Example layout: `skills/<skill-id>/`.

Related:
- user copy (the installed instance of the same skill)

Avoid:
- treating the repo copy as the loader's live skill unless the user copy is a symlink to it

### User copy

The installed instance of a library skill in a user-level skills folder. Same skill id as the repo copy. May be a copied directory or a symlink to the repo copy.

Related:
- user-level skills folder (the destination directory)

Avoid:
- **local copy** / **install local copies** as the canonical name
- **personal skill** (Cursor product term) for this library's installs
- **repository copy** (that phrase is not used here; the source is a repo copy)

### Project skill

A skill that belongs to this checkout only. It is not published, not changelogged, and must not be installed into user-level skills folders. Example layout: `.cursor/skills/<skill-id>/`.

Distinct from **project skills** in project-alignment, which means a target project's agent-facing skills, not this library's checkout-only skills.

Related:
- library skill (the published kind)
- target project

Avoid:
- **workflow skill**
- treating README "Repo management" as a kind name
- installing these into user-level folders
- recording their ids in the changelog of skill ids

### Skill id

The stable identifier of a skill. Folder name, frontmatter `name`, and slash-command id are the same string: one identifier, not three. The changelog of skill ids records added, removed, and renamed **library** skill ids only.

Related:
- skill title (human heading, not the id)

Avoid:
- using `name` as a human title
- treating folder, `name`, and slash-command id as different identifiers

### Skill folder

The directory named with the skill id that contains the skill file. Extra files in that folder are allowed. Example layout in this repo: one folder with one `SKILL.md`.

### Skill file

The required markdown file in a skill folder (`SKILL.md`): YAML frontmatter plus body. Callers of referenced-only skills read this file.

### Skill title

The human heading in the skill file body (H1). Not used for loading or slash-command identity.

Avoid:
- putting the title in frontmatter `name`

### Frontmatter

The YAML header of a skill file. Write each field for the loader job. Only `name` and `description` are in context before activation.

Related:
- loader
- activation
- ticket YAML (ticket metadata; not this)

Avoid:
- calling ticket YAML or ticket metadata **frontmatter** without the ticket qualifier

### Frontmatter name

The loader field `name`. It is the skill id written for the loader, not a second identifier.

### Frontmatter description

The loader field that holds routing text in context before activation. Job depends on invocation kind. Keep descriptions that contain `:` valid YAML.

- Auto-invoked: what it does and when to load it.
- User-invoked: short menu line; no trigger keywords.
- Referenced-only: states it is not invoked; no trigger keywords.

README catalog lines are human summaries, not this field.

### Frontmatter argument-hint

Slash-menu placeholder when the skill takes extra text. Omit when it does not.

### disable-model-invocation

Frontmatter field that stops the loader from auto-invoking the skill from ambient context. Set `true` for user-invoked and referenced-only. Omit for auto-invoked.

Related:
- invocation kinds

Avoid:
- treating `metadata.invocation` as the thing that controls loading

### Invocation kinds

How a skill is allowed to start. Three kinds: user-invoked, auto-invoked, referenced-only. Follow is a usage verb, not a fourth kind.

### User-invoked

Starts only when the user explicitly invokes it. `disable-model-invocation: true`. Description is a short menu line without trigger keywords. Another skill or ticket may still **follow** it by reading the skill file.

### Auto-invoked

The loader may load it from a description match. Omit `disable-model-invocation`. Description says what it does and when to load it.

### Referenced-only

Not started as a skill. Callers read and follow the skill file. `disable-model-invocation: true`. Description states it is not invoked. The loader may still list it as a slash command; agents must not start it that way.

### Invoke, load, follow, read

Usage verbs, not kinds.

- **Invoke**: start the skill as a skill, typically via slash command.
- **Load**: the loader puts the skill in agent context (`name` and `description` first; body on activation).
- **Read** / **follow**: open the skill file and obey it without invoking it. Required for referenced-only; also used for dependencies.

Avoid:
- invoking a referenced-only skill
- treating follow as auto-invoke

### Loader

The client that discovers skill folders, puts `name` and `description` in context before activation, may show a slash menu, and may auto-invoke from `description`. This library targets more than one loader. Write fields only if every target loader parses them.

### Activation

The point at which the skill body is in context. Before that, only `name` and `description` are.

### User-level skills folder

The machine directory where user copies live. Candidates include Cursor `~/.cursor/skills`, Codex/agents `~/.agents/skills`, and Claude Code `~/.claude/skills`. Do not install into `skills-cursor`.

Related:
- user copy
- destination candidate
- Cursor default destination

Avoid:
- **personal skills directory** as this library's canonical name
- **local skills folder** as a synonym for this destination
- installing into `~/.cursor/skills-cursor`

### Local skills folder

The skill id `local-skills-folder`. The destination concept is **user-level skills folder**. Do not use this phrase as a glossary synonym for that destination.

### Changelog of skill ids

The dated list of added, removed, and renamed **library** skill ids. It exists so install can copy this library's skills and ask before deleting obsolete user copies. Project skill ids are not recorded.

Avoid:
- **retired** as a changelog verb
- recording `.cursor/skills/` ids

### Install

The overall act of getting library skills onto a machine as user copies. Manual methods are copy or symlink. Automated procedures follow `local-skills-folder`.

Related:
- copy
- symlink
- publish (checkout procedure that includes install)

Avoid:
- **install local copies** as if "local" were the kind of skill
- suggesting install of project skills
- using **install** for git commit or push steps

### Copy

Write files from each library skill folder into the destination skill folder, overwriting files in that folder only. This is an install method. Do not sync, mirror, replace, or empty the user-level skills folder.

Related:
- additive copy
- symlink (the other method; also the skip condition)

### Additive copy

Only add or overwrite this library's skill folders. Never delete, mirror, or empty the destination as a whole. Deletion is a separate, changelog-driven, user-confirmed step.

### Symlink

An install method in which the user copy is a link to the repo copy, so checkout edits are live. Skip copying when the user copy is already a symlink. If a confirmed deletion path is a symlink, remove the link only; do not follow it.

### Publish

The checkout procedure that commits the publish path set, pushes to origin, then installs library skills. Updates the changelog of skill ids before the commit when library skill ids changed. Publish includes install. It is not a synonym for copy.

Related:
- publish path set
- install

Avoid:
- using **publish** for a manual copy or symlink
- using **install** for the git commit and push steps

### Foreign skill

A folder in a user-level skills folder that this library never shipped. Leave it alone. Changelog deletions apply only to ids this library removed or renamed that are still present locally and are not current library skills.

### Client-only fields

Frontmatter keys this repo does not rely on for loading, including `metadata`, `paths`, `license`, `compatibility`, `icon`, and `color`. Do not add them unless every target loader parses them. Do not set `paths` on these user-level skills. `metadata` does not affect loading, discovery, invoke, or permission. `metadata.invocation` is unused by this repo's loading rules.

## Writing

### public-docs

Auto-invoked library skill that governs **public copy**: human-facing copy whose intended use is a repository, publication, product, or human work tracker.

Related:
- user-response (the other writing skill; different artifact class)
- human-facing copy

Avoid:
- treating it as "the strict writing skill" versus a sloppy chat skill

### user-response

Auto-invoked library skill that shapes **chat replies** and **response-only artifacts** while they are being composed. It is not a separate rewrite or audit step. Chat replies and response-only artifacts are human-facing copy, not public copy.

It also governs the user part of an orchestrated-plan plan file or an outline plan, even though the file sits in the project, grill-to-done rounds, and every return-to-user ask, including the ask text stored on a human ticket. It requires that no concept, label or term is named before it is explained.

Avoid:
- using it to restyle public copy
- using it on engine text

### Intended use

The purpose of a piece of text for its eventual reader. This, not file location, chooses the writing skill. If the result is meant to become a repository file, published page, product surface, or work-tracker item, public-docs governs it even if it started as a chat draft. If it is a chat reply or a response-only artifact, user-response governs it even if the harness wrote a file.

Avoid:
- using "it is on disk" as the test

### Human-facing copy

Text written for people outside the agent workflow. It includes public copy, chat replies, and response-only artifacts. public-docs applies to public copy, not to surrounding code, schemas, or identifiers. user-response applies to chat replies and response-only artifacts.

Related:
- public copy (the public-docs subset)
- chat reply
- response-only artifact
- copy (install method; a different concept)

Avoid:
- bare **copy** when both writing and install could be meant
- **repository copy** (collides with repo copy)
- treating chat replies or response-only artifacts as public copy

### Public copy

Human-facing copy whose intended use is a repository, publication, product, or human work tracker. Includes README and published docs, changelogs and release notes, GitHub descriptions, landing pages, marketing, help, emails, work-tracker items written for people, and product strings. Chat replies and response-only artifacts are human-facing copy, not this subset.

Avoid:
- **repository copy**
- repo copy (packaging)

### Product string

User-facing product text stored in source files. Apply public-docs to the string, not the surrounding code.

### Work-tracker item

A Jira, Linear, or GitHub work item written for people. public-docs applies. This is not an orchestrated-run ticket.

Avoid:
- applying public-docs to orchestrated-run tickets because they are "work items"

### Chat reply

User-visible text in the conversation, including final replies and progress updates. Human-facing copy governed by user-response, not public copy.

Avoid:
- treating the chat reply that reports public-docs work as public copy

### Progress update

A user-visible status message in chat, governed by the same chat-reply rules as a final reply.

### Response-only artifact

A standalone user-visible artifact created as part of a response (Canvas, temporary Markdown). Human-facing copy governed by user-response even if the harness stores it in a file. It is not public copy. **Temporary artifact** is the in-skill heading for the same concept.

Related:
- Canvas

Avoid:
- Explore Options **temporary artifacts** (prototypes and experiments)
- verification **artifact inspection**
- throwaway artifact (a file a UX review script created)

### Canvas

A Cursor response-only artifact that may need visual hierarchy that would be excessive in chat. An example of a response-only artifact, not a separate writing skill.

### Harness

The agent environment that may write a response-only artifact to disk. A disk write does not change intended use.

### Nearby copy

Existing prose in the project that is not a style rule unless the project identifies it as a convention.

### Engine text

Text written for agents, not for people outside the workflow: orchestrated-run tickets, run files, internal plans, prompts, skill files, AGENTS.md, `.cursor/rules`. Neither writing skill applies, except that the ask on a human ticket is a return-to-user ask and follows user-response.

Related:
- work-tracker item (human-facing; public-docs does apply)

Avoid:
- **engine ticket** as the canonical name for a ticket
- rewriting tickets or run files to satisfy public-docs or user-response

### AI tell

A writing pattern associated with generic model output that the writing skills require the agent to remove when that skill applies. Each writing skill owns its operational list. The lists overlap and are not identical. This document defines the concept; it is not the runtime catalog. Independent install means a user copy of one writing skill does not load this file.

Avoid:
- treating the two "Remove AI tells" sections as one list
- treating this file as the runtime catalog for installed user copies
- extracting a third library skill to share the lists

### Authority (writing)

User or project copy, tone, format, and terminology rules win where they conflict with the writing skill. Facts, exact required wording, legal obligations, and (for user-response) an explicit output format take priority over style.

## Orchestrated-run and project-alignment

### Orchestrator

The one user-facing agent that owns the process of a run: run state, the roster, ticket creation and assignment, user interaction, steering, reconciliation, next work, and goal verification. It does not execute agent tickets or rewrite worker-maintained ticket sections, and it never edits an active agent ticket; it writes that ticket's inbox instead. It may record the user response in Evidence for Discuss or Human Task. The narrow production-work exception is Human and Agent Task, which it executes and records itself.

Related:
- subagent
- orchestrator thread

Avoid:
- treating the orchestrator as the Adversarial Review reviewer
- giving the orchestrated-run skill file to a subagent
- using the Human and Agent Task exception for ordinary agent work

### Subagent

The agent that executes an agent ticket, as a persona session. It owns that ticket file while the ticket is active, works through its work units, reads but never writes the ticket inbox, and must not edit run files or create tickets. A Plan ticket's subagent also owns and writes its change plan file, and an Explore Options ticket's subagent also owns and writes the mock or concept files under `mocks/` named by its Objective.

Related:
- persona (the role it plays)
- persona session (the conversation it runs in)
- worker (adjective for ticket sections that this agent may write, not a third role)
- agent ticket
- assignment

Avoid:
- using subagent for Discuss/Gather Inputs, Human Task, or Human and Agent Task (those stay in the orchestrator thread)
- treating **worker** as a synonym that replaces this role name

### Persona

A standing role for one kind of task. It executes agent tickets of exactly one ticket type, has one work type, and has a brief copied into its assignment prompt. Each ticket gives it a level; the level never changes the brief. Examples: `researcher`, `planner`, `engineer`, `reviewer`. At most one ticket per persona and level is active at a time; parallelism comes from different personas, or one persona at different levels. Human tickets have no persona.

Related:
- level
- slot
- roster
- persona session
- work type

Avoid:
- running two tickets for one persona at one level at once, except `locator` tickets, one per survey area, which orchestrated-plan's, orchestrated-product-run's and orchestrated-minions-run's persona files allow, and `spec-drafter`, `spec-cold-reader` and `spec-critic` tickets, one per spec, which orchestrated-minions-run's persona file allows
- giving one ticket units that need different personas or levels
- defining a persona per level, such as a senior engineer persona; the level is a ticket field
- naming specific models in persona definitions, other than in its models rule

### Work type

The kind of work a persona does: `coding`, `research`, `tooling`, `review`, or `visual`. A model is scored per work type.

### Level

How capable a model runs a ticket: `junior`, `standard`, `senior`, or `principal`. Each slot at a level has an anchor that sets its target and ceiling. A ticket runs at `standard` unless `PERSONAS.md` gives it another level. A persona table lists the levels each persona may use.

Related:
- persona
- slot
- anchor
- principal

Avoid:
- **complexity** for this concept
- **tier** for this concept
- raising a level because work is `moderately complex or higher` alone

### Slot

A work type at a level, such as `coding/senior`. Personas that share a work type share its slots, and the roster, pins, and the models question choose one model per slot. A persona with a models rule gets its own slot, named for the persona, such as `locator/junior`. A slot takes the cheapest offered model within its ceiling that meets its target, or the highest-scoring one within the ceiling when none does, and goes over the ceiling only when nothing is within it. A model up to two points below the target counts as meeting it, near target, when it costs at most two-thirds of the cheapest model that meets it.

Related:
- level
- anchor
- roster
- model choices

### Anchor

The model and effort that sets a slot's bar, chosen by the user as good enough for that work at that level. The slot's target is the anchor's score for its work type, and its ceiling is a multiple of the anchor's cost per task, so both follow the anchor when benchmarks or prices change. The model database gives default anchors; the model choices replace them per slot. The anchor review names anchors that are deprecated, bridged, or not offered, and offered models clearly better for no more cost, as reasons to move an anchor.

Related:
- slot
- level
- model choices

Avoid:
- targets as a fixed percentage of the frontier, which drift when new models or benchmarks arrive
- moving an anchor without the user

### Principal

The highest level. It is never required; it is the most a run may use for its main plan, its pre-completion review, or a design review of the whole run's interface, and only when the run's size, risk, or spread calls for it. A short run whose items the user has already accepted can use `senior` or `standard` for those too. Governing skills may name their own principal situations. Each use is logged with its reason.

Avoid:
- giving principal work to escalations, module reviews, re-reviews, or fixes
- treating principal as required for the main plan or final review

### Models rule

A persona's optional `Models` entry in a persona table: `only <model>[, <model>]` considers just those models, `not <model>[, <model>]` considers every other model, and blank allows every model. A name matches the start of a model name, so it covers every effort of that model. A persona uses one form, never both. A persona with one gets its own slots. A pin or `Models` working hint overrides it.

Related:
- persona
- slot
- model database

Avoid:
- naming models in a persona's definition or brief; the models rule is the one place a persona table names them

### High-risk surface

Persisted user data or its schema, a data migration, an API or protocol with consumers outside the project, or security, authentication, or secrets handling. Local file formats, internal protocols between parts of one project, and docs are not. Work touches one when its proposing ticket, change plan, or worker names it. Touching one raises unplanned implementation, its change plan and first consequences review, and its module review to `senior`; implementation an accepted plan governs stays at `standard`.

### Escalation

Moving work to the same persona one level higher on a worker's evidence, recorded on the unit's checkpoint `Escalate` line. An implementer escalates by blocking the unit; a reviewer or critic records its findings and escalates the same scope for a stronger review. Work starts at the lowest level that fits and is never moved back down after a worker recorded that it needs more.

Avoid:
- escalating to save effort rather than on evidence
- escalating above `senior`; `principal` is only for its own situations
- escalating to a different persona

### Model database

The JSON record of raw benchmark results for each model at each measured effort level, whether or not the client offers it now, with its provider, list cost and tokens per task, the frontier those results are scored against, the cost plan, and excluded models. `scripts/model_setup.py` scores each row from it: a score per work type, shown as a percentage of the best row the client offers, and a dollar cost per task. Results are refreshed only when the user asks. The skill publishes the default model database; the machine model database at `~/.agent-runs/models.json` is copied from it when missing and is what runs use.

Related:
- level
- slot
- model choices
- models question

Avoid:
- overwriting an edited machine model database without the user
- storing scores instead of results, since scores move with the frontier
- using a model the database does not rate

### Model choices

The machine-level file `~/.agent-runs/model-choices.md` with pins, anchors, and a target. A pin is a model and effort the user chose for one slot; a run uses it when the client offers it and otherwise chooses that slot from the model database. An anchor here replaces the model database's anchor for its slot. The target is the best setup if the client's efforts could be changed, for reference only. Changed only when the user asks; `Models` working hints override it for one run.

Related:
- model database
- roster

Avoid:
- writing it without the user
- choosing from the target

### Roster

The run's record, in `ROSTER.md`, of the model chosen for each slot and the state of each persona session. The orchestrator chooses each model from the machine model choices, then the machine model database, preferring the cheapest within the slot's ceiling that meets its target, and the user confirms the roster once through the models question.

Avoid:
- treating the roster as choosing the orchestrator's own model
- choosing a model rated below the slot's target without the user, when one within its ceiling meets it

### Models question

The direct yes-or-no question at run start, "Use the machine models?", showing the model each slot would use. It is not a human ticket. `No` opens the model ask.

### Model ask

A Discuss ticket where the user states model choices for the run, recorded as `Models` working hints. It covers every slot after `No` to the models question, or one slot when nothing it can use is available.

### Fast variant

A mode or model the client marks as fast, or whose name ends in `-fast`, that trades quality for speed. No subagent starts on one unless the user explicitly asks for it; answering `Yes` to the models question is not that request. A small or cheap model that is not a fast variant is allowed.

Avoid:
- treating a low cost or low level as permission to use a fast variant

### Persona session

One subagent conversation for one persona at one level, named like `engineer/standard`, started on the model and effort chosen for its slot under Choosing a model. It is `running`, `parked` after a checkpoint return, `idle` with no active ticket and available to resume for that persona's next ticket at that level, or `closed`. Resuming a session keeps its context and model, which costs far less than starting a new one.

### Work unit

One ordered piece of an agent ticket, with its own Objective and Completion, sized like one coherent change or one research question. Its ID is scoped to the ticket, such as `T-004-AGT/W1`. Units are fixed while the ticket is active; more arrive through the inbox after passing the same gates as a new ticket. A unit carries its own goal, unknown, and Plan links. It is finished when it has a `done` checkpoint or was dropped; a `blocked` checkpoint does not finish it. Plan and Plan Review tickets have exactly one; human tickets have none.

Avoid:
- unqualified **unit**
- calling a work unit a module; a unit usually serves one run module

### Checkpoint

The worker's record that a work unit, or a separately placed fix, has ended: its outcome (`done`, `blocked`, or `failed`), snapshot, changed paths, checks, the inbox items it carries, and what it will do next. The worker then returns; the orchestrator reconciles the checkpoint, resumes the session at once, and routes the unit to review while later units proceed.

Related:
- checkpoint return
- snapshot

### Checkpoint return

A return with a new checkpoint and `execution_result: null`. The ticket stays active and its session is parked. It is not a ticket return.

### Snapshot

A git tree hash of the worktree at a checkpoint, made by the orchestrated-run snapshot script without changing the index, refs, stash, or files. Reviewers read a checkpoint through snapshots so later units do not move what they judge.

### Ticket inbox

The orchestrator-written file `inbox/<full-id>.md` for an active agent ticket: the only channel for added units, dropped units, fix requests, decisions, holds, stops, and closing after assignment. The orchestrator appends and never edits an item it has sent; the worker reads it at every step and records each item in Inbox responses. Item IDs are scoped to the inbox, such as `T-004-AGT/I-001`.

Avoid:
- editing an active ticket instead of writing its inbox

### Streaming ticket

An agent ticket whose Objective says further units will arrive through its inbox, such as an agent boundary inspection following implementation checkpoints, an Adversarial Review following module boundaries, or an implementation ticket awaiting fix requests for its units. Its session parks with an empty queue instead of completing, and completes only after a `closing` item. An inspection gets `closing` once no implementation ticket is active or ready and every part still assigned to it has a final accepted verdict; a part reassigned to human inspection is final for that agent ticket once its verdict is recorded superseded. An implementation ticket gets it once its inspection has accepted its units, with no `accepted pending check` verdict, and its batch's boundary validation has returned, or earlier when a ready ticket for the same persona cannot join it. Its work has finished, for batches and module boundaries, when every unit and placed fix has a `done` or `blocked` checkpoint.

### Fix request

An inbox item asking the worker to change work it already checkpointed, carrying the finding it answers. `blocking` means later work builds on what it changes.

### Fix placement

The worker's choice of where a fix request lands: `now`, stopping the current step at a safe point; `with-current`, carried in the current unit's checkpoint; or `after-current`, straight after the current unit with its own checkpoint. A blocking fix is always `now`.

### Grouping

The orchestrator's process of putting every ready unit for one persona and level that shares Reads or run modules onto one ticket, and adding fitting new work to that persona's active ticket at that level through its inbox, so each takes few, large tickets.

### Worker

Adjective for ticket ownership of sections: `execution_result` is worker-owned; Unknowns, Findings, Work performed, Evidence, Checkpoints, Inbox responses, Interaction log, and Blockers / follow-ups are worker-maintained. A subagent is the worker for an agent ticket. The orchestrator may record `execution_result` and the user response in Evidence for Discuss or Human Task, and is the worker for a Human and Agent Task. A Plan ticket's worker also writes the change plan file its Completion names; no other type writes a file under the run directory. Worker is not a third role.

### Agent ticket

A ticket executed by a persona session after assignment: Research, Agent Task, Explore Options, Plan, Plan Review, or Adversarial Review. The only way those tickets get done. It names its persona and level and holds one or more work units.

Related:
- human ticket
- Agent Task (one type, not the class)

Avoid:
- using **agent ticket** to mean Agent Task

### Human ticket

A ticket the orchestrator handles in its own thread because it needs the user: Discuss/Gather Inputs, Human Task, or Human and Agent Task. Every required human interaction must have one. Its orchestrator-owned presentation state distinguishes an upcoming ask from one currently presented to the user or withdrawn.

### Ticket

A bounded piece of work for a run, stored as Markdown with ticket YAML. Its full ID and filename include its globally sequenced ticket number and ticket type suffix, such as `T-001-RES`. It defines Objective, Reads, and Completion, holds work units when it is an agent ticket, and keeps the detailed result. Agent tickets are deliberately large: one persona's grouped work at one level. Follow-ups on a ticket are proposals, not a whitelist.

- **Objective**: the bounded result this ticket should produce.
- **Reads**: the list of paths the ticket worker must read.
- **Completion**: what must be true to report completed. For a Human Task, the observable result or evidence the user should return. For a Human and Agent Task, the overall end condition, not the result of one interaction.
- **Interactive reason**: why repeated branching interaction in one Human and Agent Task is materially better than the existing ticket types.
- **Exclusive scope**: see the canonical definition below.
- **Presentation**: see the canonical definition below.
- **Ticket finding**: a result recorded in Findings (research, adversarial, or implementation notes). Distinct from a UX finding.

Avoid:
- **engine ticket** as the canonical name
- calling ticket YAML **frontmatter** without the ticket qualifier

### Ticket YAML

Ticket metadata at the top of a ticket file (full id, title, type, persona, level, status, execution_result, presentation, owner, and similar). Not skill-file frontmatter.

Related:
- frontmatter (loader YAML on a skill file)
- owner
- ticket status
- execution result

### Run

One orchestrated-run instance: a coordinated body of work with shared run files, tickets, and an orchestrator. Persistent memory is run files, ticket files, ticket inboxes, change plans, and project files. Conversation context is temporary. Completing the run is a process decision of the orchestrator, not an empty ticket queue.

Avoid:
- using **run** for a ticket execution or a shell command when the process instance is meant

### Run name

The short display title shared by the ledger and the run's Cursor chat when chat renaming is available and requested. Aim for 30 characters or fewer. A resume reuses the registered name. Renaming a run changes neither its directory ID nor its run code.

### Run purpose

One or two sentences describing the intended outcome of the whole run. The orchestrator records it in `GOALS.md` and updates it when the agreed outcome changes. The ledger shows it above the selected run's asks. It does not define acceptance criteria or track progress.

### Run code

A short label such as `RUN-3F49A6C2DE` derived from the resolved run directory. It distinguishes similarly named runs in the ask index, ask pages, notifications, and chat. It is independent of the display name and archive status. It does not replace the ledger key in URLs or the ticket ID within a run.

### Run file

A run-level state document the orchestrator writes, except that an active agent ticket file is owned by its subagent. Kinds: goals, non-goals, unknowns, working hints, log, pillars, modules, roster, tickets and ticket inboxes. Ask pages, stored under the run, are derived artifacts, not run files or recovery sources; the run's ledger registration only points the device action ledger at the run. A change plan is persistent memory stored under the run and owned by its Plan ticket's active worker; it is not a run file. A mock or concept under `mocks/` is persistent memory stored under the run and owned by its Explore Options ticket's active worker; it is not a run file. Current filenames are the layout, not the concepts.

Avoid:
- treating a ticket's Unknowns or Findings as a second copy of the unknowns run file

### Ticket source definition

A contract file under `skills/orchestrated-run/ticket-sources/<source>.md`, governed by `TICKET-SOURCES.md`, that defines how work tickets are stored or projected while engine state (`ROSTER.md`, `LOG.md`, `UNKNOWNS.md`, `inbox/`, `mocks/`, `asks/`, and snapshots) stays in `.agent-runs/`. The default definition is `filesystem.md`.

### Planning depth

A confirmed run-level choice between `standard`, where Research feeds Agent Tasks directly; `smart`, where the orchestrator decides upfront per qualifying change set whether it needs a Plan ticket and whether that plan takes zero, one, or both Plan Review lenses; and `reviewed planning`, where every qualifying change set passes through a Plan and both Plan Review lenses. With the roster, it is one of the two process decisions the skill puts to the user, unless a specialization skill such as `orchestrated-product-run` confirms `smart` at start. It is asked at most once after goals become active as a direct orchestrator question, not a ticket, and is recorded as a working hint; a proposal or recommendation is not confirmed.

Related:
- smart planning depth
- reviewed planning
- research depth

Avoid:
- naming it `deep`, which is a research depth
- unqualified **depth**
- offering it twice in one run

### Smart planning depth

The planning depth (`smart`) under which the orchestrator decides upfront for each qualifying change set whether to create a Plan ticket and whether to route that plan to zero, one (`consequences` or `product`), or both Plan Review lenses, logging the choice and reason in `LOG.md`. Any change set touching a high-risk surface or proposing a user-approved large refactor must use a Plan and at least the `consequences` lens.

### Reviewed planning

The planning depth that routes a change set qualifying under the skill's planning-depth test through a Plan and two Plan Reviews before creating its implementation tickets. Other work still goes straight to Agent Task.

### Ticket type

The contract for how a ticket is executed and what it may do. The orchestrator picks the type when creating the ticket. The types and ID suffixes are Research (`RES`), Agent Task (`AGT`), Explore Options (`EXP`), Plan (`PLN`), Plan Review (`PLR`), Adversarial Review (`ADV`), Discuss/Gather Inputs (`DIS`), Human Task (`HUM`), and Human and Agent Task (`HAT`).

### Research

Ticket type that closes a knowledge gap. Depth is effort on surrounding context and hunting, not which sources are allowed.

- **triage**: choose no-investigation-required, surface, or deep; do not hunt.
- **surface**: obvious context; return the answer, continue to deep only when Objective and Completion pre-authorise it, otherwise return the partial result and request deep.
- **deep**: full picture; return the answer, unknowns, or a partial answer plus new unknowns.

Bootstrap is surface when the invocation already states the outcome, acceptance basis and useful paths; deep when discovery is needed.

Research classifies implementation work it proposes; under reviewed planning that classification determines which change sets need a change plan.

### Agent Task

Ticket type for bounded production work. Implement from Objective, Completion, and Reads. Not ready until those name what to change and what done looks like. Reads are files Research already found or an accepted change plan, not the repo.

A UX/UI review whose result is the review is this type, with the ux-ui-reviewer skill file on Reads.

### Explore Options

Ticket type for investigating alternatives without committing them to the production solution. Temporary artifacts (prototypes, experiments) are allowed if labelled temporary. Those are not response-only artifacts.

### Change set

The work one change plan governs: one classified draft on its own, or the drafts the proposing ticket named as sharing a plan. Its implementation tickets name that Plan ticket ID in `plans`. A change set may be narrower than a run module. One change plan per change set, never one per implementation ticket.

### Plan

Ticket type used only under reviewed planning to write one change plan for one change set. It classifies its choices, recording product decisions as open rather than committing them. The change plan is the only worker-written file under the run directory.

### Change plan

The persistent, agent-facing document a Plan produces at `plans/<plan-ticket-id>.md` for implementers and reviewers. It is not a run file or user-acceptance artifact. Revision preserves its path for the change set.

Related:
- plan acceptance
- planning coverage

Avoid:
- calling it an **implementation plan**, which names the alignment plan
- unqualified **plan**
- asking the user to accept one

### Plan Review

Ticket type used only under reviewed planning to attack a change plan through one of exactly two review lenses. The orchestrator does not review, reviewers do not write the plan, and Plan Review and Adversarial Review do not substitute for each other.

### Review lens

The single perspective a Plan Review ticket uses, named in its Objective. `consequences` covers whether the choices hold, what else must change, and ordering, compatibility and migration risk. `product` covers whether the plan reaches the outcomes and acceptance criteria of the goals and the canonical doc or spec sections it cites. Exactly two lenses exist for Plan Review. A plan-reviewer review of a plan file uses its own three lenses; see Plan reviewer.

### Adversarial Review

Ticket type that tries to show completed work is incorrect, incomplete, or inconsistent with the run. The orchestrator must not be the reviewer.

When the completed work is UI, the ticket may put the ux-ui-reviewer skill file on Reads. That is follow, not a change of ticket type. Producing a UX/UI review as the ticket result is an Agent Task.

### Discuss/Gather Inputs

Ticket type for information, preference, product decision, review, judgement, or acceptance from the user. Orchestrator-handled. A check a subagent can run belongs on an Agent Task, not in the ask. Review or acceptance covers only results that need user judgement; an agent boundary inspection accepts deterministically checkable parts, including product-facing ones. **Discuss** is the shorthand. Its current ask lives in Objective. An acceptance request is returned directly in chat with the result, inspection path and acceptance basis, not presented through a structured questions form.

Related:
- Human Task
- product decision

Avoid:
- using Discuss for process decisions the orchestrator owns, other than the model ask

### Human Task

Ticket type whose Objective is an external action the user must perform. Orchestrator-handled. The Objective is a complete ask the user can follow, including the procedure, commands, paths and expected result that apply. Include hints and known recovery steps only when evidence supports them and they are useful. Completion is the observable result or evidence to return. Do not record secret values on the ticket.

### Human and Agent Task

Orchestrator-handled ticket type for one bounded task that needs repeated, branching interaction between the user and orchestrator. The orchestrator may perform production or investigation work and write worker-maintained sections for this type only. Use it only when a single interactive ticket is materially better than separate existing ticket types, such as fast iterative debugging. Its preparation dependencies must complete before selection. Do not start or present another human ticket while one is active. Only agent tickets that pass the skill's explicit read-only, disjoint concurrency test may remain active or start; allow no concurrent agent ticket when uncertain. Each current ask lives in Interaction log, and the overall Completion stays unchanged across turns.

Related:
- Human Task
- orchestrator thread
- Interaction log

Avoid:
- treating it as an agent ticket
- using it for one human action, one decision, ordinary implementation, asynchronous work, or uncertainty alone
- using its Evidence as a substitute for independently required goal verification or Adversarial Review

### Ticket status

Orchestrator-owned persistence of the ticket in the run: `proposed | ready | active | blocked | resolved | cancelled`. `ready` means dependencies and inputs are available. `execution_result: completed` does not imply `status: resolved`.

Avoid:
- reading execution result `blocked` as ticket status `blocked`, or the reverse
- unqualified **status** next to git status, goal status, unknown status, or module status

### Presentation state

Orchestrator-owned ticket YAML field `presentation`: `upcoming` before an ask is shown, `presented` while the current ask awaits a response, `withdrawn` when that ask is no longer actionable, and `answered` after the user responds. Agent tickets use `null`. A withdrawn ask cannot complete the ticket. After preparation resolves, the human ticket returns to `upcoming` and must be presented again. Being unsettled is derived from other tickets, not a presentation value.

### Unsettled ask

A presented ask while any ticket in its `may_withdraw_on` is not `resolved` or `cancelled`, or cannot be read. `may_withdraw_on` is the orchestrator-owned ticket YAML field on a human ticket: a one-line inline list of full same-run agent-ticket IDs whose result could withdraw that exact ask. The ledger derives the state from current ticket statuses. The user sees a "This ask may change" notice and reply warning on the served ask page, a "May change" tag on the ask index row, and a second notification when it clears. Clearing writes nothing to the page or ticket.

Related:
- presentation state
- ledger server
- provisional answer

Avoid:
- **tentative ask** or **may change** as a presentation state
- counting `execution_result: completed` as settling a link
- treating unsettled as withdrawn

### Provisional answer

A reply to a presented Discuss or Human Task ask, accepted while that ask was unsettled. A Human and Agent Task interaction is never provisional. The ticket is marked answered and reconciled so dependents may proceed, but the reply gives no human acceptance, implementation coverage, or goal verification until `provisional cleared` is recorded, after every listed ticket is `resolved` or `cancelled` without invalidating it. A linked result that invalidates the ask supersedes it.

Related:
- unsettled ask

### Execution result

Worker-owned result of this assignment, unset until the execution ends: `completed | blocked | failed`. On Discuss/Gather Inputs, Human Task, and Human and Agent Task the orchestrator writes it. It is not the persistent ticket status.

Ticket status `blocked` is waiting (often `depends_on`). Execution `blocked` is the subagent stopping (missing input or an uncommitted product choice).

### Product decision

A choice that needs user involvement when multiple reasonable options would produce meaningfully different product, architectural, operational, compatibility, or scope outcomes. A subagent that hits one records options and a recommendation and stops short of committing it, on its ticket or under Open decisions in a change plan. The orchestrator must not commit it either.

Related:
- process decision
- Discuss/Gather Inputs

Avoid:
- defaulting uncertainty to a user interruption
- mixing this with **git commit** or with English "committing to" a decision

### Process decision

A choice that stays with the orchestrator: which ticket to create, whom to assign, whether to accept an execution result, whether a goal is verified, whether adversarial review is due, whether the run is complete, next work, review scheduling. Local implementation that follows established project patterns is process. Accepting a reviewed change plan is process. Grouping, persona choice, and moving a unit between personas are process. The roster and planning depth are the only process decisions this skill requires to be put to the user, and that exception does not extend to any other process decision.

### Goal

An intended outcome for the run. It has an outcome (what must become true), acceptance criteria (what must be true to count as complete), verification (how those are checked), and status `proposed | active | achieved | blocked | abandoned`. Stable IDs such as `G-001`. Never abandoned without Discuss.

Related:
- non-goal
- verification

### Non-goal

A stated boundary of what is outside this run, with a scope check for work that would cross it. Not required to exist.

### Unknown

Something not yet known that matters to the run. Tickets keep the discovery record. The unknowns run file is the run-level log: one entry per unknown, stable IDs such as `U-001`, status `open | assigned | resolved | abandoned`, related goal IDs and resolution-ticket IDs. A gap is an input to the orchestrator, not an automatic Research ticket.

### Working hint

Project or user guidance that should affect multiple tickets. Cross-cutting; not a pillar. New hints that need a product decision stay proposed until the user confirms.

### Pillar

A substantial area of the run, not a code package. Contains ID, name, purpose, related goals, and status.

Related:
- module (run)
- working hint (cross-cutting guidance)

### Module (run)

A grouping of related run work into a manageable part. Status `proposed | active | complete | blocked | retired`. It becomes complete only after its implementation coverage, planning coverage when reviewed planning applies, and required module review resolve. This is not a source-code module and not a UI module.

Related:
- project module (a target project's code or directory module)
- UI module (a reusable interface building block in a reviewed project)

Avoid:
- unqualified **module**
- calling this library's skill folders run modules or project modules

### Assignment

The act of giving one ready agent ticket to the session for its persona and level before work starts: confirm dependencies, check every unit for conflicts against active tickets, including parked sessions' remaining units, and other tickets in the dispatch wave, fill Reads and Work units, create the ticket inbox, set status `active` and owner, then resume the persona's idle session or start one on the model and effort chosen for it under Choosing a model. Selecting a ready Human and Agent Task permits only tickets that pass the explicit read-only, disjoint concurrency test; allow no concurrent agent ticket when uncertain.

### Reconciliation

What the orchestrator does when a ticket returns or a Human and Agent Task ends. A checkpoint return has its own shorter order: resume the session first, then log, update run files, and route review. On a ticket return: read execution result, leave worker sections as written, clear owner, set persistent status, update run files only where the wider run changed, decide next work from follow-ups as proposals, decide whether verification or review is still required. Every ticket already returned at the start of the pass is reconciled together, and persistent state is written before new dispatch. Must not re-do the ticket in the orchestrator thread.

### Boundary inspection

The acceptance inspection of one coherent batch of results produced by one or more named implementation tickets. It is a human boundary inspection or an agent boundary inspection. Each part of a covered ticket's result has exactly one current boundary inspection, so a ticket with both deterministically checkable parts and parts needing user judgement may be named by both kinds.

### Human boundary inspection

A Discuss/Gather Inputs boundary inspection through which the user inspects a result that needs their judgement. Product-facing does not by itself make a result human-inspected. Use this only when the acceptance basis is not fully deterministic, an agent check is inconclusive and no further agent check can close the gap, an unconfirmed choice meets the product-decision test, or the user asked to review the result. It groups each result with the evidence already recorded for it, asks only for judgement a subagent cannot make, and may also be the human-acceptance ticket when acceptance concerns that same batch.

Avoid:
- presenting code, tests, configuration, or docs outside the product for the user to review
- asking the user to confirm exact requested text, presence, absence, placement, or another observable that an inspector, validator, or scenario-tester can check

### Agent boundary inspection

An Agent Task boundary inspection, run by the `inspector`, that judges whether deterministically checkable parts of each covered result deliver what their goals, acceptance criteria, user request, confirmed decisions, and accepted change plan require. This includes product-facing results whose acceptance basis is exact enough to check without user judgement. It streams: each `done` implementation checkpoint gets an inspection unit while the implementer continues, judged through snapshots. It records `accepted`, `accepted pending check`, `changes needed`, or `decision needed` per covered ID, changes nothing, and does not repeat boundary validation. An `accepted pending check` verdict names the validator or scenario-tester evidence still required and gives no coverage until the inspector records `accepted`. An ID's latest non-superseded verdict is current; a current `accepted` verdict is the orchestrator's acceptance of those parts.

Related:
- boundary validation ticket (runs the goal-level checks; a separate ticket)
- Adversarial Review (tries to break completed work; a different job)

### Product-facing result

User-observable behaviour, interaction, or delivered content, including docs that are part of the product. A workflow the user runs to confirm it still behaves as expected counts only when the ticket changes how that workflow runs and the ask names the scenario and expected observation. A product-facing result is eligible for user inspection, but goes to the user only when it needs judgement rather than a deterministic acceptance check, unless the user asked to review it.

Avoid:
- treating contributor docs, canonical specs, change plans, evidence files, or other agent-facing files as product docs
- calling code or a diff a product-facing result
- treating code, contracts, or tests as product-facing because a workflow later uses them
- treating product-facing as automatically requiring human inspection

### Deterministic acceptance check

An acceptance check whose expected result follows completely from the request, confirmed decisions, or acceptance criteria and can be established reproducibly by an inspector, validator, or scenario-tester. Exact requested wording, presence or absence, placement, generated output, and an already-defined product scenario are deterministic when no unresolved meaning, tone, preference, or trade-off remains. The agent records the result as evidence; the user is not asked to repeat or accept the check.

Related:
- agent boundary inspection
- boundary validation ticket
- human boundary inspection

Avoid:
- treating a visible result as subjective only because the user can see it
- using human acceptance as a second pass over a successful deterministic acceptance check
- calling a check deterministic when reasonable people could disagree about whether the requested product outcome was met

### Boundary validation ticket

An Agent Task, run by the `validator`, that checks goal-level, repo-wide or cross-area requirements for every implementation ticket in one batch, by default one run module's, once that batch's work has finished, on a stable tree. Its Evidence records the tree it checked, and it becomes stale when a later `done` checkpoint changes a path its checks cover. It runs independently of the boundary inspections and is not folded into an implementation ticket.

### Implementation coverage

The requirement that every implementation unit or placed fix with a `done` checkpoint, and every Human and Agent Task that performed implementation, has a current `accepted` agent verdict or a resolved human boundary inspection for each part of its result, and one resolved boundary validation ticket whose Evidence meets its success conditions, before its module or the run completes.

### Plan acceptance

The orchestrator's process decision that a reviewed change plan may be implemented, recorded by setting its Plan ticket `resolved`. Not human acceptance: the user is never asked to accept a change plan. Discuss comes first when the plan or either review raises a choice meeting the product-decision test, when the plan's Approach committed such a choice, or when the orchestrator declines such a finding.

### Planning coverage

Under reviewed planning, the requirement that every current change plan is accepted with its reviews closed and governed tickets naming it, and that no work classified as needing one was implemented without it outside a logged departure.

### Inspection freeze

The Presentation record that prevents the result under a presented boundary inspection from changing. It includes changed paths from covered implementation tickets, shared dependencies that can change the result, and prepared environments that could restart, rebuild or reload. It ends when the inspection returns or is withdrawn.

### Verification

How it is established that a goal's acceptance criteria are met. Status `defined | deferred`. Ticket completion, module completion, and goal achievement are separate. **Plan-change verification** is the same idea for a planned alignment change.

Avoid:
- waiving verification because the work looks done

### Shared language

The agreed canonical vocabulary for concepts shared across a project. Terms define concepts, not current implementation. When two domains use different words for one concept, choose one term. When similar words are different concepts, keep both.

### Language document

The artifact that records shared language so agents and contributors can find it. This library uses one project-wide file (`LANGUAGE.md`). A **domain language file** is a separate file for one domain with enough distinct language to justify it; this library does not use that layout.

Avoid:
- treating `LANGUAGE.md` as the concept name
- treating AGENTS.md as the language document

### Alignment plan

The agreed list of recommended project changes, written so a later orchestrated-run can implement it without this conversation. Each change has problem, target, affected areas, benefit, change size, dependencies, and verification. **Implementation plan** describes the same document as input to a later run, not a second artifact. The alignment run writes this document and does not implement the listed changes. The user may skip the document and implement in this run instead.

Related:
- benefit
- change size

Avoid:
- treating alignment plan and implementation plan as two artifacts
- unqualified **plan** next to a commit preview
- confusing it with an orchestrated-run **change plan**, which is one change set's agent-facing plan inside a run

### Benefit

How much a proposed alignment change would improve understanding, navigation, discussion, testing, or consistency with shared language. Rated Low, Medium, or High, explained in project terms.

### Change size

How large a proposed alignment change would be to carry out. Rated Low, Medium, or High, explained in project terms. Wide terminology changes are migrations, not ordinary local refactors.

### Target project

The project being aligned. In project-alignment, "project skills" means that project's agent-facing skills, not this library's checkout-only project skill.

### Conceptual locality

The alignment property that a concept's implementation lives together rather than spread across unrelated areas.

### Project guidance

Agent-facing or contributor-facing instructions in the target project (`AGENTS.md`, `CLAUDE.md`, that project's skills, contributor docs, and similar). Prefer a pointer to the language document over duplicating terminology.

### Alignment analysis

Assessing the target project against sufficiently clear shared language for changes that improve terminology consistency, conceptual locality, organisation, navigability, understanding, documentation, discoverability of documentation and project decisions, name consistency (user-facing concepts, docs, and implementation names), and testability through meaningful interfaces. Not a generic code-quality review. This library's current alignment run treats testability as out of scope (T-005); that is run scope, not a missing concept.

### Bootstrap

The first Research ticket or tickets of a run. Inspect enough to propose goals and unknowns or reach a useful question. No implementation in bootstrap.

### Steering

A user prompt while other work is still going. Act immediately. A prompt that only asks for information already explicit in the run record gets a direct reply and no ticket, state or log change; it is not a ticket return. Change requests become added units or fix requests on the matching persona's active ticket, through its inbox, or new tickets. Do not edit an active subagent's ticket file.

### Context compaction

Recovering the run from the skill plus run files, tickets and relevant change plans after conversation compaction. Not a second planning process; those actions belong to reconciliation.

### Dispatch

Start a persona session with the persona brief, shared rules, type prompt, ticket, inbox and snapshot-script paths, and Reads, or resume the persona's idle session with only the new ticket's paths and Reads.

### Return

The subagent finishing the ticket record and setting its execution result, or the user answering a presented Discuss or Human Task. A checkpoint return is not a ticket return. A response to a withdrawn ask is not a ticket return. A user turn in an active Human and Agent Task is an interaction, not a ticket return. Distinct from returning to the user when a human ticket needs a response.

### Owner

Ticket YAML field for who currently executes an active ticket: its persona and level, such as `engineer/standard`, or `orchestrator` for a human ticket. Orchestrator-owned. Cleared on reconciliation of a ticket return, not of a checkpoint return.

### Follow-up

A proposal on a ticket for the orchestrator. Not a whitelist. Agent Tasks only when Objective, Completion, and Reads are already specified. Human and Agent Task only when its bounded work and need for repeated branching interaction are already clear. Proposed implementation work carries its classification and the surfaces it changes.

### Log

Concise run history of attempts, execution results, status, decisions, evidence pointers, unknowns, blockers, and ticket IDs. Detailed notes stay on tickets.

### Stable ID

IDs such as `G-001`, `NG-001`, `U-001`, `P-001`, `M-001`, the full ticket ID `T-001-RES`, work units such as `T-004-AGT/W1`, and inbox items such as `T-004-AGT/I-001` remain for the lifetime of the run and are not reused. A ticket's suffix records its type at creation; replacing it with another type requires a new ticket.

### Ticket number

The globally incremented numeric part of a ticket ID. Every ticket type shares one sequence, so `T-001-RES`, `T-002-DIS`, and `T-003-AGT` cannot collide. The numeric prefix, such as `T-001`, is valid shorthand for the full ticket ID within the run.

### Human involvement

The orchestrator's user-facing handling of Discuss, Human Task, and Human and Agent Task. Each type has its own return-to-user ask contract. Required environment preparation is completed before readiness. The first presentation is complete in chat and copied to an ask page. After that, later messages may give one actionable line with the ask-page and ask-index links; reminder-only text is never enough. Ordinary human involvement does not pause independent agent tickets. Human and Agent Task allows only agent tickets that pass the explicit read-only, disjoint concurrency test and never another presented human ticket.

### Return-to-user ask

The current action, decision, review or acceptance requested from the user. The orchestrator writes it in the user's words under user-response and Writing the ask in `HUMAN-ASKS.md`, rewriting worker results rather than relaying them, and every ask offers a way to get more detail before answering. Every ask stands alone for a reader who has only that ask: it opens with one sentence naming what is being decided and what the thing now does for the user, then gives the detail. An artifact that exists only for agents is not put to the user for acceptance, and neither are code, tests, configuration, or docs outside the product. A Human Task includes the applicable procedure, commands, URLs, paths, expected result and evidence to return. Discuss includes the question, essential context, options and expected reply. Acceptance includes the exact result or path, inspection method, acceptance basis and request to accept or describe changes. Human and Agent Task uses only its latest Interaction log ask. Include evidence-backed hints and known recovery steps only when they apply. Every first presentation includes the ticket path, has a derived ask page, and never includes secret values.

### Prepared human environment

The files, artifacts, pages, previews, services and state needed for a return-to-user ask. Bounded preparation is an agent-ticket dependency completed before the human ticket becomes ready; an existing implementation or validation ticket may own it when its Objective and Completion already require that preparation and its Evidence confirms it. Its Completion leaves the resource available after return; its Evidence records the resource, persistent process or session where relevant, expected state, and any known expiry or restart procedure. At presentation, the orchestrator may only open the resource or perform a non-mutating liveness check. An active Human and Agent Task may manage its own environment within Objective. Ask pages are derived artifacts under the run, not a prepared human environment.

### Presented human ticket

A human ticket with `presentation: presented`. Its ask source, ask page and current environment are recorded in Presentation. Only a presented ticket can be described as waiting for the user. After a complete first presentation, later messages may use one actionable line plus the ticket path, ask-page link and ask-index link. Reminder-only text is invalid. If its environment becomes unusable, the ask is withdrawn and cannot complete the ticket; after preparation, it becomes upcoming and is presented again.

### Human acceptance

The user's explicit confirmation that a result meets its stated acceptance basis. The orchestrator presents the exact result or its path directly in chat and waits for the user to accept it or request changes. It is not a structured questions-form interaction.

### Presentation

Orchestrator-owned human-ticket section that points to the current ask source and ask page and records prepared-environment evidence, non-mutating liveness and client-link checks, presentation and withdrawal times, inspection freeze when applicable, and re-presentation. It is persistent state for compaction recovery, not a worker-maintained result section or the ticket YAML `presentation` field.

### Ask page

An orchestrator-written, self-contained HTML copy of one current return-to-user ask under the run's `asks/` directory. It is instantiated from the bundled detail template and updated through its single structured data object. A page the ledger serves polls for its unsettled checks; a file or copy is not live and shows the snapshot from when its data was written. It is a derived artifact, not a run file, and comes from Objective or the latest Interaction log entry plus Presentation. The ticket remains authoritative. First presentation still happens completely in chat. An ask page is not a prepared human environment and never contains secret values.

### Ask index

The device-level action ledger page shared by every orchestrated run on the machine. The bundled ledger script copies it from the index template into the action ledger directory when it is missing or its `ledger-version` is older, and serves it from a local ledger server. It polls the ledger server, which derives each registered run's asks from its ticket YAML and ask pages. All runs is the default inbox. A run folder filters the inbox without moving files. Folders sort by last ticket update and asks by presentation time, newest first by default. The reading pane links the ticket, ask page and review resources. Copy to chat prepares a reply for the original conversation without submitting it. With browser notifications enabled, the index sends a notification for each new presented ask found in the background and one more when an unsettled ask clears. A presented row whose ask is unsettled carries a "May change" tag and a check count. Each live row names the requested action and why it exists. The index is a derived artifact, not a run file, presentation state or a source for compaction recovery. Withdrawn, answered and upcoming asks are not live rows; upcoming involvement appears separately without presenting its ask, while withdrawn and answered asks remain available under Previous asks.

Completed runs and runs explicitly stopped as superseded move to Archived
runs. Their registrations, tickets and ask pages remain available for
reference; archiving removes them only from the active list.

### Stop and archive this run

An explicit decision to end one run as superseded. Record the confirmation
as a separate Discuss decision to abandon unfinished goals and cancel
remaining work. Withdraw outstanding asks without answering them. Stopping
preserves prior results and does not claim delivery. Archiving alone does
not authorise abandonment.

### Stale run

An unarchived run whose last ticket update was more than six days ago. Before the first ticket, the ledger uses the modification time of `GOALS.md` if known. The run stays under Active runs in the Stale folder. Its asks remain presented but do not appear in All runs, the Dock badge or alerts. The run row shows its pending ask count when nonzero. Selecting the run shows its asks immediately. A new ticket update returns the run to the main list.

### Ledger registration

One run's JSON file in the action ledger directory, named from the project and run folder names and pointing at the run directory. The ledger script's `register` command writes it when the run starts or resumes and clears any archived marker. Its `complete` command marks it archived when the run completes. It holds no ask state; the ledger server reads that from the run's tickets and ask pages.

Avoid:
- **ledger file** or **ledger record** for per-ask state the orchestrator maintains; that copy no longer exists

### Ledger server

The local web server the bundled ledger script starts in the background to serve the ask index, the asks it derives for each registered run, and that run's ask pages and tickets. It listens on the loopback address only, keeps the port it last used, and moves to another free port in its range when that port is taken by another program. It derives each presented ask's open links from `may_withdraw_on`. Starting or completing through the ledger replaces an older server version and stops rather than continuing when that replacement fails. It keeps a registration whose run directory is gone, marks its files unavailable, and marks a run as looking complete when every goal is achieved or abandoned and no ask is open. For such a run only, the index offers the user a button that asks the server to archive its registration while preserving served links.

Avoid:
- treating the ledger server as a prepared human environment

### Ask template

One of the HTML skeletons stored under the orchestrated-run skill's `templates/` directory. The detail template keeps mutable presentation data in one `ORCHESTRATOR DATA` object and keeps layout and rendering code stable; run pages are copies populated from authoritative tickets and Presentation, not references to the library files. The index template holds no run data and is copied to each device as the ask index; raising its `ledger-version` makes the ledger script replace older copies. Raising the detail template's `templateVersion` makes the orchestrator rebuild older run pages on their next update.

Avoid:
- **reports folder** or **reviews folder** for `asks/`
- using the ask index instead of a complete first presentation
- **waiting for user review(s)** or another reminder-only line, even with an index link

### Interaction log

Worker-maintained ticket section that records each agent action, user result, branch taken, next ask, and paths changed during a Human and Agent Task.

### Interactive reason

Orchestrator-owned ticket section required for Human and Agent Task. Explains why repeated branching interaction in one ticket is materially better than separate existing ticket types.

### Exclusive scope

Orchestrator-owned ticket section required for Human and Agent Task. Names directories or modules in which interaction may branch, external state, prepared human environment and decisions it may affect. Only agent tickets whose Objective and Completion prohibit mutation, whose Reads are disjoint, and whose decisions do not overlap may run concurrently. On expansion, the orchestrator waits for newly conflicting work and checks concurrent returns for invalidated Interaction log evidence. Allow no concurrency when uncertain.

### Closed ticket

For chat progress updates, a ticket whose ticket status has just become `resolved` or `cancelled`. A resolved summary gives the ticket ID and user-visible result. A cancelled summary says it was cancelled and gives the concise user-relevant reason without implying an execution result. Detailed ticket sections stay off chat.

### Orchestrator thread

The conversation where the orchestrator works. Must not execute agent-ticket work or invent verification evidence there. Human and Agent Task is the narrow exception for bounded orchestrator work.

## Orchestrated planning and questioning

### Orchestrated plan

User-invoked library skill that runs one orchestrated run whose deliverable is a plan file the user has accepted twice. It surveys sources in parallel, settles questions with grill-to-done, drafts and adversarially reviews the plan, publishes it, and ends by giving the command that implements it. It does not implement the plan.

Related:
- plan file
- survey
- first pass
- grill-to-done

Avoid:
- calling its plan file a change plan
- creating Plan or Plan Review tickets for it

### Plan file

The one Markdown file orchestrated-plan produces, with a banner, a part for the user and a part for agents that describe the same plan step for step. Not a change plan: a change plan is agent-facing, owned by a Plan ticket and reviewed by Plan Review under reviewed planning, and the user never accepts it.

Related:
- plan workspace
- user part
- agent part

Avoid:
- change plan
- asking the user to accept the agent part

### Plan workspace

The folder under `<project>/.agent-runs/` where a planning run's plan-drafting tickets write, and only there: `orchestrated-plan/<timestamp-short-name>/` holding `first-pass.md`, `plan.md` and `files/`, or `orchestrated-minions-run/<timestamp-short-name>/` holding an outline plan and a Minions plan. It sits outside the run folder because an Agent Task may write project files but not run files, and only a Plan ticket may add other files under the run folder.

### User part

The `For you` part of a plan file or an outline plan. It explains the plan in the order a newcomer can follow, with the reason for each step. The user-response skill governs it, even though the file is stored in the project; public-docs does not apply to it.

### Agent part

The `For agents` part of a plan file. Engine text that an implementing run follows as its specification. Neither writing skill applies.

### Survey

Research that sweeps one named source for locations that may be relevant to a stated topic, and lists them without interpreting them. Run by a `locator`, one ticket per survey area (a source, or one part of a large source), several at once, each at surface depth. It is wide and thorough, not deep.

Related:
- locator
- research depth (a survey is a surface sweep)

Avoid:
- calling it research without the qualifier when the sweep-and-list work is meant
- asking a survey to explain what it finds

### Locator

Persona in orchestrated-run's persona file for Research survey units, always at `junior`, research work. It runs in parallel with itself at one level, one ticket and one roster session entry per survey area, as orchestrated-plan's, orchestrated-product-run's and orchestrated-minions-run's persona files allow. The spec drafter, spec cold reader and spec critic, one per spec, are the only other personas with that exception.

### Planning brief

The researcher's synthesis result after tying the surveys together: what the request touches, how it works today, conventions, candidate approaches, a decision tree with options and recommendations, facts settled and unknowns. The input to questioning and to the first pass.

### First pass

The short draft of the broad ideas, `first-pass.md`, written quickly by the plan-author, given a first-pass review, and put to the user for the first acceptance before any full plan exists. Not a lower-quality plan: a direction.

### Plan author

Persona, defined in orchestrated-plan's persona file, that drafts and amends a plan file, an outline plan or a Minions plan, an Agent Task of coding work at `senior` or `principal`. Blocks and names a gap rather than guessing.

### Plan reviewer

Persona, defined in orchestrated-plan's persona file, that adversarially reviews a first pass or full plan. Its rounds are the planning run's Adversarial Review, replacing the base module-boundary and pre-completion reviews, and it and the plan author are not implementation tickets. A full review has three lenses: correctness, coverage and followability, and reader test. In an orchestrated Minions run it gives the outline plan a full review, then gives the Minions plan one final review of the whole set, and a `senior` plan reviewer checks the fixes after each.

### Reader test

The review lens that reads only the user part, as the user, and finds terms, labels or IDs named before they are explained, steps with no reason, and claims the reader could not check.

### Grill-to-done

User-invoked library skill that questions the user in grouped rounds until a plan or design is settled. A variation on the grilling skill in Matt Pocock's library that adds where-we-are, a finish line, unblocking, grouping and quick-pick defaults.

Related:
- design tree
- round
- finish line

### Design tree

The decisions of a thing being settled, with each decision's dependents under it. Each node is `settled`, `ready`, `waiting`, `fog`, `blocked` or `parked`. In an orchestrated run a node is an entry in `UNKNOWNS.md`.

### Fog

A node state (`fog`) in a `grill-to-done` design tree and `UNKNOWNS.md` for an unknown unknown or open area where a risk, interaction, or dependency is visible, but concrete options cannot be framed until an earlier decision, Research lookup, or Explore Options mock clears what is possible. Once unblocked and prepared with options, it graduates to `ready`.

### Round

One batch of questions asked together: every `ready` question that passes the worth-asking test, grouped by topic, optionally headed by a wholesale product proposal. A `detail <item>` reply expands an item's evidence and knock-on trace and re-presents the remaining open items of the same round without counting as a new round. In an orchestrated run it is one Discuss/Gather Inputs ticket.

Avoid:
- unqualified **round** when review rounds are meant

### Finish line

What a grill-to-done session must produce, stated at the start, and against which the session decides it is done.

### Worth-asking test

A question is asked only if a different answer would change what gets built, decided or written. Otherwise the recommended default is taken and listed as an assumption.

### Orchestrated product run

User-invoked library skill (`orchestrated-product-run`) that runs one orchestrated run with the user as Product Owner. It discovers the problem space and adjacent spaces, tracks known unknowns and `fog`, builds run-local wireframes or production-styled mocks under `<run-dir>/mocks/`, presents wholesale product proposals with cross-space knock-ons and separated optional extras, builds the simplest non-hacky solution under `smart` planning depth, and accepts delivered results on agent evidence without user approval (or stops after shaping tickets when requested). On completion it makes the defect-run offer.

### Full delivery

The default scope of an orchestrated product run, in force unless `Stop mode: shape and ticket only` is recorded. The run completes once every result is delivered. A result is **delivered** when agent evidence satisfies its implementation coverage, any required automated product check, and required Adversarial Review. User testing is not part of delivery; it follows completion through the defect-run offer.

Related:
- shape and ticket only
- defect-run offer
- human boundary inspection

Avoid:
- treating delivered as accepted by the user
- holding completion for user testing
- unqualified **delivery** for a deployment or release

### Shape and ticket only

The run scope, recorded as `Stop mode: shape and ticket only`, under which an orchestrated product run completes once the proposal is accepted and the shaped tickets are written to the ticket source. Nothing is built, so it makes no defect-run offer.

### Defect-run offer

The one offer, at the end of a full-delivery product run's completion message, to start an orchestrated defect run on what was delivered. It is not waited on; the run is already complete. Accepting it invokes `orchestrated-defect-run`, which captures into a new list, then groups and fixes the defects. It covers defects in delivered work; new product work is a new product run.

Avoid:
- **debug run** for the orchestrated defect run
- treating the offer as a human ticket or an acceptance ask

### Product partner

Persona in `orchestrated-run`'s persona file (`Research`, `research`, `standard` or `senior`) that maps the problem space and adjacent product areas, separates settled facts, known unknowns, cross-space knock-on effects, optional extras, and `fog`, and drafts minimal-complete wholesale product proposals and acceptance criteria.

### Designer

Persona in `orchestrated-run`'s persona file (`Explore Options`, `visual`, `standard` or `senior`) that creates user flows, information hierarchy, interaction states, and fast wireframe or concept HTML mocks under `<run-dir>/mocks/`, working within the project's existing UI setup.

### Prototyper

Persona in `orchestrated-run`'s persona file (`Explore Options`, `coding`, `standard` or `senior`) that builds interactive HTML/CSS/JS prototypes and production-styled sign-off mocks under `<run-dir>/mocks/` using the project's real production CSS, tokens, and markup.

### Wholesale product proposal

The recommended minimal-complete product package presented at the top of a `Discuss/Gather Inputs` round in `orchestrated-product-run` (and supported in `grill-to-done`): what the change does for the user, which mock it uses (with its `Binding` versus `Context only` boundary), where it knocks on other product areas, and what it assumes, with optional extras separated out so the user can accept the baseline wholesale (`accept`) or override specific items.

### Mock contract

The explicit boundary declared on every mock under `<run-dir>/mocks/` and recorded in `GOALS.md` or `WORKINGHINTS.md` when accepted: `Fidelity` (`wireframe` or `sign-off`), `Binding` (the exact flow, states, copy, or visual rules the mock obliges), `Context only` (surrounding page chrome, sample data, or adjacent features shown only for context that must not be built or tested against), and `Overrides` (any adjustments from user acceptance).

### Orchestrated Minions run

User-invoked library skill (`orchestrated-minions-run`) that runs one orchestrated run to plan work for the Minions pipeline, in two halves. First it plans the work as an ordinary engineering plan: discovery, mocks and proposal rounds settle the build edge and the direction, with the rest of the request on a later list, and a reviewed outline plan, which the user accepts or the direction acceptance stands for when nothing changed, sets out the steps, meeting only Minions' planning constraints. Then a plan architect converts the outline into Minions tickets and one drafting brief per spec, spec drafters write the specs in parallel, and each spec gets Minions' lint, a DoD carve-out check and a cold read, plus one spec critic pass when it is high risk or the drafter's self-check otherwise, before one final plan-reviewer review of the whole set. The user then answers one filing question listing the tickets and waves in order with their branches and auto-merge settings, plus only what needs them, and its yes files the specs as written without showing each one. It replaces `minions-plan`'s planning process but not its requirements, which it reads from the installed plugin at run time.

Related:
- outline plan
- Minions plan
- Minions references
- direction acceptance
- outline acceptance
- filing question

Avoid:
- running `minions-plan` after it, which plans the same work again
- filing a Minions plan's specs without `verbatimSpec`, which lets the Minions Planner rewrite them

### Minions plan

The plan file an orchestrated Minions run produces by converting its accepted outline plan, with a banner and a `Filing` part holding the manifest and how to file, and no part for the user, plus one spec file per task or feature wave under `specs/` in its workspace, `<project>/.agent-runs/orchestrated-minions-run/<timestamp-short-name>/`. The spec files are the text filed verbatim. It is not published to the project, because Jira holds the filed text.

Related:
- manifest
- draft ID
- plan revision
- plan file (orchestrated-plan's two-part plan, a different layout)

### Direction acceptance

The user's acceptance, in an orchestrated Minions run, of the build edge and the later list, the approach, the contract that changes, and the steps and their order, before the outline plan is written. It is not acceptance of spec text. When the reviewed outline changes nothing it covers, it also stands as the outline acceptance.

### Outline plan

The `outline.md` an orchestrated Minions run writes after direction acceptance, in the layout of orchestrated-plan's plan file, with one-line acceptance criteria, a test approach, a For the spec line of cases and assertions, and Definition of Done items for each step, a What this adds to the direction section, and a Minions constraints section in place of the implementing-run section. It names no Minions shape: no task, feature, wave, spec or dial. The Minions plan converts it.

### Outline acceptance

The acceptance, in an orchestrated Minions run, of the reviewed outline plan. When the outline changes nothing the direction acceptance covers and nothing is pending the user, the direction acceptance is the outline acceptance and no ask is made. Otherwise the user accepts a short ask about the differences only. Conversion into Minions specs starts only after it, and a later change to the approach, a step's behaviour or the order comes back to it.

### Planning constraints

The section of an orchestrated Minions run's `minions-context.md` listing what the outline plan must meet so that conversion is translation rather than replanning: one repo per step, each step merging on its own, testable acceptance criteria, Minions' high-risk signals and what each requires, each repo's hard caps and Minions' spec size limits, each repo's Definition of Done items, and the attachment rules. It opens with the step budget, and never includes the size and risk dials.

### Build edge

Where an orchestrated Minions run's work stops: the smallest piece that gives a working, tested, useful result for the user's outcome, without hacks and with nothing no test exercises, plus a real caller when the repo forbids code with no caller. The user sets it at the start of Direction from two or three nested options. The run still understands widely; only what it builds stays narrow.

Related:
- later list
- step budget

Avoid:
- treating examples in a request as deliverables before the user puts them inside the edge
- framing a narrower edge as cutting scope creep; frame it as a trade-off in scope and engineering uncertainty the user controls

### Later list

The parts of a request, and the worthwhile extras, that sit outside an orchestrated Minions run's build edge: `E1`, `E2`, each marked asked for or extra, with what it would deliver, what it would add now and what would bring it back. It replaces orchestrated-product-run's optional extras in that run, keeps their `+E<n>` replies, and is recorded in `NONGOALS.md` and listed at completion. Definition of Done items and the criteria a high-risk signal requires never go on it.

### Step budget

The size limit on each step of an orchestrated Minions run's outline plan: one behaviour, aiming for three to six acceptance criteria, with seven or eight needing a reason it is not two steps and more than eight a split or a recorded reason, a closed list of about five non-test files in one module, nothing speculative, and a floor of a step that still lands and is tested on its own. It is this run's own rule, kept small for literal builder agents, and sits beneath any repo cap.

### Spec budget

The step budget applied to one Minions spec, plus an Implementation outline of five steps or fewer and a target of about 12,000 characters, with 15,000 a reason to split. The `Size:` dial stays as Minions sets it; the spec budget is the limit a drafter writes to.

### Filing question

The one ask at the end of an orchestrated Minions run: the Minions tickets and waves it will file, in order, with their repos, branches, auto-merge settings, fields and attachments, one path to the specs, and only the items that need the user, such as an open DoD carve-out conflict, a pending major finding or a required field with no default. Its yes is consent to file every listed ticket with its spec as written, so filing does not show each spec and the run files at once. It never asks about the edge, the direction or the outline again.

Avoid:
- asking the user to read the Minions plan or the specs to answer it

### Draft ID

A Minions plan's name for a ticket before filing gives it a key: `M1` for a task or feature, `M2.1` for a feature's wave, `L1` for a linked set. Never reused and never in spec text.

### Plan revision

A Minions plan's `R<n>`, raised on every change to a manifest value, but not for check records, the revision list, or the banner's Status, Approved and Filed lines. Each spec has its own revision, `r<n>`, raised when its text or attachments change; a check of a spec holds until that spec changes. The filing yes names the plan revision, which lists each spec's revision.

### Drafting brief

One spec's section of a Minions plan's `brief.md`, written by the plan architect from the accepted outline plan: its scope, the acceptance criteria it owns, the shared contracts it pins, the closed list of files it changes, the paths to open, the decisions that apply, a do-not-change list and its Out of Scope lines, so its spec drafter can write it without the other specs.

### Plan architect

Persona, defined in orchestrated-minions-run's persona file (`plan-architect`, Agent Task, coding work at `senior` or `principal`), that turns the accepted outline plan into `brief.md`: the Minions shape, the map of outline steps to Minions tickets, the contracts the specs share, the answers to Minions' question categories and one drafting brief per spec. It keeps the outline's approach, behaviour and order, and writes no spec.

### Spec drafter

Persona, defined in orchestrated-minions-run's persona file (`spec-drafter`, Agent Task, coding work at `standard` or `senior`), that writes one Minions spec from its drafting brief and applies that spec's cold read and review findings. One ticket and session per spec, several at once.

### Filing blocker

A reason recorded in a Minions plan that a Minions ticket cannot be filed yet: its repo is not ingested, cannot dispatch, has no board, or has blocking setup problems. Planning continues; filing skips that ticket until it clears.

### Checkpoint wave

A feature wave filed with `waveAutoMerge` false, so Minions pauses for the user to review and merge it before later waves build on it.

Avoid:
- bare **checkpoint** for it, which means a unit checkpoint in an orchestrated run

### Manifest

The section of a Minions plan's `Filing` part with one entry per Minions ticket by draft ID: its kind (task, or feature with one sub-entry per wave), spec file, repo, Build from and Merge into, auto-merge, dependencies, size and risk dials, board fields, sprint and attachments, as planning read them from Minions. Filing re-resolves live values; the manifest does not replace the user's filing yes.

### Minions references

The files of the installed Minions plugin that an orchestrated Minions run reads for what Minions requires: `minions-plan`'s skill file and the references, scripts and agent files it names, `minions-spec`'s skill file, and the plugin's Minions rule. They win on what the specs, shape, checks and filing must satisfy; the run's own skill wins on how it gets there.

### Spec cold reader

Persona, defined in orchestrated-minions-run's persona file (`spec-cold-reader`, Research, coding work at `standard` or `senior`), that reads one Minions spec with only that spec, its attachments and its repository, and reports the files it would change, the test it would write per acceptance criterion, and the questions it would have to ask. Its brief is the Minions cold-reader agent body, read at assignment. One ticket and fresh session per spec, several at once.

### Spec critic

Persona, defined in orchestrated-minions-run's persona file (`spec-critic`, Adversarial Review, review work at `standard` or `senior`), that attacks one high-risk Minions spec in the Minions critic's full mode, with only that spec, its repository and its repo rules. Its brief is the Minions critic agent body, read at assignment. One ticket and one pass per high-risk spec, never shared with another spec; the final review checks its fixes. A spec that is not high risk gets its drafter's self-check of the narrow mode's categories instead.

## Defect capture and defect runs

### Defect list

A dated folder of defect tickets and their copied evidence under
`.agent-runs/defect-lists/`. It is the durable source used by defect capture
and an orchestrated defect run.

Related:
- defect ticket
- orchestrated defect run

Avoid:
- **defect run folder**, because the list persists independently of an
  orchestrated run
- treating the orchestrated-run `tickets/` directory as the defect list

### Defect ticket

One captured defect report and its defect-level lifecycle record, stored as
`D-<number>.md` in a defect list. Its Report preserves the supplied prompt
verbatim in Captured context and carries a lightly rewritten, user-facing
version in Summary for later defect-related asks. It also keeps copied evidence,
triage, resolution, review outcomes, and orchestrated-run links. Its stable
`D-` ID is not an orchestrated-run ticket ID.

Related:
- ticket (the bounded work item inside an orchestrated run)
- work-tracker item (an external human work item)

Avoid:
- merging its status with orchestrated-run ticket status
- letting an orchestrated-run subagent edit it directly
- calling an orchestrated-run ticket a defect ticket merely because it handles
  a defect

### Defect capture

The user-invoked process that creates or resumes a defect list and dispatches
one background ticket writer per submitted defect. Capture records the report;
it does not triage the code, decide duplicates, or implement a fix.

Related:
- capture state
- defect ticket

Avoid:
- calling it an orchestrated run
- waiting for one independent ticket writer before accepting the next defect

### Capture state

Whether a defect ticket's initial report is `drafting`, `ready`, or `failed`.
Separate from defect status. Only a ready capture is eligible for triage.

### Capture owner

The persistent assignment identifier of the capture writer that currently owns
a defect ticket. `null` means the file is free. A non-null capture owner
survives compaction and prevents another capture writer or the defect-run
orchestrator from editing the source file.

### Defect outcome authority

The marker at the start of a defect ticket's Expected behavior:
`user-stated | defect-implied | unknown`.

`user-stated` means the user directly gave the required result.
`defect-implied` means the report unambiguously gives the minimum corrected
state, such as "missing icon" meaning an icon should be present. Both are
confirmed run requirements. Prefer `defect-implied` when the report describes
an observable as missing, absent, broken, incorrect, or unexpectedly different;
an unspecified implementation detail does not make the outcome unknown.
Confirmed outcomes in Additional context have the same authority while the
original Report remains unchanged. `unknown` means Research or, only when
project evidence cannot settle it, Discuss must establish the outcome.

Avoid:
- asking whether to implement a user-stated or defect-implied outcome
- treating an unspecified implementation detail as an unknown outcome
- treating UX involvement alone as a product decision

### Orchestrated defect run

A user-invoked specialization that starts one orchestrated run for a defect
list and adds defect-specific triage, implementation, automated product check,
source reconciliation, and user-review rules. It uses the same orchestrator
thread and does not create a nested orchestrator.

It captures by default. With no list identified, it captures into a new list,
or asks the startup choice when open defects exist. Defects the user describes
during the run go through capture.

### Open defect

A defect with `capture_state: ready` whose defect status is not `done`.

### Startup choice

The direct question an orchestrated defect run asks before its run starts, when
no list is identified and some list has open defects: work on them now,
capture more into that list first, or capture into a new list. Not a human
ticket.

Related:
- orchestrated-run
- defect list
- automated product check

Avoid:
- treating it as a replacement for orchestrated-run
- copying defect tickets into the orchestrated-run ticket directory

### Defect status

The defect-level projection recorded on a defect ticket:
`backlog | triaged | in progress | blocked | awaiting automated review |
automated reviewing | awaiting user review | surfaced for user review | done |
failed review`.

It summarizes the current defect outcome across the orchestrated-run tickets
handling it. It is separate from ticket status, presentation state, execution
result, goal status, and module status. `blocked` is a reversible detour.
`failed review` remains visible while being scheduled like backlog.

Avoid:
- using `in progress` as an alias for orchestrated-run ticket `active`
- using `done` as an alias for execution result `completed`, ticket status
  `resolved`, goal status `achieved`, or module status `complete`
- describing `awaiting user review` as a presented ask; only `surfaced for user
  review` maps to presentation state `presented`

### Automated product check

A defect-run Agent Task that exercises the actual product or prepared artifact
against the captured user-visible scenario after implementation. Its outcome
is `passed`, `failed`, or `inconclusive`. `inconclusive` means the scenario
could not be created or observed safely and the exact gap must be surfaced in
user review. In an orchestrated product run, an `inconclusive` gap is
accepted and reported at completion instead.

It does not replace boundary validation, Plan Review, Adversarial Review, or
human acceptance. It is check-producing work, not an implementation ticket,
and does not itself need implementation coverage.

Related:
- boundary validation ticket
- Adversarial Review
- product-check outcome

Avoid:
- calling code inspection alone an automated product check
- treating `inconclusive` as passed
- creating unsafe data merely to force a result

### Product-check outcome

The result recorded in an automated product check's Evidence:

- `passed`: the scenario ran and produced the expected observable result;
- `failed`: the scenario ran and showed the result was absent or incorrect;
- `inconclusive`: the scenario could not safely establish the result.

This is not execution result. A completed Agent Task may have an inconclusive
product-check outcome when its Completion explicitly allows and defines that
fallback.

### Defect resolution

The supported disposition recorded when a defect reaches `done`:
`fixed | duplicate | not-a-defect | cannot-reproduce | wont-fix`.

Fixed requires implementation coverage and either deterministic agent
acceptance or user acceptance. A duplicate stays
triaged until its canonical defect is done and canonical verification
explicitly covers the duplicate's reported scenario. Other non-fix resolutions
require evidence and use Discuss when they meet the normal product-decision
test. `wont-fix` is a product decision unless the user already made it.

### Failed review cycle

The new triage and remediation cycle created when an automated check proves the
result is incorrect, automated validation finds a material issue, or the user
requests changes. The defect retains `failed review`, increments its cycle,
and gets new orchestrated-run tickets after every in-flight check for the prior
cycle returns. Earlier ticket evidence remains unchanged; upcoming or presented
inspection follows the normal invalidation lifecycle rather than being falsely
closed.

## UX/UI review

These terms describe a review of a **target project's** implemented interface. This library has no UI of its own.

### UX/UI review

A review of an implemented interface as a user completing a task. Reports concrete usability, consistency, accessibility, and maintainability problems. Does not redesign the product, invent features, or propose large refactors.

Avoid:
- treating taste, animation, or inconsequential optical nits as the review's job
- skipping obvious inconsistency with the project's system or siblings as polish

### Review area

The named screen, flow, or area under review. Nearby flow only when it affects the same user task. Default is the named ticket, diff, or argument, not a whole-product audit, unless the caller asks for one. Optional extra text on the skill. This sense of **scope** is **review scope**.

Avoid:
- inventing an unbounded product-wide redesign
- unqualified **scope** next to commit set, publish path set, or language scope

### Ticket contract

When the ux-ui-reviewer skill file is on an orchestrated-run ticket's Reads, following it is the inspection contract for that review. Still user-invoked; follow is not a fourth invocation kind. The ticket that produces a UX/UI review as its result is an Agent Task. Adversarial Review of completed UI work may also put this skill on Reads; the ticket type stays Adversarial Review.

### Consistency (UX)

The interface uses the project's system and siblings the same way for the same problem: spacing rhythm, density, alignment, control type and placement, component and variant reuse, typography, colour, and interaction. Obvious inconsistency is in scope. Taste and inconsequential optical nits are not.

Related:
- visual polish (out of scope when there is no consistency or user-task problem)
- review sections: interaction consistency, module consistency, layout consistency, visual consistency

Avoid:
- treating missing padding as the only consistency failure
- using a broken sibling as the definition of correct

### Component library

The reviewed app's native UI library (props, variants, slots, layout utilities, configuration, theming). Not a library skill.

Related:
- design system
- theme
- authority order (UX)

Avoid:
- unqualified **library**

### Design system

The reviewed project's established UI rules and patterns (guidelines, components, tokens, layout). A reference for what the interface should already be doing, not a library skill. If it has a UI problem and lives in the project, it is in the review.

Related:
- component library
- theme

### Theme

The reviewed project's visual values (colour, spacing, type, and similar), including light and dark. A reference alongside the design system and component library.

Related:
- semantic token
- component library
- design system

### Authority order (UX)

When recommending a fix: (1) the reviewed project's guidelines, components, UI modules, tokens, layout, and theming; (2) the native component library; (3) custom CSS only when (1) and (2) do not already support the behaviour. (1) outranks (2). Do not recommend a library primitive when the project already wraps an equivalent.

### Semantic token

A project theme value for colour, spacing, or similar, used instead of one-off literals.

### Visual path

An already obvious way to see the implemented UI (documented URL, running app, existing preview command, or a path on the ticket or Reads). Do not invent one. Do not add preview infrastructure to make one.

Related:
- commit preview (a different "preview")

### Throwaway script

A short script on a clear visual path, using tools already installed, deleted before return.

### Throwaway artifact

A file the review's throwaway script created. Delete before return. Distinct from a response-only artifact.

### Evidence source

Where a UX finding came from: `code`, `visual`, `script`, or `mixed`. Extra sense of Evidence versus the orchestrated-run ticket field.

### Review section

One named inspection area. Apply every relevant section. Do not skip a high section because it appears later. Section importance is `high`, `medium`, or `low` and is not finding severity.

Closed list:

- **Task completion**: whether the user can finish the goal without guessing, extra steps, hidden important actions, or recovery failure.
- **Information hierarchy**: whether importance is visible (primary vs secondary, grouping, progressive disclosure, scannable labels).
- **Interaction consistency**: similar actions look and behave similarly.
- **Module consistency**: the same problem uses the same UI module, component, or pattern.
- **Layout consistency**: shared page chrome, grids, spacing, breakpoints, and content width used the same way in the flow.
- **Navigation and context**: the user knows where they are, how to return, and that list position, filtering, or selection is preserved.
- **Forms and data entry**: labels always visible; placeholders are examples; validation beside the field.
- **Feedback and system state**: every user action has understandable feedback; destructive actions confirmed.
- **Error prevention and recovery**: invalid actions prevented rather than rejected later; failed actions retryable.
- **Accessibility**: keyboard, focus, semantics, names, contrast, colour not the only channel, and related barriers. Fix semantics through the project's components before custom accessibility code.
- **Responsive behaviour**: core task remains completable at narrow, medium, and wide widths.
- **Visual consistency**: the project's spacing, type, colour, and similar tokens, not one-off values. Missing or uneven rhythm and other obvious visual drift against the system are in scope.
- **Content and terminology**: labels are user concepts; terminology consistent in the workflow.
- **Implementation maintainability**: in scope only when it affects UX consistency or future UI maintenance.

### Section importance

`high`, `medium`, or `low` on a review section. Weight when findings compete. Not finding severity and not review order.

### UI module

A reusable interface building block in the reviewed project (editors, tables, dialogs, lists, form kits, wrappers). Not a module (run) and not a folder in this skills library.

Avoid:
- unqualified **module**

### UX finding

One reported interface problem. Requires a user problem and a concrete fix. Fields include severity, section, location, user problem, evidence, recommended fix, and preferred implementation.

Related:
- ticket finding (a different concept)

Avoid:
- unqualified **finding**
- vague findings
- repeating the same root problem

### Finding severity

Exactly one per UX finding. Independent of section importance.

- `blocker`: primary task cannot be completed, data may be lost, or a serious accessibility barrier.
- `high`: a common task is confusing, error-prone, or substantially harder than necessary; or obvious inconsistency that harms the primary layout, hierarchy, or trust in the screen.
- `medium`: noticeable friction that does not prevent completion, including obvious inconsistency that makes the screen look unfinished or sloppy while the task still works.
- `low`: tiny optical mismatch or consistency with limited effect on task completion.

Inconsequential optical nits and taste are not `high` or `blocker`. Obvious consistency failures against the project's system or siblings are not `low` by default and must not be dropped as polish.

### Preferred implementation

The UI module, component, token, or pattern to use for the fix; native library only if the project has no equivalent.

### Visual polish

Appearance without a consistency or user-task problem. Taste and inconsequential optical nits are not UX. Not a release blocker when minor. Distinct from consistency (UX), which is in scope.

## Git stage and commit

### Git stage

Add paths to the git index. Not a staging or deployment environment. Not committing to a product decision.

Avoid:
- **stage** without **git**

### Git commit

Create a git commit object from a staged group. Distinct from committing to a product decision and from publish's later push and install steps.

Avoid:
- **commit** without **git** next to orchestrated-run language

### Git index

The staging area git will commit from. Inspect staged vs unstaged vs untracked before changing it.

### Worktree

The checkout's working files, including staged, unstaged, and untracked paths. **Working tree** is a synonym.

### Commit set

The paths a git-stage-commit request may stage or commit. If the user named a set, stay within it. Preserve unrelated work. This is not Conventional Commits scope, review area, publish path set, or language scope.

Avoid:
- unqualified **scope** / **in-scope**

### Unrelated work

Changes outside the commit set. Leave their staging state alone.

### Secrets (git)

Environment files, credentials, private keys, or other secrets. Do not stage unless the user explicitly included them.

### Destructive git operation

Rewrite history, discard work, or other irreversible git. Requires separate user authorisation. Push is not authorised by a stage or commit request.

### Agent-compatible git

Invocation forms an agent can consume: non-interactive commands and messages; no interactive add or rebase.

### Commit group

One reviewable commit's files, grouped by the repository's rules and recent granularity, else by observable cohesion. Do not mix unrelated changes.

### Commit granularity

How finely this repository splits commits, inferred from recent history when rules are silent.

### Commit preview

Report proposed groups and messages, then stop. Do not stage or commit. Distinct from a visual path.

Avoid:
- unqualified **preview**
- unqualified **plan** for this report

### Commit message

Repository-required structure, else Conventional Commits fallback. The optional Conventional Commits scope is not the commit set.

### Hook rejection

A commit hook refused the commit. Fix only a clear in-scope failure and create a new commit attempt. Do not amend the rejected commit.

### Hash and message pair

Report form after execute: created commit hash plus message, whether the commit set is complete, remaining paths, or why user input is required.

## Checkout extras

Procedure concepts used by this checkout's project skills. Packaging umbrellas (install, copy, publish, changelog of skill ids) are defined above.

### Skills library checkout

This repository as the published source: it has library skill folders with skill files. `publish-skill` and `update-local-skills` both start by confirming that.

### Publish path set

The files `publish-skill` may send to git-stage-commit: named library skill folders, or every changed path under `skills/`; related project-skill changes from the same work; changelog and guidance files when those edits belong to the same skill work. Do not commit unrelated files.

Related:
- commit set

### Changelog rename detection

How a library id change is classified before writing the changelog: git rename is `renamed`; else if this publish has exactly one removed id and one added id, record `renamed`; else separate `removed` and `added`. Do not guess across several adds and removes.

### Origin

The git remote these checkout skills push to or pull from.

### Ahead of origin

The branch has commits origin does not. `publish-skill` still pushes in that case even if this invocation created no new commit.

### Force-push

`git push --force` and equivalent. Forbidden in `publish-skill`.

### Uncommitted-changes stop

`update-local-skills` must not pull if the worktree has uncommitted changes. Stop and ask. Distinct from git-stage-commit, which may stage those changes when the user asked to commit.

### Fast-forward pull

Pull from the tracked origin branch only if git can fast-forward. If not, stop and report. Do not rebase or force.

### Destination candidate

A possible user-level skills folder. Prefer a candidate that already contains this library's skill ids; if several match, the most matches; if none, create the Cursor default destination.

Related:
- deletion candidate (a different "candidate")

Avoid:
- unqualified **candidate**

### Cursor default destination

The user-level skills folder this library creates when no destination candidate already contains this library's skill ids. Example path: `~/.cursor/skills` (Windows: `%USERPROFILE%\.cursor\skills`). Not the only possible live destination.

### skills-cursor

Cursor-managed built-in skills directory. Not an install destination.

### Changelog deletion ask

After additive copy, read the changelog of skill ids and ask before deleting obsolete user copies this library removed or renamed. Skip if the id is still a current library skill or is not present locally. Leave foreign skills alone.

### Deletion candidate

A local folder to ask about: a changelog `renamed` old id still present and not a current library skill, or a changelog `removed` id still present and not a current library skill.

Avoid:
- collapsing this with destination candidate under bare **candidate**

### Install report

Facts `local-skills-folder` returns to its caller: install destination, copied skills, skipped symlinks, deletion candidates, what the user confirmed. Callers may add commit hash, push success, or pull result.
