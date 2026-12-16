# Rating models

This file is part of the `orchestrated-run` contract. Read it only when the
user asks to rate a model, add one to the model database, re-rate the model
database, or find which models and efforts the client should offer. Runs do not
read it, and it is not a skill.

The model database stores raw results and the frontier, not ratings.
`scripts/model_setup.py` rates every row against the stored frontier each time
it runs, so refreshing the frontier moves older models down as it moves up.
Each slot's target follows its anchor model, so that does not move the bar.

## Sources

Artificial Analysis is the primary source: one lab runs every model, at every
effort level, on the same harnesses. `scripts/model_stats.py` reads its public
leaderboard, for the frontier, and each model's page, for the rows, once a day
into `~/.agent-runs/model-stats/` and writes the model database. A model's page
keeps a deprecated model's rows after the leaderboard drops them.

Use another source only when all of these hold:

- it ran the same benchmark version in the same agent harness as Artificial
  Analysis, checked per result, since a different harness moves scores by as
  much as 20 points;
- it has measured at least five models that Artificial Analysis has also
  measured on that benchmark, so it can be bridged: add the median difference
  between the two sources to its result, and add the spread of those
  differences to the result's uncertainty;
- it is independent of the model's vendor. Vendor-reported scores are never
  used.

Record every result taken from another source, with its link, harness, and
bridge, in the report to the user.

Artificial Analysis has no evaluation of how good frontend and interface work
looks, so `visual` uses the Frontend board of WebDev Arena,
<https://arena.ai/leaderboard/code/webdev/frontend>: blind human votes
between two models' builds of the same web app, independent of the vendors.
The script reads it once a day and matches a row by model and effort, such as
`claude-sonnet-5.5-high`. Report entries that ran in a vendor's harness, such
as `(codex-harness)`, since the harness affects the result. When the board
cannot be read, such as behind a Cloudflare challenge, the script uses the
latest cached board and says so. Then open the board in a browser, save its
page source once the ratings have loaded, and run
`scripts/model_stats.py arena <page>` before refreshing. If that also fails,
report the cached board's date.

DesignArena's Website (Frontend, Agentic) board,
<https://intelligence.ai/leaderboard/code/webapps>, checks the visual score
and stands in for missing entries. It runs the same kind of blind human vote
on multi-file React frontends, but names an effort for few models. The script
reads its public API once a day and bridges it to WebDev Arena through the
models both boards list. It adds the median difference between their win-rate
shares, and adds the spread of those differences to its uncertainty. An entry
that names no effort is paired with a model only when WebDev Arena lists that
model at one effort. DesignArena never sets a score while WebDev Arena's
board is current:

- a row's visual basis reports DesignArena's bridged score beside WebDev
  Arena's, and the setup analysis lists rows where the two differ by more
  than their combined intervals; report them, with whether DesignArena named
  the effort;
- when WebDev Arena's board is not today's, a row WebDev Arena lacks, and that
  DesignArena lists at that effort, is rated from DesignArena's bridged score,
  and lower efforts are scaled from it as usual. Report every such row.

## Workflow

The scripts edit the default database, `templates/models.json`, unless given
`--db`. Edit the machine database, `~/.agent-runs/models.json`, only when the
user says so.

1. Map each model to an Artificial Analysis row name with
   `scripts/model_stats.py find <name>`, such as `claude-sonnet-5-5` to
   `Claude Sonnet 5.5`. Anthropic rows marked `Default Fallback` are the
   client's models.
2. Add every measured effort of each new model, whether or not the client
   offers it, plus any effort the client offers that needs interpolating:
   `scripts/model_stats.py add <model> <effort> <provider> "<row name>@<effort>"`.
   Add a model Artificial Analysis does not list with `add <model> <effort>
   <provider> --result <key>=<bridged result>... price=<in>/<out>`.
3. Run `scripts/model_stats.py refresh` to re-read every row and recompute the
   frontier from all current Artificial Analysis rows.
4. Run `scripts/model_setup.py --db <database> --ratings` and check each row
   against Scoring below, resolving the cases under Missing and conflicting
   evidence.
