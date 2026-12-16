#!/usr/bin/env python3
"""Update the orchestrated-run model database from Artificial Analysis.

model_stats.py find NAME
model_stats.py add MODEL EFFORT PROVIDER "SOURCE@EFFORT" [--db PATH]
model_stats.py add MODEL EFFORT PROVIDER --result KEY=VALUE... [price=IN/OUT] [--db PATH]
model_stats.py refresh [--db PATH]
model_stats.py arena PAGE [KEY]

find lists the leaderboard's rows whose name contains NAME; the leaderboard
drops deprecated models, but add and refresh still read them from their model
pages. add stores one database row from an Artificial Analysis row,
such as "Claude Sonnet 5.5@medium", with its raw results, list cost per task,
and tokens per task, replacing a row with the same model and effort. An effort
Artificial Analysis has not measured is interpolated between the nearest
measured efforts. --result stores independent, bridged results for a model
Artificial Analysis does not list. refresh re-reads every row from its source
and recomputes the frontier from all current Artificial Analysis rows, keeping
a row's bridged scores and costs where its source still lacks them. The
database defaults to the skill's templates/models.json. Artificial Analysis
and arena data is cached once a day in ~/.agent-runs/model-stats/. arena
caches today's arena board, default webdevFrontend, from PAGE, its page source
saved from a browser after the board has loaded, for when the board refuses
the script. refresh and add also read DesignArena's frontend board, bridged to
WebDev Arena, to check each visual score and to rate rows WebDev Arena lacks
when its board is not today's.
"""
import datetime, json, math, re, statistics, sys, urllib.error, urllib.request
from pathlib import Path

from model_setup import (SKILL, AGENT_RUNS, AA_ELO, ARENA, SUPPORT, TASKS, WORK, Z90, combine, elo_for, part,
                         score_work, win)

URL = "https://artificialanalysis.ai/leaderboards/models"
ARENA_URL = {"webdevFrontend": "https://arena.ai/leaderboard/code/webdev/frontend"}
DESIGN_URL = "https://intelligence.ai/api/leaderboard?arenaType=agents&category=agon_webapps"
DESIGN_PAGE = "https://intelligence.ai/leaderboard/code/webapps"
MODEL_URL = "https://artificialanalysis.ai/models/"
CACHE = AGENT_RUNS / "model-stats"
EFFORTS = ["non-reasoning", "low", "medium", "high", "xhigh", "max"]
KEYS = list(TASKS) + list(SUPPORT) + list(AA_ELO)
# Leaderboard score slug: database result key, which is also the model page's field name.
BOARD = {"terminalbench-4-1": "terminalBench41", "frontiercode-2-0": "frontierCode20",
         "hle-diamond": "hleDiamond", "critpt-v2-hard": "critptAgenticHard",
         "omniscience-accuracy": "omniscienceAccuracy", "gdp-pdf": "gdpPdfAllPass",
         "automationbench-aa": "automationBenchPartialScore", "aa-briefcase": "briefcase",
         "terminal-bench-science": "terminalBenchScience", "mmmu-pro": "mmmuPro"}


def flight(html):
    return "".join(json.loads(f'"{m}"') for m in re.findall(r'self\.__next_f\.push\(\[1,"((?:[^"\\]|\\.)*)"\]\)', html))


