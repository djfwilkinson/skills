// Run with node --test. No packages or live ledger required.
const { test } = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const vm = require("node:vm");
const html = readFileSync(`${__dirname}/../templates/ask-index.html`, "utf8");
const source = html.match(/<script>([\s\S]*?)<\/script>/)[1];

function load(bridge) {
  const elements = {};
  const requests = [];
  const element = () => ({
    dataset: {}, value: "", hidden: false,
    addEventListener(name, fn) { this[name] = fn; },
    setAttribute() {}, focus() {}, querySelectorAll() { return []; }, querySelector() { return null; }
  });
  const document = { ...element(), getElementById(id) { return elements[id] ??= element(); } };
  const ctx = vm.createContext({
    document, window: { ...element(), webkit: { messageHandlers: { ledger: bridge } } },
    innerWidth: 1280, URL, URLSearchParams, AbortSignal,
    location: new URL(bridge?"file:///Resources/templates/ask-index.html":"http://127.0.0.1:47391/"), console,
    fetch: url => { requests.push(url); return new Promise(() => {}); }, setTimeout() {}, clearTimeout() {}, setInterval() {}
  });
  vm.runInContext(source, ctx);
  return { elements, requests, js: expr => vm.runInContext(expr, ctx), update(rows) { ctx.rows = rows; ctx.receive(rows); } };
}

function row(key, updatedAt, presentedAt) {
  return {
    key, run: { id: key, name: key, code: "RUN-" + key, updatedAt },
    asks: [{ id: "T-001-DIS", action: "Check <total>", type: "Discuss", presentation: "presented",
      presentedAt, hasPage: true, checks: [], detail: { ask: {
        resources: [{ href: "../mocks/page.html", label: "Mock" }],
        sections: [{ heading: "Decision", items: ["Compare costs"] }],
        expectedReply: { examples: ["a", "b"] }
      } } }], history: []
  };
}

test("bundled inbox uses native snapshots and local review links without HTTP", async () => {
  const messages = [];
  const { js, update, elements, requests } = load({postMessage: m => messages.push(m.action)});
  const a = row("a", "2026-12-16", "2026-12-17");
  a.asks[0].detail.ask.resources.push({href:"http://127.0.0.1:47400/r/a/mocks/other.html",label:"Other"});
  update([a]);
  assert.match(elements.reader.innerHTML, /ledger:\/\/local\/r\/a\/mocks\/page.html/);
  assert.match(elements.reader.innerHTML, /ledger:\/\/local\/r\/a\/mocks\/other.html/);
  assert.match(elements.reader.innerHTML, /ledger:\/\/local\/r\/a\/tickets\/T-001-DIS.md/);
  await js("refresh()");
  await js('copy("answer")');
  assert.deepEqual(messages, ["refresh","copy"]);
  assert.deepEqual(requests, []);
  assert.deepEqual(load().requests, ["/runs"]);
});

test("identity, independent order, review links and reply routing", () => {
  const { js, update, elements } = load();
  const a = row("a", "2026-12-16", "2026-12-17");
  const b = row("b", "2026-12-17", "2026-12-16");
  update([a, b]);
  assert.equal(js("sortedRuns()[0].key"), "b");
  assert.equal(js("active().key"), "a");
  assert.match(elements.reader.innerHTML, /http:\/\/127.0.0.1:47391\/r\/a\/mocks\/page.html/);
  assert.match(elements.list.innerHTML, /&lt;total&gt;/);
  assert.equal(js('replyText(active(),"T-001-DIS: yes")'), "RUN-a T-001-DIS: yes");
  js('state.asks="old"; $("reply").value="only for a"; draftChanged(); openRun("b")');
  assert.equal(js("window.ledgerRunKey()"), "b");
  assert.equal(js("drafts.get(state.active)"), undefined);
  js('openRun("")');
  assert.equal(js("inbox()[0].key"), "b");
  assert.equal(js("drafts.get(state.active)"), "only for a");
  a.asks[0].presentedAt = "2026-12-18";
  update([a, b]);
  assert.equal(js("drafts.size"), 0);
});