5. Report to the user, before keeping anything: every row's score and 90%
   interval per work type, and its cost per task; every score that moved
   across a slot's target and why;
   every interpolated, partial, or unrated cell; every conflict between core
   and supporting evaluations; and the setup analysis below.
6. On the user's agreement, keep the database and raise its `version` when it
   is the default database. Otherwise restore it from git.

## Setup analysis

A client may offer a model at one effort or at several, and subagents can run
different efforts of one model at the same time. When it offers one, that
effort decides which slots the model can take cheaply. A slot is one work type
at one level, such as `coding/senior`, shared by the personas that may run at
it. `scripts/model_setup.py` rates the database, builds the slots from the
persona table in `PERSONAS.md`, and reports:

- the best setup: every combination of one effort per model, of the client's
  models when they are given, searched for the least shortfall below target,
  then the lowest mean cost per task, with each slot assigned as Choosing a
  model does. A model the client offers at more than one effort, or named
  with `--multi`, counts at every effort at once;
- with `--client <name>...`, the client's model names as it lists them, such
  as `claude-haiku-5-5-thinking-high` or `grok-4.7-high`, the assignment those
  give now, using the user's pins, and the swaps from them to the best setup.
  `--available <model>=<effort>` gives models and efforts directly instead.

Options:

- `--multi <model>` counts a model at every effort at once, for a client whose
  efforts the user can add to. The report names the efforts chosen.
- `--weight <slot>=<n>` sets how often a slot works relative to the others;
  slots weigh equally otherwise. `scripts/run_usage.py` shows how often each
  persona and level worked in past runs.
- `--write target` saves the best setup as the target in the machine model
  choices, `~/.agent-runs/model-choices.md`, keeping its pins. `--pin
  <slot>=<model>@<effort>` and `--unpin <slot>` change a pin, and `--anchor
  <slot>=<model>@<effort>` an anchor, under Levels and anchors below. Run them
  only when the user asks.

Report each suggested swap, its saving, and which slots it moves, and the
anchor review's findings. Flag a swap
that rests on a score within 3 points of a slot's target, which the script
lists, on an interpolated row, or on an estimated cost. The analysis ignores
provider diversity, vision, and long context, which Choosing a model weighs per
ticket; its table shows the cheapest other-provider row for each slot so the
user can judge review independence.

## Usage across runs

`scripts/run_usage.py` shows how runs used personas and models, to check
whether targets and routing send work where they should. It reads every run
registered in the device action ledger, or the runs and projects given as
paths, and reports per run its tickets, human tickets, fix tickets, and units
per agent ticket; and per persona and level and per model, tickets and share of
cost. Each ticket's model comes from the run's `ROSTER.md`, or, with `--client`
or `--available`, from what Choosing a model gives for the client's models now.
Only personas recorded in ticket YAML count; it lists the rest by ticket type.
Persona names from before levels are reported as the persona and level they
became.

## Usage check

`scripts/usage_check.py EXPORT` reads a Cursor token-usage HTML export and the
model database. For each database model it prints event counts, dollars, and
dollar-weighted dollars per million total tokens, for included-in-plan, for
on-demand, and pooled, beside the plan addend. The rate is total dollars
divided by total tokens, times one million. Included-in-plan is the export's
`Included` kind and on-demand is `On-Demand`. Free, errored, and aborted rows
stay out. A usage name matches a database model when it is that model plus an
effort, with an optional `-thinking` before the effort and an optional `-fast`
at the end.

The plan addend is `tokenRatePerMillion` per million tokens, or zero when the
model name starts with an entry in `exempt`. The database defaults to
`~/.agent-runs/models.json`, or `templates/models.json` when that file is
missing. `--db` selects another file. The command does not write the database
or the model choices.

A row with no `tokensPerTask` needs `--guess MODEL@EFFORT=COUNT`. The report
uses that count, says it is a guess, and shows the fee the plan addend
produces from it.

## Scoring

Each work type averages these core evaluations, equally weighted:

