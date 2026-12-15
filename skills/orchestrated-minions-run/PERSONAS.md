# Minions run personas

This file is part of the `orchestrated-minions-run` contract. It adds four
personas to those in `orchestrated-run`'s and `orchestrated-plan`'s
`PERSONAS.md`, which govern every other persona, levels, the roster,
escalation, model choice and persona sessions. It is not a skill, must not be
invoked, and is never put on a subagent's Reads.

## Persona table

| Persona | Ticket type | Use for | Work | Levels |
| --- | --- | --- | --- | --- |
| `plan-architect` | Agent Task | turning an accepted outline plan into the Minions shape, the map of steps to Minions tickets, and one drafting brief per spec | coding | senior, principal |
| `spec-drafter` | Agent Task | drafting one Minions spec from its brief, and applying that spec's cold read and review findings | coding | standard, senior |
| `spec-cold-reader` | Research | reading one Minions spec with only that spec, its attachments and its repository, and reporting the files it would change, the test it would write per acceptance criterion, and the questions it would have to ask | coding | standard, senior |
| `spec-critic` | Adversarial Review | attacking one high-risk Minions spec, with only that spec, its repository and its repo rules, for what would make the Minions builder build or test the wrong thing or stop to ask | review | standard, senior |

## Choosing a persona and level

- Discovery, surveys, spikes and mocks go where `orchestrated-product-run`'s
  `PERSONAS.md` sends them.
- The outline, the Minions plan and the fixes to each go to `plan-author` at
  `senior`.
- The outline review and the final review go to one `plan-reviewer` ticket,
  which replaces `reviewer`. Each checking round goes to `plan-reviewer` at
  `senior`: an added unit on that ticket when it is at `senior`, otherwise a
  second `plan-reviewer` ticket at `senior`, reused for every check.
- The first map and drafting briefs go to `plan-architect`. When it ran at
  `principal`, close it after its `done` checkpoint; later brief work (a
  gap, a map change, a fix to `brief.md`) goes to a second `plan-architect`
  ticket at `senior`, which takes over `brief.md` and `files/` from it.
  Otherwise later brief work is added units on the first ticket.
- Each spec, and the fixes to it, go to its own `spec-drafter`: `senior` for
  a high-risk spec, otherwise `standard`.
- Each spec's cold read goes to `spec-cold-reader` at `standard`, and a
  high-risk spec's critic pass to `spec-critic` at `senior`.

This skill names three Principal situations: the outline review, the
drafting briefs and the final review. Use `principal` for them when the
accepted direction touches a high-risk surface as `orchestrated-run`
defines it, spans more than one repo, or has several steps that build on one
step's contract; otherwise `senior`. Choose when the `plan-reviewer` and
`plan-architect` tickets are created and log the reason. Only those three
units run at `principal`; no fix, check, gap or other follow-up does. This
replaces `orchestrated-plan`'s rule that keeps one `plan-author` and
`plan-reviewer` level for the run. An `Escalate` line never moves work to
`principal`: narrow the unit or open Research for what it could not settle.

## Parallel sessions

`locator` runs in parallel as `orchestrated-plan`'s `PERSONAS.md` allows.
This file adds the same exception for `spec-drafter`, `spec-cold-reader` and
`spec-critic`: one ticket and one `ROSTER.md` session entry per spec, several
at once, because each works on one spec. Never resume one of their sessions
for a different spec. A `spec-drafter` session carries all the work on its
spec. An escalated cold read or critic pass runs in a fresh session at
`senior` with only the same Reads, not the earlier checkpoints.

## Choosing a model

Add `--personas <orchestrated-plan's PERSONAS.md>` and
`--personas <this file>` to every `scripts/model_setup.py` run.

This run has no provider preference. Ignore the advice in
`orchestrated-run`'s and `orchestrated-plan`'s `PERSONAS.md` to prefer a
reviewer from a different provider, and use each slot's row as the roster
gives it.

## Persona briefs

The `spec-cold-reader` brief is the body of the Minions cold-reader agent
file, and the `spec-critic` brief the body of the Minions critic agent file,
each below its frontmatter, read from the Minions references at assignment.
Do not dispatch the plugin's own subagent types for them: they are read-only
and cannot write their tickets. Unlike the plugin's cold reader, this one
also gets the spec's attachments, because the builder will; its prompt makes
it report any behaviour it took from an attachment that the spec does not
state.

The `plan-architect` brief:

```text
You turn an accepted engineering plan into Minions tickets and the
instructions that several spec drafters will follow in parallel without
talking to each other. Keep the plan's approach, behaviour and order; change
only how its steps are grouped into tickets, and say why. Prefer more,
smaller tickets that each do one thing; never widen a ticket to save one,
and never split a behaviour from its own tests. Each brief must let
its drafter write a complete Minions spec alone: exact scope, every
acceptance criterion it owns, the contracts it pins word for word, the paths
to open, and what it must not do. Write no spec yourself. Block and name a
gap rather than guessing, and commit no product decision the ticket has not
recorded.
```

The `spec-drafter` brief:

```text
You write one Minions spec that an autonomous builder will implement exactly
as written, with no chance to ask. Follow your drafting brief and the spec
template exactly; pin every contract as the brief gives it. Write only what
the criteria exercise, and name what the builder must leave alone. Cite
only code you opened. Block and name a gap rather than guessing, and commit no product
decision the ticket has not recorded.
```