def page(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return flight(urllib.request.urlopen(req, timeout=60).read().decode())


def objects(text, marker, keep):
    dec = json.JSONDecoder()
    for m in re.finditer(marker, text):
        j = m.start()
        for _ in range(400):
            j = text.rfind("{", 0, j)
            try:
                obj, _ = dec.raw_decode(text, j)
            except ValueError:
                continue
            if isinstance(obj, dict) and keep(obj):
                yield obj
                break


def number(value):
    # Artificial Analysis serialises a missing metric as null or the string "$undefined".
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def board_row(o):
    row = dict(name=o["name"], slug=o["release"]["slug"], deprecated=bool(o.get("deprecated")),
               intelligenceIndex=number(o.get("intelligenceIndex")),
               intelligenceIndexCostPerTask=number(o.get("intelligenceIndexCostPerTask")),
               price1mInputTokens=number(o.get("price1mInputTokens")),
               price1mOutputTokens=number(o.get("price1mOutputTokens")))
    row.update({key: number(o["scores"].get(slug)) for slug, key in BOARD.items()})
    return row


def leaderboard():
    path = CACHE / f"aa-{datetime.date.today()}.json"
    if not path.exists():
        text = page(URL)
        found = list(objects(text, '"scores":\\{', lambda o: {"name", "release", "scores"} <= set(o)))
        rows = {o["name"]: board_row(o) for o in found}
        releases = {o["name"]: dict(slug=o["slug"], deprecated=bool(o.get("deprecated")), names=o["modelNames"])
                    for o in objects(text, '"modelNames":', lambda o: {"slug", "name", "modelNames"} <= set(o))}
        for o in found:
            release = releases.setdefault(o["release"]["name"], dict(slug=o["release"]["slug"], deprecated=True, names=[]))
            if o["name"] not in release["names"]:
                release["names"].append(o["name"])
            release["deprecated"] = release["deprecated"] and bool(o.get("deprecated"))
        if not rows:
            sys.exit(f"{URL}: found no rows; its page format may have changed")
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(dict(rows=list(rows.values()), releases=releases)))
    return json.loads(path.read_text())


def page_row(o):
    row = dict(name=o["name"], slug=o["release"]["slug"], deprecated=bool(o.get("deprecated")),
               intelligenceIndex=number(o.get("intelligenceIndex")),
               price1mInputTokens=number(o.get("price1mInputTokens")),
               price1mOutputTokens=number(o.get("price1mOutputTokens")))
    row.update({key: number(o.get(key)) for key in BOARD.values()})
    elo = ((o.get("briefcaseBreakdown") or {}).get("overall") or {})
    row["briefcase"] = number(elo.get("elo"))
    if row["briefcase"] is not None and number(elo.get("lower95ci")) is not None:
        row["briefcaseSe"] = (elo["upper95ci"] - elo["lower95ci"]) / (2 * 1.96)
    cost = o.get("intelligenceIndexCostPerTask")
    cost = number(cost["cost"].get("total")) if isinstance(cost, dict) else number(cost)
    row["intelligenceIndexCostPerTask"] = cost
    used, total = o.get("canonicalIntelligenceIndexTokenCount"), (o.get("intelligenceIndexCost") or {}).get("total")
    row["tokensPerTask"] = (used["input"] + used["output"]) / (total / cost) if used and total and cost else None
    return row


def model_page(slug):
    path = CACHE / f"aa-model-{slug}-{datetime.date.today()}.json"
    if not path.exists():
        found = {}
        for o in objects(page(MODEL_URL + slug), '"suffix":',
                         lambda o: (o.get("release") or {}).get("slug") == slug and "effort" in o and "name" in o):
            found.setdefault(o["name"], page_row(o))
        if not found:
            sys.exit(f"{MODEL_URL}{slug}: no rows found; its page format may have changed")
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(list(found.values())))
    return json.loads(path.read_text())


def arena_ratings(text):
    return {o["modelDisplayName"]: o for o in objects(text, '"ratingUpper"',
                                                      lambda o: {"modelDisplayName", "rating", "ratingUpper", "ratingLower", "votes"} <= set(o))}


def arena_board(key):
    path = CACHE / f"arena-{key}-{datetime.date.today()}.json"
    if not path.exists():
        try:
            found = arena_ratings(page(ARENA_URL[key]))
        except urllib.error.HTTPError as e:
            found, reason = {}, f"HTTP {e.code}"
        else:
            reason = "no ratings on the page"
        if not found:
            older = sorted(CACHE.glob(f"arena-{key}-*.json"))
            if not older:
                sys.exit(f"{ARENA_URL[key]}: {reason} and no cached board; save it from a browser and use arena")
            print(f"{ARENA_URL[key]}: {reason}; using {older[-1].name}; save it from a browser and use arena",
                  file=sys.stderr)
            return json.loads(older[-1].read_text())
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(list(found.values())))
    return json.loads(path.read_text())