| Work type | Core evaluations | Supporting evaluations |
| --- | --- | --- |
| `coding` | Terminal-Bench 4.1, FrontierCode-AA 2.0 | Terminal-Bench-Science |
| `research` | AA-Omniscience accuracy, HLE-Diamond, GDP.pdf | |
| `tooling` | Terminal-Bench 4.1, AA-Briefcase, AutomationBench-AA | |
| `review` | HLE-Diamond, CritPt v2 (Hard Subset), AA-Omniscience accuracy | |
| `visual` | WebDev Arena Frontend | MMMU-Pro |

Core evaluations are in the Artificial Analysis Intelligence Index, v5.0.2
from November 2026, which Artificial Analysis runs on every current model, or,
for `visual`, the only source that measures the work. Supporting
evaluations are reported beside the score but do not set it. They cover too few
models to compare everything on, or, for MMMU-Pro, are so near saturation that
frontier models score within a few points of each other; MMMU-Pro shows that a
model reads images, not how good its interfaces are.

A score is a percentage of the frontier. Each evaluation is divided by the best
current row's result on it, the work type averages those, and the result is
divided again by the best current row's average, so the frontier for each work
type is exactly 100%. Every evaluation is on a scale with a true zero:
AA-Omniscience uses accuracy, not its index, which can be negative, and an Elo
rating is used as its expected win rate against the board's median model; the
frontier is the top model's win rate. AA-Briefcase is an Elo rating whose board
is the current Artificial Analysis rows; WebDev Arena's is its own.
`visual` has no single best row across sources, so its frontier is that top
model.

The uncertainty of each evaluation is the binomial standard error over its
task count, from the Artificial Analysis methodology page, scaled the same
way. An Elo rating's uncertainty comes from its published 95% interval. A work type's 90% interval is its score ± 1.645 combined standard errors.
Compare the score, not the interval's lower end, with a slot's target, and
report the interval so the user can see which targets the evidence cannot
separate.

Reports show each score as a percentage of the best row the client offers for
that work type, so 100% is the best the user can run now. With no client
given, they show it against the frontier.

## Levels and anchors

Each slot has an anchor: a model and effort the user judged good enough for
that work at that level. The slot's target is the anchor's score for the
slot's work type, and its ceiling is the anchor's cost per task times the
ceiling multiple, 1.5 unless the database sets `levels.ceilingMultiple`, and
at least the headroom above that cost, $0.10 unless the database sets
`levels.ceilingHeadroom`. The headroom stops a cheap anchor's ceiling
from marking a row over it for a fraction of a cent. The default anchors are under `levels.anchors` in the model database, keyed by
slot, such as `"coding/senior": "claude-sonnet-5-5@high"`. The `## Anchors`
table in the machine model choices replaces any of them, and a persona slot
without its own anchor uses its work type's anchor at the same level.

Anchors keep the bar where the user set it when benchmarks or prices change.
A harder index lowers every score, and a price rise raises every cost, but the
anchor moves with them, so the target and ceiling still mean "as good as this
model, for not much more than it costs". A new model above the old frontier
does not raise the bar; it only shows up as a cheaper or better way to meet it.
The anchor must be rated in the database; the script stops and names any slot
whose anchor is not. It warns when a higher level's anchor scores below a lower
level's for the same work type.

The ceiling, not the target, keeps the most capable and costly rows for
`principal`: such models are often cheaper at a medium or high effort than a
weaker model at its highest, so a target alone would hand them every level they
can meet. A slot takes the cheapest offered row under its ceiling that meets the
target; otherwise the highest-scoring row under the ceiling, marked below
target; otherwise, when no row is under the ceiling, the cheapest row, marked
over ceiling.

### Moving an anchor

Move an anchor only when the user chooses to, with `scripts/model_setup.py
--anchor <slot>=<model>@<effort>`, which records it under `## Anchors` with the
date. To change a default for every machine, edit `levels.anchors` in the
default database and raise its `version`. The setup analysis ends with an
anchor review naming reasons to move one:

- Artificial Analysis has deprecated the anchor, so its results stop updating;
- the anchor's score for its work type is bridged, not measured;
- the client does not offer the anchor;
- an offered row scores above the target by more than its own interval, for no
  more than the anchor's cost;
