"use strict";

(() => {
  const el = id => document.getElementById(id);
  const node = (tag, text, className) => {
    const item = document.createElement(tag);
    if (text !== undefined) item.textContent = text;
    if (className) item.className = className;
    return item;
  };
  const data = window.GREAT_MINDS;
  if (!data || !Array.isArray(data.personas)) {
    el("count").textContent = "Catalog unavailable";
    el("results").textContent = "Run python3 scripts/gm.py reindex from the repository and reopen this page.";
    return;
  }
  const people = data.personas.filter(p => p.visibility === "public-cleared");
  const byId = new Map(people.map(p => [p.id, p]));
  const included = new Set(), excluded = new Set(), filters = new Map();
  const fields = {
    disciplines: "Disciplines", artifact_types: "Artifact types", activities: "Activities",
    thinking_approaches: "Thinking approaches", skills: "Skills", domains: "Domains",
    archetypal_roles: "Archetypal roles", maturity: "Research maturity"
  };
  const words = value => String(value ?? "").normalize("NFKD").replace(/\p{M}/gu, "")
    .toLowerCase().replace(/[^\p{L}\p{N}]+/gu, " ").trim();
  const pretty = value => String(value).replace(/[-_]+/g, " ");
  function values(p, key) {
    if (key === "skills") return (p.capabilities || []).map(c => c.skill);
    if (key === "maturity") return [p.maturity_label].filter(Boolean);
    return p[key] || [];
  }
  const docLink = (path, title) => {
    const a = node("a", title);
    const [file, anchor] = path.split("#");
    a.href = "../" + file.split("/").map(encodeURIComponent).join("/") + (anchor ? "#" + encodeURIComponent(anchor) : "");
    return a;
  };
  const action = (title, handler, label) => {
    const b = node("button", title);
    if (label) b.setAttribute("aria-label", label);
    b.addEventListener("click", handler);
    return b;
  };
  const announce = msg => { el("feedback").textContent = msg; };
  let limit = 12, suggestionIndex = 0, suggested = [];
  let currentResults = [];
  const indexed = people.map(p => {
    const name = words([p.name, p.id, p.qualified_id, ...p.aliases].join(" "));
    const tags = words([...Object.keys(fields).flatMap(k => values(p,k)), ...p.work_strengths].join(" "));
    return {p, name, tags, body: words(p.activation)};
  });

  function rank() {
    const query = words(el("search").value);
    const terms = [...new Set(query.split(" ").filter(Boolean))];
    const all = document.querySelector('input[name="match"]:checked').value === "all";
    const rows = [];
    for (const {p, name, tags, body} of indexed) {
      const facets = [...filters.values()].filter(({key,value}) => values(p,key).includes(value));
      if (filters.size && (all ? facets.length < filters.size : !facets.length)) continue;
      let score = 0;
      const hits = [];
      for (const term of terms) {
        const termScore = name.includes(term) ? 5 : tags.includes(term) ? 3 : body.includes(term) ? 1 : 0;
        if (termScore) {score += termScore; hits.push(term);}
      }
      if (terms.length && !hits.length) continue;
      if (query && words(p.name) === query) score += 25;
      rows.push({p, score, hits, facets});
    }
    return rows.sort((a,b) => b.facets.length - a.facets.length || b.hits.length - a.hits.length ||
      b.score - a.score || a.p.name.localeCompare(b.p.name, "en"));
  }
  function buildFilters() {
    for (const [key,label] of Object.entries(fields)) {
      const details = node("details"), group = node("fieldset"), legend = node("legend", label);
      const list = node("div", undefined, "facets-list");
      group.append(legend, list);
      const summary = node("summary", label);
      details.append(summary, group);
      const options = [...new Set(people.flatMap(p => values(p,key)))].sort();
      for (const value of options) {
        const wrap = node("label"), input = node("input");
        input.type = "checkbox";
        input.addEventListener("change", () => {
          const id = JSON.stringify([key,value]);
          if (input.checked) filters.set(id,{key,value}); else filters.delete(id);
          limit = 12; renderResults();
          summary.textContent = label + (list.querySelector("input:checked") ? " · selected" : "");
        });
        wrap.append(input, document.createTextNode(pretty(value))); list.append(wrap);
      }
      if (options.length) el("facets").append(details);
    }
  }

  // Original line symbols identify the broad subject alongside its written label.
  const symbols = [
    {name:"Design", term:/design|brand|visual|art direction|craft/, path:"M4 24 7 16 21 2 27 8 13 22ZM7 16l6 6M19 4l6 6M3 28h24"},
    {name:"Story", term:/story|film|writing|narrative|entertainment/, path:"M3 6h9l4 3 4-3h9v19h-9l-4 3-4-3H3ZM16 9v19M6 11h5m-5 5h6m8-5h5m-5 5h6"},
    {name:"Technology", term:/engineer|software|comput|technology|systems/, path:"M10 8h12v16H10zM13 4v4m6-4v4m-6 16v4m6-4v4M5 12h5m-5 7h5m12-7h5m-5 7h5"},
    {name:"Strategy", term:/market|strategy|business|position|leadership/, path:"M4 26V6m0 20h24M8 21l6-8 5 3 8-11m-7 0h7v7"},
    {name:"Human experience", term:/ux|human|accessib|usability|interaction/, path:"M4 16q12-18 24 0-12 18-24 0zM20 16a4 4 0 1 1-8 0 4 4 0 1 1 8 0"},
    {name:"Practice", term:/.*/, path:"M16 3 28 10 16 17 4 10ZM4 16l12 7 12-7M4 22l12 7 12-7"}
  ];
  function glyph(p) {
    const subject = symbols.find(s => s.term.test(words(p.domains.join(" "))));
    const wrap = node("div", undefined, "glyph");
    wrap.setAttribute("aria-hidden","true");
    wrap.dataset.subject = subject.name;
    const svg = document.createElementNS("http://www.w3.org/2000/svg","svg");
    svg.setAttribute("viewBox","0 0 32 32"); svg.setAttribute("fill","none"); svg.setAttribute("stroke","currentColor");
    svg.setAttribute("stroke-width","2"); svg.setAttribute("stroke-linejoin","round");
    const path = document.createElementNS(svg.namespaceURI,"path"); path.setAttribute("d",subject.path);
    svg.append(path); wrap.append(svg); return wrap;
  }
  function selectionButton(p, state) {
    const set = state === "include" ? included : excluded;
    const active = set.has(p.id);
    const label = state === "include" ? (active ? "Included" : "Include") : (active ? "Excluded" : "Exclude");
    const b = action(label, () => change(p.id,state,b), label + " " + p.name);
    b.dataset.key = p.id + "-" + state;
    b.setAttribute("aria-pressed",String(active)); return b;
  }
  function card({p,hits,facets}) {
    const box = node("article", undefined, "card"), content = node("div");
    content.append(node("h3",p.name,"persona-name"),node("div",p.domains.map(pretty).join(" · "),"category"),node("p",p.activation));
    const chips = node("div", undefined,"chips");
    for (const strength of p.work_strengths.slice(0,3)) chips.append(node("span",strength,"chip"));
    content.append(chips);
    if (facets.length || hits.length) content.append(node("p","Matched " + [...facets.map(f => pretty(f.value)),...hits].join(", "),"category"));
    const coverage = node("details");
    coverage.append(node("summary","Research coverage" + (p.maturity_label ? " · " + pretty(p.maturity_label) : "")),
      node("p",p.source_coverage || p.status));
    const metadata = node("div");
    for (const c of p.capabilities || []) {
      metadata.append(node("p",[pretty(c.skill),c.strength,c.reason,c.limitation].filter(Boolean).join(" · ")));
    }
    if (metadata.childElementCount) coverage.append(metadata);
    for (const c of p.connections || []) {
      const other = byId.get(c.persona);
      if (!other) continue;
      const row = node("p");
      row.append(docLink(other.path, pretty(c.kind) + " · " + other.name),document.createTextNode(" — " + c.reason));
      coverage.append(row);
    }
    const actions = node("div",undefined,"card-actions");
    actions.append(selectionButton(p,"include"),selectionButton(p,"exclude"),docLink(p.path,"Full dossier ↗"));
    content.append(coverage,actions); box.append(glyph(p),content); return box;
  }
  function renderResults() {
    currentResults = rank();
    suggestWorkflows();
    refreshSuggestions();
    el("count").textContent = currentResults.length + (currentResults.length === 1 ? " perspective" : " perspectives");
    el("filter-count").textContent = filters.size ? "· " + filters.size + " selected" : "";
    el("reset").disabled = !(filters.size || el("search").value);
    el("results").replaceChildren(...currentResults.slice(0,limit).map(card));
    if (!currentResults.length) el("results").append(node("p","No perspectives match. Clear a filter or try a broader search."));
    el("more").hidden = limit >= currentResults.length;
  }
  function change(id, mode, trigger) {
    const set = mode === "include" ? included : excluded;
    if (mode === "remove" || set.has(id)) {included.delete(id); excluded.delete(id);}
    else if (mode === "include" && included.size >= 5) {
      const msg = "Your team already has five perspectives. Remove one to add " + byId.get(id).name + ".";
      announce(msg); el("inline-status").textContent = msg; return;
    } else {
      included.delete(id); excluded.delete(id); set.add(id);
    }
    const inCards = trigger && el("results").contains(trigger);
    const anchor = trigger?.dataset.key;
    const nextFocus = el("suggestion").contains(trigger) ? el("next") : el("preset");
    renderResults(); renderTeam();
    const status = byId.get(id).name + (included.has(id) ? " included." : excluded.has(id) ? " excluded." : " cleared.");
    announce(status); el("inline-status").textContent = status;
    const restored = inCards && anchor ? el("results").querySelector('[data-key="' + anchor + '"]') : nextFocus;
    restored?.focus({preventScroll:true});
  }
  function renderTeam() {
    document.querySelector('label[for="preset"]').textContent = included.size ? "Replace with a suggested team" : "Start with a suggested team";
    el("roster-title").textContent = "Included · " + included.size + " of 5";
    el("nav-count").textContent = included.size;
    el("excluded-title").textContent = "Excluded · " + excluded.size;
    for (const [id,set] of [["included",included],["excluded",excluded]]) {
      const list = el(id); list.replaceChildren();
      for (const pid of set) {
        const p = byId.get(pid), li = node("li");
        const b = action("Remove",() => change(pid,"remove",b),"Remove " + p.name + " from " + id);
        li.append(docLink(p.path,p.name),b); list.append(li);
      }
      if (!set.size) list.append(node("li",id === "included" ? "Choose a suggested team or include a perspective." : "No exclusions.","empty"));
    }
    el("copy").disabled = el("export").disabled = !included.size;
    el("manual-copy").hidden = true;
  }
  function refreshSuggestions() {
    const seeds = included.size ? [...included] : currentResults.slice(0,1).map(row => row.p.id);
    const ordered = seeds.flatMap(id => (byId.get(id).connections || []).filter(c => c.kind === "unexpected")
      .map(c => ({p:byId.get(c.persona),reason:byId.get(id).name + " · " + c.reason})));
    const domains = new Set(seeds.flatMap(id => byId.get(id).domains));
    for (const p of people) {
      if (!p.domains.some(d => domains.has(d))) ordered.push({p,reason:"Explore " + p.domains.map(pretty).join(", ") + "."});
    }
    const seen = new Set([...seeds,...excluded]);
    suggested = ordered.filter(({p}) => {
      if (!p || seen.has(p.id)) return false;
      seen.add(p.id);return true;
    });
    suggestionIndex = 0; drawSuggestion();
  }
  function drawSuggestion() {
    const target = el("suggestion"); target.replaceChildren();
    el("next").disabled = suggested.length < 2;
    if (!suggested.length) {target.textContent = "No further perspectives available."; return;}
    const {p,reason} = suggested[suggestionIndex];
    target.append(docLink(p.path,p.name),node("p",reason),node("p",p.activation),selectionButton(p,"include"));
  }
  function reviewPrompt() {
    const team = data.teams.find(t => t.id === el("preset").value);
    const lines = ["Use Great Minds to review " + (el("brief").value.trim() || "[artifact and decision]") + ".",
      "Read RUN.md and the full dossiers for this exact team:",
      ...[...included].map(id => "- " + byId.get(id).name + " (" + byId.get(id).path + ")")];
    if (excluded.size) lines.push("Exclude " + [...excluded].map(id => byId.get(id).name).join(", ") + ".");
    if (team) lines.push("Suggested workflow for this panel: " + team.workflow + ". Select applicable methods from " + [...team.methods,...team.techniques].join(", ") + ".");
    lines.push("Use the authorized artifact and context. Preserve working strengths, explain consequential trade-offs, and propose a verifiable next step. Identify missing evidence and source limits.");
    return lines.join("\n");
  }
  function packetCommand() {
    const team = data.teams.find(t => t.id === el("preset").value);
    const command = ["python3", "scripts/gm.py", "packet"];
    if (!team) return [...command, "--personas", [...included].join(",")].join(" ");
    command.push("--team", team.id);
    const added = [...included].filter(id => !team.personas.includes(id));
    const omitted = team.personas.filter(id => !included.has(id));
    if (added.length) command.push("--include", added.join(","));
    if (omitted.length) command.push("--exclude", omitted.join(","));
    return command.join(" ");
  }
  function suggestWorkflows() {
    const target = el("suggested-workflows");
    target.replaceChildren();
    const query = words(el("search").value);
    if (!query && !filters.size) return;
    const shortlist = new Set(currentResults.slice(0,3).map(row => row.p.id));
    const teams = data.teams.map(team => {
      const direct = team.keywords.filter(k => query && (" " + query + " ").includes(" " + words(k) + " ")).length;
      const members = team.personas.filter(id => shortlist.has(id)).length;
      return {team,score:direct*5+members};
    }).filter(r => r.score).sort((a,b) => b.score-a.score || a.team.id.localeCompare(b.team.id));
    if (!teams.length) return;
    const list = node("details");
    list.append(node("summary","Suggested panels"));
    for (const {team} of teams.slice(0,3)) {
      const title = included.size ? "Replace team with " + team.purpose : team.purpose;
      const button = action(title, () => {
        el("preset").value = team.id;
        el("preset").dispatchEvent(new Event("change"));
        el("builder").focus();
      });
      list.append(button);
    }
    target.append(list);
  }
  for (const t of data.teams) {
    const option = node("option",t.purpose);option.value=t.id;el("preset").append(option);
  }
  el("preset").addEventListener("change",() => {
    const t = data.teams.find(t => t.id === el("preset").value);
    included.clear();
    if (t) for (const id of t.personas) if (byId.has(id) && !excluded.has(id)) included.add(id);
    const area = el("workflow"); area.replaceChildren();
    if (t) {
      area.append(docLink(t.workflow, "Workflow · " + pretty(t.workflow.split("#")[1])), node("p","Relevant methods"));
      t.methods.forEach(path => area.append(docLink(path,pretty(path.split("/").pop().replace(".md","")).toLowerCase()),node("br")));
    }
    renderResults(); renderTeam(); announce("Team updated.");
  });
  el("copy").addEventListener("click",async () => {
    const text = reviewPrompt();
    try {
      await navigator.clipboard.writeText(text);announce("Review prompt copied.");
    } catch {
      const field = el("manual-copy");field.hidden=false;field.value=text;field.focus();field.select();
      announce("Prompt selected. Use your device’s Copy command.");
    }
  });
  el("export").addEventListener("click",() => {
    const text = JSON.stringify({team:el("preset").value || null, include:[...included], exclude:[...excluded],
      brief:el("brief").value.trim(), packet_command:packetCommand(), prompt:reviewPrompt()},null,2) + "\n";
    const href=URL.createObjectURL(new Blob([text],{type:"application/json"}));
    const a=node("a");a.href=href;a.download="great-minds-team.json";a.click();
    setTimeout(() => URL.revokeObjectURL(href),1000);announce("Team JSON prepared for download.");
  });
  el("next").addEventListener("click",() => {suggestionIndex=(suggestionIndex+1)%suggested.length;drawSuggestion();});
  el("brief").addEventListener("input",() => {el("manual-copy").hidden=true;});
  el("search").addEventListener("input",() => {limit=12;renderResults();});
  document.querySelectorAll('input[name="match"]').forEach(input => input.addEventListener("change",() => {limit=12;renderResults();}));
  el("reset").addEventListener("click",() => {
    el("search").value="";filters.clear();el("facets").replaceChildren();buildFilters();limit=12;renderResults();el("search").focus();
  });
  el("more").addEventListener("click",() => {
    const next=limit;limit += 12;renderResults();el("results").children[next]?.querySelector("summary")?.focus();
  });
  buildFilters(); renderResults(); renderTeam();
})();