def arena_snapshot(key):
    path = CACHE / f"arena-{key}-{datetime.date.today()}.json"
    older = [path] if path.exists() else sorted(CACHE.glob(f"arena-{key}-*.json"))
    return older[-1].stem.removeprefix(f"arena-{key}-") if older else None


def arena_key(name):
    # Boards name entries "Claude Sonnet 5.5 (xHigh, Codex Harness)"; older ones "claude-sonnet-5.5-xhigh (codex-harness)".
    base, _, inner = name.partition(" (")
    first = inner.rstrip(")").split(",")[0].strip().lower()
    key = re.sub(r"[ .]", "-", base.lower())
    return f"{key}-{first}" if first in EFFORTS else key


def arena_entry(board, model, eff):
    want = f"{model}-{eff}".replace(".", "-")
    return next((o for o in board if arena_key(o["modelDisplayName"]) == want), None)


def design_board():
    path = CACHE / f"designarena-webapps-{datetime.date.today()}.json"
    if not path.exists():
        try:
            req = urllib.request.Request(DESIGN_URL, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=60).read().decode())["data"]
            found = [dict(id=o["modelId"], elo=o["elo"], se=o["btStdErr"], battles=o["battles"])
                     for o in data if o.get("elo") is not None and o.get("btStdErr") is not None]
        except (urllib.error.URLError, ValueError, KeyError, TypeError) as e:
            found, reason = [], str(e)
        else:
            reason = "no ratings"
        if not found:
            older = sorted(CACHE.glob("designarena-webapps-*.json"))
            if not older:
                print(f"{DESIGN_URL}: {reason}; no DesignArena check", file=sys.stderr)
                return None, None
            print(f"{DESIGN_URL}: {reason}; using {older[-1].name}", file=sys.stderr)
            path = older[-1]
        else:
            CACHE.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(found))
    return json.loads(path.read_text()), path.stem.removeprefix("designarena-webapps-")


def design_id(text):
    return text.replace(".", "-")


def design_pairs(design, board):
    # An entry without an effort pairs with the WebDev Arena entry of the same model only when that is its only one.
    keys = {}
    for o in board:
        keys.setdefault(arena_key(o["modelDisplayName"]), []).append(o)
    pairs = []
    for d in design:
        own = design_id(d["id"])
        same = keys.get(own) or [o for e in EFFORTS for o in keys.get(f"{own}-{e}", [])]
        if len(same) == 1:
            pairs.append((d, same[0]))
    return pairs


def design_bridge(design, board, wd):
    ratings = sorted(d["elo"] for d in design)
    da = dict(median=statistics.median(ratings), top=ratings[-1])
    share = lambda elo, b: win(elo, b["median"]) / win(b["top"], b["median"])
    diffs = [share(o["rating"], wd) - share(d["elo"], da) for d, o in design_pairs(design, board)]
    if len(diffs) < 5:
        return dict(da, pairs=len(diffs))
    return dict(da, pairs=len(diffs), offset=statistics.median(diffs), spread=statistics.stdev(diffs))


def design_entry(design, row, rows):
    named = next((d for d in design if design_id(d["id"]) == design_id(f"{row['model']}-{row['effort']}")), None)
    if named:
        return named, True
    # An entry without an effort is checked against the one row of its model that WebDev Arena measured.
    measured = [r for r in rows if r["model"] == row["model"] and r.get("arena") and not r["arena"].get("scaled")
                and not r["arena"].get("designArena")]
    if measured == [row]:
        return next((d for d in design if design_id(d["id"]) == design_id(row["model"])), None), False
    return None, False