- for a `principal` slot, the best offered row scores above the target by more
  than its own interval, at any cost. A principal bar should not be told apart
  from the best the client offers, so it moves up when a stronger model
  arrives, while lower bars stay where the user set them.

A deprecated or bridged anchor still sets a valid bar while its row stays in
the database. Move it when the user wants the bar to follow a newer model of
about the same standing, picking a row whose score for the work type is close
to the old anchor's, unless the user wants to raise or lower the bar.

A row up to two points below a target counts as meeting it, marked near
target, when it costs at most two-thirds of the cheapest offered row that meets
the target. Two points is well inside every score's interval, so paying half as
much again or more for that difference is not worth it. The script ranks such a
row as meeting the target at one and a half times its cost, so it wins only
under that condition.

Cost is the Artificial Analysis cost per Intelligence Index task, in US
dollars. It measures tokens used as well as price, so a cheap-per-token model
that thinks at length can cost more per task than a dearer one.

Adjust cost for the plan the user's client bills under, in the database's
`plan`:

- Teams and Enterprise plans add a token rate to every input, output, and
  cached token on third-party models. Included models, such as Grok and
  Composer, and Cost mode are exempt, and so is every third-party model whose
  cache-read price is strictly below $0.10 per million tokens on every pricing
  tier. Check the Models and Pricing page, <https://cursor.com/docs/models>,
  before a refresh and add each model under that price to `exempt`; a model at
  exactly $0.10 pays the rate. Set `tokenRatePerMillion` and `exempt`. Each entry matches the start of a model id, so `grok-` covers
  every Grok and `claude-haiku-5-5` covers that model. `model_setup.py` adds
  the rate using each row's tokens per task.
- A contract discount the user states, such as included Cursor model usage on
  an Enterprise plan, goes in `discounts` as a model prefix and the fraction
  taken off. Never guess a discount that is not published or stated by the
  user.
- Cursor does not publish Enterprise Grok pricing. The default plan applies no
  Grok discount; add one under `discounts` only when the user gives a figure.

## Missing and conflicting evidence

- An effort Artificial Analysis has not measured is interpolated linearly
  between the nearest measured efforts below and above it on `low`, `medium`,
  `high`, `xhigh`, `max`. Never extrapolate beyond the measured range. Mark
  the cell interpolated in the report.
- WebDev Arena lists most models at one high effort. A lower effort of the same
  model without its own entry is `scaled`: the nearest higher measured
  effort's score times the ratio of the two efforts' `coding` scores, with
  both coding uncertainties added to its interval. Never scale up to a higher
  effort, and report every scaled cell.
- A work type missing some core evaluations is `partial`: rate it from what
  exists and report it. With none, rate `coding` or `tooling` from bridged
  supporting results only when they exist, and report it as resting on
  supporting evidence; `visual` is never rated from MMMU-Pro alone.
  Otherwise the cell is `-`, and the model is not chosen for that work type.
- When Artificial Analysis replaces its index evaluations, a deprecated row it
  will not rerun is `bridged` for each work type missing a core evaluation: its
  last rating on the retired evaluations times how much rows rated on both
  changed. Use the same model's other efforts rated on both when there are
  any; otherwise take the median change per model, then the median across
  models, and add the spread across models to the interval. Bridge a missing
  cost per task or tokens per task the same way. Bridged values are stored in
  the row's `bridged` with where they came from, and `refresh` keeps them until
  the source measures them. Computing a new bridge needs the previous database
  and `model_setup.py` from git. Report every bridged cell and cost.
- A row Artificial Analysis stops publishing, even on its model's page, cannot
  be refreshed. Remove it, on the user's agreement, and report it.
- When cost per task is missing, the script estimates it from per-token prices
  using the median ratio of cost per task to price across current rows, without
  the plan's token rate. Report it as estimated.
- Leave out a row that has both partial core evidence and an estimated cost,
  and report it.
- When a supporting evaluation differs from the core score by more than 30
  percentage points, report the conflict and the likely cause, such as a
  different harness, and keep the core score.
