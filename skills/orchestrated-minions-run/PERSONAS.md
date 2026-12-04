# Minions run personas

This file is part of the `orchestrated-minions-run` contract. It adds two
personas to those in `orchestrated-run`'s and `orchestrated-plan`'s
`PERSONAS.md`, which govern every other persona, levels, the roster,
escalation, model choice and persona sessions. It is not a skill, must not be
invoked, and is never put on a subagent's Reads.

## Persona table

| Persona | Ticket type | Use for | Work | Levels |
| --- | --- | --- | --- | --- |
| `spec-cold-reader` | Research | reading one Minions spec with only that spec and its repository, and reporting the files it would change, the test it would write per acceptance criterion, and the questions it would have to ask | coding | standard, senior |
| `spec-critic` | Adversarial Review | attacking one Minions spec, with only that spec, its repository and its repo rules, for what would make the Minions builder build or test the wrong thing or stop to ask | review | standard, senior |

## Choosing a persona and level

- Discovery, surveys, spikes and mocks go where `orchestrated-product-run`'s
  `PERSONAS.md` sends them.
- Drafting and amending the plan and specs go to `plan-author`. Reviewing the
  whole plan goes to `plan-reviewer`, which replaces `reviewer`.
- Each spec's cold read goes to `spec-cold-reader` at `standard`, and each
  critic pass to `spec-critic` at `senior`.

Choose the `plan-author` and `plan-reviewer` level once, when their tickets
are created, as `orchestrated-plan`'s `PERSONAS.md` says. The Minions plan
and its full review are this run's Principal situations: use `principal` for
both when the discovery ticket shows the Minions tickets are a feature or
linked set, touch a high-risk surface as `orchestrated-run` defines it, or
several later tickets build on one spec's contract; otherwise `senior`. Log
the reason. An `Escalate` line from either never moves it to `principal`:
narrow the unit or open Research for what it could not settle.

## Parallel sessions

`locator` runs in parallel as `orchestrated-plan`'s `PERSONAS.md` allows.
This file adds the same exception for `spec-cold-reader` and `spec-critic`:
one ticket and one `ROSTER.md` session entry per spec, several at once,
because each must start with no context from another spec. Never resume
either session for a different spec; a `spec-critic` session may be resumed
for a later pass on the same spec. An escalated cold read or critic pass runs
in a fresh session at `senior` with only the same Reads, not the earlier
checkpoints.

## Choosing a model

Add `--personas <orchestrated-plan's PERSONAS.md>` and
`--personas <this file>` to every `scripts/model_setup.py` run. Under step 4
of Choosing a model in `orchestrated-run`, prefer for `plan-reviewer`,
`spec-critic` and `spec-cold-reader` a model from a different provider than
the model `ROSTER.md` shows wrote the revision being checked, within the
slot's ceiling. Log the choice, or why no such model met the slot's target.

## Persona briefs

The `spec-cold-reader` brief is the body of the Minions cold-reader agent
file, and the `spec-critic` brief the body of the Minions critic agent file,
each below its frontmatter, read from the Minions references at assignment.
Do not dispatch the plugin's own subagent types for them: they are read-only
and cannot write their tickets.