def design_score(d, bridge):
    p, top = win(d["elo"], bridge["median"]), win(bridge["top"], bridge["median"])
    se = p * (1 - p) * math.log(10) / 400 * d["se"] / top
    return p / top + bridge["offset"], math.sqrt(se ** 2 + bridge["spread"] ** 2)


def family(row):
    return row["name"].split(" (")[0]


def effort(row):
    inner = row["name"].partition(" (")[2].split(",")[0].rstrip(")").lower()
    return inner if inner in EFFORTS else None


def current(rows):
    return [x for x in rows if not x.get("deprecated") and x.get("intelligenceIndex") is not None]


def frontier(data):
    pop = current(data["rows"])
    best = {key: max(x[key] for x in pop if x.get(key) is not None) for key in KEYS}
    arena = {}
    for key in ARENA:
        ratings = sorted(o["rating"] for o in arena_board(key))
        arena[key] = dict(url=ARENA_URL[key], snapshot=arena_snapshot(key), models=len(ratings),
                          median=statistics.median(ratings), top=ratings[-1])
    for key in AA_ELO:
        ratings = sorted(x[key] for x in pop if x.get(key) is not None)
        arena[key] = dict(url=URL, snapshot=str(datetime.date.today()), models=len(ratings),
                          median=statistics.median(ratings), top=ratings[-1])
    design, snapshot = design_board()
    if design:
        arena["designArena"] = dict(url=DESIGN_PAGE, snapshot=snapshot, models=len(design),
                                    **design_bridge(design, arena_board("webdevFrontend"), arena["webdevFrontend"]))
    ref = dict(best=best, arena=arena)
    # No one source measures every visual evaluation, so its frontier is each evaluation's own best.
    work = {w: 1.0 if any(k in ARENA for k in keys) else
            max(combine([part(x, k, ref) for k in keys])[0] for x in pop if all(x.get(k) is not None for k in keys))
            for w, keys in WORK.items()}
    ratio = statistics.median(
        x["intelligenceIndexCostPerTask"] / ((3 * x["price1mInputTokens"] + x["price1mOutputTokens"]) / 4)
        for x in pop if x.get("intelligenceIndexCostPerTask") and x.get("price1mInputTokens"))
    return dict(snapshot=str(datetime.date.today()), rows=len(pop), best=best, arena=arena, work=work,
                costRatio=ratio)


def measured(row, ratio):
    cost = row.get("intelligenceIndexCostPerTask")
    estimated = cost is None and row.get("price1mInputTokens") is not None and not row.get("deprecated")
    if estimated:
        cost = ratio * (3 * row["price1mInputTokens"] + row["price1mOutputTokens"]) / 4
    results = {k: row[k] for k in KEYS if row.get(k) is not None}
    if "briefcase" in results and row.get("briefcaseSe") is not None:
        results["briefcaseSe"] = row["briefcaseSe"]
    return dict(results=results, listCostPerTask=cost, costEstimated=estimated,
                tokensPerTask=None if estimated else row.get("tokensPerTask"),
                prices=[row.get("price1mInputTokens"), row.get("price1mOutputTokens")],
                deprecated=bool(row.get("deprecated")))


def source_rows(data, name):
    release = next((r for n, r in data["releases"].items() if n.lower() == name.lower()), None)
    # The leaderboard drops deprecated models; their pages keep the name's slug form.
    slug = release["slug"] if release else re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return [r for r in model_page(slug) if family(r).lower() == name.lower()]


