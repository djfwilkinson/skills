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
    setAttribute(key, value) { this[key] = value; }, focus() {}, querySelectorAll() { return []; },
    querySelector(key) { return key === "[data-progress]" ? (elements.progress ??= element()) : null; }
  });
  const document = { ...element(), getElementById(id) { return elements[id] ??= element(); } };
  const ctx = vm.createContext({
    document, window: { ...element(), webkit: { messageHandlers: { ledger: bridge } } },
    innerWidth: 1280, URL, URLSearchParams, AbortSignal, Event,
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

test("each decision option has its own row and shared effects sit outside the list", () => {
  const { js, update, elements } = load();
  const a = row("a", null, null);
  const section = {
    heading: "5. Changed terms",
    body: "5a (recommended): Keep the draft. Explain the cost. 5b: Review new terms. Recheck charges. Neither option starts a new application."
  };
  a.asks[0].detail.ask.sections = [section];
  update([a]);
  const html = elements.reader.innerHTML;
  assert.match(html, /<li><strong>5a \(recommended\):<\/strong> Keep the draft\. Explain the cost\.<\/li>/);
  assert.match(html, /<li><strong>5b:<\/strong> Review new terms\. Recheck charges\.<\/li><\/ol><p class="sharedNote">Neither option/);
  assert.doesNotMatch(html, /data-example="5[ab]"/);
  assert.equal(section.items, undefined);

  // The standalone page must work from disk, so it carries its own copy of the parser.
  const detail = readFileSync(`${__dirname}/../templates/ask-detail.html`, "utf8");
  const parser = detail.slice(detail.indexOf("function decisionSection("), detail.indexOf("const renderSection ="));
  const standalone = vm.runInNewContext(`(${parser.trim()})`);
  for (const body of [section.body, "A: One. B: Two. Both work.", "12a: One. 12b: Two. 12c: Three."]) {
    const parsed = standalone({body});
    assert.equal(JSON.stringify(parsed), js(`JSON.stringify(decisionSection({body:${JSON.stringify(body)}}))`));
    assert.equal(parsed.items.length, body.includes("12c") ? 3 : 2);
  }
  for (const body of ["5a: Only one choice.", "5a: One. 6b: Another.", "Reply 5a 6b 7a.", "Use A: here and B: there."]) {
    assert.equal(standalone({body}).body, body);
  }
});

test("structured options preserve labels, escaping and complete replies", () => {
  const { update, elements } = load();
  const a = row("a", null, null);
  a.asks[0].detail.ask.sections = [{
    heading: "Decision", body: "Choose one.",
    items: [{label:"A (recommended)", text:"First", detail:"<detail>", reply:"a"},
            {label:"B", text:"Second", reply:"not a complete reply"}],
    note: "Both keep <data>."
  }];
  update([a]);
  const html = elements.reader.innerHTML;
  assert.match(html, /<ol class="alternatives" aria-label="Decision"><li><button class="option" data-example="a"/);
  assert.match(html, /&lt;detail&gt;/);
  assert.match(html, /<li><strong>B:<\/strong> Second<\/li><\/ol><p class="sharedNote">Both keep &lt;data&gt;\./);
  assert.doesNotMatch(html, /data-example="not a complete reply"/);
});

test("numbered choices build an editable draft without needing combination examples", () => {
  const { js, update, elements } = load();
  const a = row("a", null, "first");
  const ask = a.asks[0].detail.ask;
  ask.sections = ["5","6","7"].map(questionId => ({
    questionId, heading:`${questionId}. Choose`,
    items:[{answer:questionId+"a", text:"First", recommended:questionId!=="7"}, {answer:questionId+"b", text:"Second"}]
  }));
  ask.expectedReply.examples = ["detail 5"];
  update([a]);
  assert.equal(elements.reader.innerHTML.match(/data-pick=/g).length, 6);
  assert.equal(elements.reader.innerHTML.match(/data-custom=/g).length, 3);
  assert.equal(elements.progress.textContent, "0 of 3 selected");
  const plan = js("choicePlan(active().detail.ask.sections,active().type,[])");
  const buttons = ["5a","5b","6a","6b","7a","7b"].map(pick => ({
    dataset:{pick}, setAttribute(key,value){ this[key]=value; }
  }));
  const fill = {}, output = {};
  const inputs = ["5","6","7"].map(custom=>({dataset:{custom}}));
  const root = {querySelectorAll:key=>key==="[data-custom]"?inputs:buttons,querySelector:key=>key==="[data-fill]"?fill:output};
  const field = elements.reply;
  field.dispatchEvent = e => { field[e.type](); js("draftChanged()"); };
  js("bindChoices")(root,field,plan);
  buttons[3].onclick();
  buttons[1].onclick();
  assert.equal(field.value,"5b 6b");
  assert.equal(js("drafts.get(state.active)"),"5b 6b");
  field.value += "\nKeep the old draft.";
  buttons[0].onclick();
  assert.equal(field.value,"5a 6b\nKeep the old draft.");
  assert.equal(buttons[1]["aria-pressed"],"false");
  buttons[0].onclick();
  assert.equal(field.value,"6b\nKeep the old draft.");
  fill.onclick();
  assert.equal(field.value,"5a 6b\nKeep the old draft.");
  assert.equal(output.textContent,"2 of 3 selected · 5a 6b");
  assert.equal(fill.disabled,true);
  field.value = "5b 6a 7b\nMy notes";
  field.dispatchEvent(new Event("input"));
  assert.equal(buttons[5]["aria-pressed"],"true");
  assert.equal(js('replyText(active(),$("reply").value)'),"RUN-a T-001-DIS: 5b 6a 7b\nMy notes");
  inputs[1].value="Keep the draft.\n7: Discuss this later.";
  inputs[1].oninput();
  assert.equal(buttons[2]["aria-pressed"],"false");
  assert.equal(output.textContent,"3 of 3 selected · 5b 6 (custom) 7b");
  assert.equal(field.value,"5b 7b\n6: Keep the draft.\n  7: Discuss this later.\nMy notes");
  buttons[1].onclick();
  fill.onclick();
  assert.equal(field.value,"5a 7b\n6: Keep the draft.\n  7: Discuss this later.\nMy notes");
  inputs[0].value="A different price";
  inputs[0].oninput();
  assert.equal(js("drafts.get(state.active)"),"7b\n5: A different price\n6: Keep the draft.\n  7: Discuss this later.\nMy notes");
  field.value="5: My edit\n6: Another edit\nMy notes";
  field.dispatchEvent(new Event("input"));
  assert.equal(inputs[0].value,"My edit");
  assert.equal(inputs[1].value,"Another edit");
  buttons[0].onclick();
  assert.equal(inputs[0].value,"");
  inputs[1].value="  ";
  inputs[1].oninput();
  assert.equal(field.value,"5a\nMy notes");
  assert.equal(fill.disabled,false);
  a.asks[0].presentedAt = "second";
  update([a]);
  assert.equal(js("drafts.size"),0);
});

test("existing lettered rounds can mix choices, but ambiguous labels stay plain", () => {
  const { js, update, elements } = load();
  const a = row("a", null, null);
  const ask = a.asks[0].detail.ask;
  ask.sections = [5,6,7,8,9].map(id => ({
    heading:`${id}. Choose`, body:`${id}a (recommended): First. ${id}b: Second. Both work.`
  }));
  ask.expectedReply.examples = ["recs","accept","5a 6a 7a 8a 9a","accept, except 8b","detail 9"];
  update([a]);
  assert.equal(elements.reader.innerHTML.match(/data-pick=/g).length,10);
  assert.equal(elements.reader.innerHTML.match(/data-custom=/g).length,5);
  assert.doesNotMatch(elements.reader.innerHTML,/data-example="(?:accept|recs|5a)/);
  assert.match(elements.reader.innerHTML,/data-example="detail 9"/);
  const make = js("choicePlan");
  const sections = ask.sections.map(js("decisionSection"));
  const plan = make(sections,"Discuss/Gather Inputs",ask.expectedReply.examples);
  assert.equal(["9b","5b","8b","fill"].reduce(plan.change,""),"5b 6a 7a 8b 9b");
  assert.equal(make(sections,"Human Task",ask.expectedReply.examples),null);
  assert.equal(make(sections,"Discuss",[]),null);
  assert.equal(make([sections[0],sections[0]],"Discuss",ask.expectedReply.examples),null);
  assert.equal(make([{questionId:"1",items:[{answer:"1a"},{answer:"2b"}]}],"Discuss",[]),null);
  assert.equal(plan.change("Please explain 5b.","6a"),"6a\nPlease explain 5b.");
});

test("both self-contained renderers use the same choice logic", () => {
  const detail = readFileSync(`${__dirname}/../templates/ask-detail.html`, "utf8");
  const block = html => html.match(/function choicePlan\([\s\S]*?\/\/ End shared picker\./)[0].replace(/^ +/gm,"");
  assert.equal(block(detail),block(source));
  for (const [,script] of detail.matchAll(/<script>([\s\S]*?)<\/script>/g)) new vm.Script(script);
});

test("standalone pages copy selected answers only while presented", async () => {
  const html = readFileSync(`${__dirname}/../templates/ask-detail.html`, "utf8");
  const renderer = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)][1][1];
  for (const state of ["upcoming","answered","withdrawn","presented"]) {
    const nodes = [], ids = {}, copied = [];
    function createElement(tag) {
      const listeners = {};
      const node = {tag, dataset:{}, value:"", classList:{add(){}},
        append(){}, replaceChildren(){}, insertBefore(){}, setAttribute(){},
        addEventListener(name, fn){ (listeners[name] ??= []).push(fn); },
        dispatchEvent(e){ for(const fn of listeners[e.type])fn(e); }
      };
      nodes.push(node);
      return node;
    }
    const document = {createElement, createTextNode:String, getElementById:id=>ids[id] ??= createElement("div"),
      querySelectorAll:key=>nodes.filter(n=>key==="[data-custom]"?n.dataset.custom:n.dataset.pick),
      querySelector:key=>nodes.find(n=>(key==="[data-progress]"?"progress":"fill") in n.dataset)
    };
    const askPageData = {presentation:{state},run:{code:"RUN-A"},ticket:{id:"T-001-DIS",type:"Discuss"},
      ask:{sections:[{questionId:"2",items:[{answer:"2a",text:"First"},{answer:"2b",text:"Second"}]}]}};
    vm.runInNewContext(renderer, {askPageData, document, Event, URL, location:new URL("file:///ask.html"),
      window:{isSecureContext:true}, navigator:{clipboard:{writeText:v=>copied.push(v)}},
      console:{error(message,error){throw error;}}
    });
    const choices = document.querySelectorAll();
    const custom = document.querySelectorAll("[data-custom]");
    assert.equal(ids["expected-reply"].hidden, state!=="presented");
    assert.equal(choices.length,state==="presented"?2:0);
    assert.equal(custom.length,state==="presented"?1:0);
    if (state!=="presented") continue;
    const copy = nodes.find(n=>n.textContent==="Copy to chat");
    assert.equal(copy.disabled,true);
    choices[1].onclick();
    assert.equal(copy.disabled,false);
    assert.deepEqual(copied,[]);
    await copy.onclick();
    assert.deepEqual(copied,["RUN-A T-001-DIS: 2b"]);
    custom[0].value="Neither. Wait until Friday.";
    custom[0].oninput();
    await copy.onclick();
    assert.equal(copied[1],"RUN-A T-001-DIS: 2: Neither. Wait until Friday.");
    custom[0].value="";
    custom[0].oninput();
    assert.equal(copy.disabled,true);
  }
});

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

test("native run management follows explicit folder selection, not the active ask", () => {
  const selected = [];
  const {js, update} = load({postMessage: m => selected.push([m.action,m.key])});
  const a = row("a", null, "first"), stale = row("old", null, "old");
  stale.run.stale = true;
  update([a,stale]);
  js("openAsk(uid(active()))");
  assert.equal(js("window.ledgerRunKey()"), "");
  assert.deepEqual(selected, []);
  js('openRun("old"); openRun(""); openRun("a")');
  a.run.archivedAt = "now";
  update([a,stale]);
  assert.deepEqual(selected,[["selection","old"],["selection",""],["selection","a"],["selection",""]]);
  assert.equal(js("window.ledgerRunKey()"), "");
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
  assert.match(elements.list.innerHTML, /Run purpose[\s\S]*Needs a reply[\s\S]*data-ask=/);
  assert.doesNotMatch(elements.list.innerHTML, /Show asks/);
});

test("stale runs show their own counts and asks without adding them to All runs", () => {
  const { js, update, elements } = load();
  const a = row("quiet", null, null);
  a.asks = [];
  a.run.stale = true;
  const b = row("old", "2026-12-01", "2026-12-01");
  b.run.stale = true;
  b.asks.push({id: "T-002", presentation: "upcoming", action: "Old upcoming ask"});
  b.history.push({id:"T-003", presentation:"answered", action:"Old reply"});
  update([a, b]);
  assert.match(elements.folders.innerHTML, /Stale · 2[\s\S]*data-run="old"[\s\S]*aria-label="1 pending ask">1/);
  assert.equal(elements.folders.innerHTML.match(/class="count"/g).length, 1);
  assert.doesNotMatch(elements.folders.innerHTML, /Old upcoming ask/);
  assert.doesNotMatch(elements.list.innerHTML, /data-ask=|Old upcoming ask|Old reply/);
  assert.equal(js("document.title"), "Action ledger");
  js('state.list=false; openRun("old")');
  assert.equal(elements.list.hidden, false);
  assert.equal(js("inbox().length"), 1);
  assert.equal(js("active().key"), "old");
  assert.match(elements.list.innerHTML, /data-ask=[\s\S]*Old upcoming ask[\s\S]*Old reply/);
  assert.match(elements.reader.innerHTML, /Copy to chat/);
  assert.equal(js("live.length"), 0);
  js('openRun("")');
  assert.equal(js("inbox().length"), 0);
  assert.doesNotMatch(elements.list.innerHTML, /data-ask=|Old upcoming ask|Old reply/);
  a.run.stale = false;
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
  js('openRun("old")');
  assert.match(elements.reader.innerHTML, />draft<\/textarea>/);
  b.run.stale = false;
  update([a, b]);
  b.run.stale = true;
  update([a, b]);
  assert.equal(js("active().key"), "old");
  assert.equal(js("live.length"), 0);
  assert.match(elements.reader.innerHTML, />draft<\/textarea>/);
});
