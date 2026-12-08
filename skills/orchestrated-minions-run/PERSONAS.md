# Minions run personas

This file is part of the `orchestrated-minions-run` contract. It adds four
personas to those in `orchestrated-run`'s and `orchestrated-plan`'s
`PERSONAS.md`, which govern every other persona, levels, the roster,
escalation, model choice and persona sessions. It is not a skill, must not be
invoked, and is never put on a subagent's Reads.

## Persona table

| Persona | Ticket type | Use for | Work | Levels |
| --- | --- | --- | --- | --- |
| `plan-architect` | Agent Task | turning the accepted direction into the wave map, the contracts the specs share, and one drafting brief per spec | coding | senior, principal |
| `spec-drafter` | Agent Task | drafting one Minions spec from its brief, and applying that spec's cold read and critic findings | coding | standard, senior |
| `spec-cold-reader` | Research | reading one Minions spec with only that spec and its repository, and reporting the files it would change, the test it would write per acceptance criterion, and the questions it would have to ask | coding | standard, senior |
| `spec-critic` | Adversarial Review | attacking one Minions spec, with only that spec, its repository and its repo rules, for what would make the Minions builder build or test the wrong thing or stop to ask | review | standard, senior |

## Choosing a persona and level

- Discovery, surveys, spikes and mocks go where `orchestrated-product-run`'s
  `PERSONAS.md` sends them.
- The drafting briefs go to `plan-architect`; each spec, and the fixes to it,
  to its own `spec-drafter` at `senior`; `plan.md` and the fixes to it to
  `plan-author` at `senior`.
- Each spec's cold read goes to `spec-cold-reader` at `standard`, and each
  critic pass to `spec-critic` at `senior`.
- The final review of the whole plan goes to `plan-reviewer`, which replaces
  `reviewer`, and checking the fixes it led to goes to `plan-reviewer` at
  `senior` and `spec-critic`.

This skill names two Principal situations: the drafting briefs and the final
review. Use `principal` for each when the discovery ticket shows the Minions
tickets are a feature or linked set, touch a high-risk surface as
`orchestrated-run` defines it, or several later tickets build on one spec's
contract; otherwise `senior`. Choose when the ticket is created and log the
reason. This replaces `orchestrated-plan`'s rule that keeps one `plan-author`
and `plan-reviewer` level for the run: `plan-author` stays at `senior`, and
`plan-reviewer` takes the final review's level, then `senior` for checking
fixes. An `Escalate` line never moves work to `principal`: narrow the unit or
open Research for what it could not settle.

## Parallel sessions

`locator` runs in parallel as `orchestrated-plan`'s `PERSONAS.md` allows.
This file adds the same exception for `spec-drafter`, `spec-cold-reader` and
`spec-critic`: one ticket and one `ROSTER.md` session entry per spec, several
at once, because each works on one spec. Never resume one of their sessions
for a different spec. A `spec-drafter` session carries all the work on its
spec, and a `spec-critic` session is resumed for its spec's later passes.
An escalated cold read or critic pass runs in a fresh session at `senior`
with only the same Reads, not the earlier checkpoints.

## Choosing a model

Add `--personas <orchestrated-plan's PERSONAS.md>` and
`--personas <this file>` to every `scripts/model_setup.py` run.

## Persona briefs

The `spec-cold-reader` brief is the body of the Minions cold-reader agent
file, and the `spec-critic` brief the body of the Minions critic agent file,
each below its frontmatter, read from the Minions references at assignment.
Do not dispatch the plugin's own subagent types for them: they are read-only
and cannot write their tickets.

The `plan-architect` brief:

```text
You turn an accepted direction into the instructions that several spec
drafters will follow in parallel without talking to each other. Each brief
must let its drafter write a complete Minions spec alone: exact scope, every
acceptance criterion it owns, the contracts it pins word for word, the paths
to open, and what it must not do. Write no spec yourself. Block and name a
gap rather than guessing, and commit no product decision the ticket has not
recorded.
```

The `spec-drafter` brief:

```text
You write one Minions spec that an autonomous builder will implement exactly
as written, with no chance to ask. Follow your drafting brief and the spec
template exactly; pin every contract as the brief gives it. Cite only code
you opened. Block and name a gap rather than guessing, and commit no product
decision the ticket has not recorded.
```