def from_source(data, source, ratio):
    name, _, want = source.rpartition("@")
    rows = source_rows(data, name)
    exact = [r for r in rows if effort(r) == want.lower()]
    if exact:
        return dict(basis="measured", **measured(exact[0], ratio))
    ranked = sorted(((EFFORTS.index(effort(r)), r) for r in rows if effort(r) not in (None, "non-reasoning")),
                    key=lambda x: x[0])
    w = EFFORTS.index(want.lower())
    below, above = [x for x in ranked if x[0] < w], [x for x in ranked if x[0] > w]
    if not below or not above:
        sys.exit(f"{source}: not measured and cannot be interpolated")
    (i0, a), (i1, b) = below[-1], above[0]
    t = (w - i0) / (i1 - i0)
    ma, mb = measured(a, ratio), measured(b, ratio)

    def mix(x, y):
        return None if x is None or y is None else x + t * (y - x)

    results = {k: mix(ma["results"].get(k), mb["results"].get(k)) for k in KEYS + ["briefcaseSe"]}
    return dict(basis=f"interpolated from {effort(a)} and {effort(b)}",
                results={k: v for k, v in results.items() if v is not None},
                listCostPerTask=mix(ma["listCostPerTask"], mb["listCostPerTask"]),
                costEstimated=ma["costEstimated"] or mb["costEstimated"],
                tokensPerTask=mix(ma["tokensPerTask"], mb["tokensPerTask"]),
                prices=[mix(x, y) for x, y in zip(ma["prices"], mb["prices"])],
                deprecated=ma["deprecated"] or mb["deprecated"])


def independent(items, ratio):
    results, prices = {}, [None, None]
    for item in items:
        key, _, val = item.partition("=")
        if key == "price":
            prices = [float(v) for v in val.split("/")]
        elif key in KEYS:
            results[key] = float(val)
        else:
            sys.exit(f"unknown result key {key}; use one of {', '.join(KEYS)}")
    cost = ratio * (3 * prices[0] + prices[1]) / 4 if prices[0] is not None else None
    return dict(basis="independent results", results=results, listCostPerTask=cost, costEstimated=True,
                tokensPerTask=None, prices=prices)


def keep_bridged(row):
    bridged = row.get("bridged")
    if not bridged:
        return
    if row.get("listCostPerTask") is None and bridged.get("listCostPerTask") is not None:
        row["listCostPerTask"], row["costEstimated"] = bridged["listCostPerTask"], True
    if row.get("tokensPerTask") is None and bridged.get("tokensPerTask") is not None:
        row["tokensPerTask"] = bridged["tokensPerTask"]


def with_arena(rows, frontier):
    for row in rows:
        row.pop("arena", None)
        row.pop("designArena", None)
        row["results"].pop("scaled", None)
        for key in ARENA:
            row["results"].pop(key, None)
            row["results"].pop(key + "Se", None)
            found = arena_entry(arena_board(key), row["model"], row["effort"])
            if found:
                row["results"][key] = found["rating"]
                row["results"][key + "Se"] = (found["ratingUpper"] - found["ratingLower"]) / (2 * 1.96)
                row["arena"] = dict(name=found["modelDisplayName"], votes=found["votes"])
    bridge = frontier["arena"].get("designArena") or {}
    design = design_board()[0] if "offset" in bridge else None
    if design:
        wd = frontier["arena"]["webdevFrontend"]
        stale = wd["snapshot"] != str(datetime.date.today())
        for row in rows:
            d, named = design_entry(design, row, rows)
            if not d:
                continue
            s, se = design_score(d, bridge)
            if "webdevFrontend" in row["results"]:
                row["designArena"] = dict(id=d["id"], battles=d["battles"], score=s, se=se, named=named)
            elif named and stale:
                elo = elo_for(s, wd)
                p = win(elo, wd["median"])
                row["results"]["webdevFrontend"] = elo
                row["results"]["webdevFrontendSe"] = se * win(wd["top"], wd["median"]) / (p * (1 - p) * math.log(10) / 400)
                row["arena"] = dict(name=d["id"], votes=d["battles"], designArena=True)
    for row in rows:
        for key in ARENA:
            if key in row["results"]:
                continue
            rank = EFFORTS.index(row["effort"]) if row["effort"] in EFFORTS else None
            mine = score_work(row["results"], frontier, row.get("bridged"))["coding"]
            sources = [r for r in rows if r["model"] == row["model"] and r.get("arena") and not r["arena"].get("scaled")
                       and r["effort"] in EFFORTS and rank is not None and EFFORTS.index(r["effort"]) > rank
                       and (score_work(r["results"], frontier, r.get("bridged"))["coding"] or {}).get("score")]
            if not mine or not mine["score"] or not sources:
                continue
            src = min(sources, key=lambda r: EFFORTS.index(r["effort"]))
            theirs = score_work(src["results"], frontier, src.get("bridged"))["coding"]
            board = frontier["arena"][key]
            base, base_se = part(src["results"], key, frontier)
            share = base * mine["score"] / theirs["score"]
            rel = math.sqrt((base_se / base) ** 2 + (mine["ci"] / Z90 / mine["score"]) ** 2
                            + (theirs["ci"] / Z90 / theirs["score"]) ** 2)
            elo = elo_for(share, board)
            p = win(elo, board["median"])
            row["results"][key] = elo
            row["results"][key + "Se"] = share * rel * win(board["top"], board["median"]) / (p * (1 - p) * math.log(10) / 400)
            row["results"]["scaled"] = 1
            row["arena"] = dict(src["arena"], scaled=True)
    return rows