test("checks, archives, quiet runs, upcoming asks and narrow navigation", () => {
  const { js, update, elements } = load();
  const a = row("a", null, "2026-12-17");
  a.asks[0].checks = [{id: "T-009-REV", status: null}];
  update([a]);
  assert.match(elements.reader.innerHTML, /Status unavailable/);
  assert.match(elements.reader.innerHTML, /provisional/);
  a.asks[0].presentation = "upcoming";
  update([a]);
  assert.equal(js("live.length"), 0);
  assert.doesNotMatch(elements.reader.innerHTML, /Copy to chat/);
  a.asks = [];
  a.run.looksComplete = true;
  update([a]);
  js('openRun("a")');
  assert.match(elements.reader.innerHTML, /Archive run/);
  a.run.archivedAt = "2026-12-18";
  update([a]);
  assert.match(elements.folders.innerHTML, /Archived runs/);
  assert.equal(js("state.scope"), "");
  js('innerWidth=380; togglePane("folders")');
  assert.equal(elements.folders.hidden, false);
  js('togglePane("list")');
  assert.equal(elements.list.hidden, false);
});

test("purpose is scoped to the selected run, including quiet and stale runs", () => {
  const { js, update, elements } = load();
  const a = row("a", null, null);
  const b = row("b", null, null);
  a.run.purpose = "Review <checkout> & totals.";
  b.asks = [];
  update([a, b]);
  assert.doesNotMatch(elements.list.innerHTML, /Run purpose/);
  js('openRun("a")');
  assert.match(elements.list.innerHTML, /Review &lt;checkout&gt; &amp; totals\.[\s\S]*Needs a reply/);
  js('openRun("b")');
  assert.doesNotMatch(elements.list.innerHTML, /Run purpose|checkout/);
  b.run.purpose = "Choose a plan.";
  update([a, b]);
  assert.match(elements.list.innerHTML, /Choose a plan\.[\s\S]*No asks/);
  a.run.stale = true;
  update([a, b]);
  js('openRun("a")');
  assert.match(elements.list.innerHTML, /Run purpose[\s\S]*Show asks/);
  assert.doesNotMatch(elements.list.innerHTML, /data-ask=/);
});

test("stale runs stay out of All runs and reveal asks only on request", () => {
  const { js, update, elements } = load();
  const a = row("quiet", null, null);
  a.asks = [];
  const b = row("old", "2026-12-01", "2026-12-01");
  b.run.stale = true;
  b.asks.push({id: "T-002", presentation: "upcoming", action: "Old upcoming ask"});
  update([a, b]);
  assert.match(elements.folders.innerHTML, /Stale · 1[\s\S]*data-run="old"/);
  assert.doesNotMatch(elements.folders.innerHTML, /class="count"|Old upcoming ask/);
  assert.doesNotMatch(elements.list.innerHTML, /data-ask=|Old upcoming ask/);
  assert.equal(js("document.title"), "Action ledger");
  js('openRun("old")');
  assert.match(elements.list.innerHTML, /Show asks/);
  assert.equal(js("inbox().length"), 0);
  js('openRun("old", true)');
  assert.equal(js("active().key"), "old");
  assert.match(elements.list.innerHTML, /Old upcoming ask/);
  assert.equal(js("live.length"), 0);
  js('openRun("")');
  assert.equal(js("inbox().length"), 0);
  b.run.stale = false;
  update([a, b]);
  assert.equal(js("active().key"), "old");
  assert.match(elements.folders.innerHTML, /data-run="old"[^>]*>[\s\S]*?aria-label="1 pending ask">1/);
  assert.doesNotMatch(elements.folders.innerHTML, /Stale ·|>0<\/span>/);
  js('$("reply").value="draft"; draftChanged()');
  b.run.stale = true;
  update([a, b]);
  assert.equal(js("active()"), undefined);
  assert.doesNotMatch(elements.reader.innerHTML, /Copy to chat/);
  assert.equal(js("drafts.size"), 1);
});