def save(path, db):
    db["rows"].sort(key=lambda r: (r["model"], EFFORTS.index(r["effort"]) if r["effort"] in EFFORTS else 99))
    path.write_text(json.dumps(db, indent=2) + "\n")
    print(f"Wrote {path}: {len(db['rows'])} rows, frontier from {db['frontier']['rows']} current rows")


def main(args):
    db_path = SKILL / "templates" / "models.json"
    if "--db" in args:
        i = args.index("--db")
        db_path, args = Path(args[i + 1]), args[:i] + args[i + 2:]
    if not args:
        sys.exit(__doc__)
    command, args = args[0], args[1:]
    if command == "arena" and args:
        key = args[1] if len(args) > 1 else "webdevFrontend"
        if key not in ARENA_URL:
            sys.exit(f"{key}: not an arena board; use one of {', '.join(ARENA_URL)}")
        found = arena_ratings(flight(Path(args[0]).read_text()))
        if not found:
            sys.exit(f"{args[0]}: no ratings on the page; save the page source after the board has loaded")
        CACHE.mkdir(parents=True, exist_ok=True)
        path = CACHE / f"arena-{key}-{datetime.date.today()}.json"
        path.write_text(json.dumps(list(found.values())))
        print(f"Wrote {path}: {len(found)} entries")
        return
    data = leaderboard()
    if command == "find" and args:
        listed = {r["name"] for r in current(data["rows"])}
        for release in data["releases"].values():
            for name in release["names"]:
                if args[0].lower() in name.lower():
                    print(name + ("" if name in listed else " [not current]"))
        return
    db = json.loads(db_path.read_text())
    if command == "refresh":
        db["frontier"] = frontier(data)
        for row in db["rows"]:
            if row.get("source"):
                row.update(from_source(data, row["source"], db["frontier"]["costRatio"]))
                keep_bridged(row)
        with_arena(db["rows"], db["frontier"])
    elif command == "add" and len(args) >= 4:
        model, eff, provider, rest = args[0], args[1], args[2], args[3:]
        db.setdefault("frontier", frontier(data))
        ratio = db["frontier"]["costRatio"]
        if rest[0] == "--result":
            row = dict(model=model, effort=eff, provider=provider, source=None, **independent(rest[1:], ratio))
        else:
            row = dict(model=model, effort=eff, provider=provider, source=rest[0], **from_source(data, rest[0], ratio))
        db["rows"] = [r for r in db["rows"] if (r["model"], r["effort"]) != (model, eff)] + [row]
        with_arena(db["rows"], db["frontier"])
    else:
        sys.exit(__doc__)
    db["rated"] = str(datetime.date.today())
    save(db_path, db)


if __name__ == "__main__":
    main(sys.argv[1:])
