{
// Shared scripts for PantryRank inner pages. Data comes from data.js (window.PR).
const D = window.PR || {items: [], bands: []};
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const money = v => "£" + v.toFixed(2);
const byId = Object.fromEntries(D.items.map(x => [x.id, x]));
const root = document.body.dataset.root || "";
const store = {
  get(k, d) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }
};

// ---------- aisle table: sort, filter by shop, hide unavailable ----------
const table = $("#rank");
if (table) {
  const tbody = $("tbody", table);
  const rows = $$("tr", tbody);
  const shops = new Set();
  const sortSel = $("#sort"), hide = $("#hideoos");
  const keyOf = {gpp: r => -+r.dataset.gpp, kg: r => +r.dataset.kg, shelf: r => +r.dataset.shelf, pork: r => -+r.dataset.pork};
  function apply() {
    const k = keyOf[sortSel.value] || keyOf.gpp;
    const on = $$(".chip[aria-pressed=true]").map(b => b.dataset.shop);
    let n = 0;
    rows.slice().sort((a, b) => k(a) - k(b)).forEach(r => {
      const show = (!on.length || on.includes(r.dataset.shop)) && !(hide.checked && r.dataset.oos === "1");
      r.hidden = !show;
      if (show) $(".c-rank", r).textContent = ++n;
      tbody.appendChild(r);
    });
    $("#count").textContent = n + (n === 1 ? " sausage" : " sausages");
  }
  $$(".chip").forEach(b => b.addEventListener("click", () => { b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") !== "true"); apply(); }));
  sortSel.addEventListener("change", apply);
  hide.addEventListener("change", apply);
  apply();
}

// ---------- compare up to three ----------
const cmp = $("#cmp");
if (cmp) {
  const opts = D.items.slice().sort((a, b) => a.name.localeCompare(b.name))
    .map(x => `<option value="${x.id}">${esc(x.name)} (${esc(x.shop)})</option>`).join("");
  const first = (location.hash || "").slice(1);
  const picks = [byId[first] ? first : D.items[0].id, D.items[Math.floor(D.items.length / 2)].id, D.items[D.items.length - 1].id];
  const maxG = Math.max(...D.items.map(x => x.gpp));
  cmp.innerHTML = picks.map((id, i) => `<div class="card"><label class="small" for="s${i}">Product ${i + 1}</label>
    <select id="s${i}"><option value="">Choose a sausage</option>${opts}</select><div class="out" id="o${i}"></div></div>`).join("");
  const draw = i => {
    const x = byId[$("#s" + i).value], o = $("#o" + i);
    if (!x) { o.innerHTML = '<p class="empty">Pick a sausage to compare.</p>'; return; }
    o.innerHTML = `<h3 style="margin-top:14px"><a href="${root}p/${x.id}.html">${esc(x.name)}</a></h3>
      <p class="small">${esc(x.shop)} · ${x.packG}g · ${x.pork}% pork · ${money(x.price)}</p>
      <p style="margin-top:12px"><span class="g g${x.grade}">${x.grade} – ${x.word}</span></p>
      <p class="stat" style="font-size:44px;margin-top:12px">${money(x.kg)}<small> /kg of pork</small></p>
      <div class="bar" style="width:${Math.round(100 * x.gpp / maxG)}%;background:var(--bar${x.grade})"></div>
      <p class="small"><b>${x.gpp}g</b> of pork for each £1</p>`;
  };
  picks.forEach((id, i) => { const s = $("#s" + i); s.value = id; s.addEventListener("change", () => draw(i)); draw(i); });
}

// ---------- food diary (kept in this browser only) ----------
const diary = $("#diary");
if (diary) {
  const KEY = "pantryrank-diary-v1", PREF = "pantryrank-prefs-v1";
  let entries = store.get(KEY, []);
  const prefs = store.get(PREF, {suggest: false, email: false});
  const saved = store.set(KEY + "-test", 1);
  if (!saved) $("#nostore").hidden = false;
  const today = new Date(); const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  $("#d-date").value = iso(today);
  $("#sw-suggest").checked = !!prefs.suggest; $("#sw-email").checked = !!prefs.email;
  const savePrefs = () => { prefs.suggest = $("#sw-suggest").checked; prefs.email = $("#sw-email").checked; store.set(PREF, prefs); render(); };
  $("#sw-suggest").addEventListener("change", savePrefs); $("#sw-email").addEventListener("change", savePrefs);
  function render() {
    const list = $("#d-list");
    if (!entries.length) { list.innerHTML = '<p class="empty">No meals yet. Add your first one above.</p>'; }
    else {
      const days = {};
      entries.forEach((e, i) => (days[e.date] = days[e.date] || []).push({...e, i}));
      list.innerHTML = Object.keys(days).sort().reverse().map(d => {
        const t = days[d].reduce((s, e) => s + (+e.cost || 0), 0);
        const k = days[d].reduce((s, e) => s + (+e.kcal || 0), 0);
        return `<h3 style="margin-top:16px">${new Date(d + "T12:00").toLocaleDateString("en-GB", {weekday: "long", day: "numeric", month: "long"})}
          <span class="small" style="font-weight:600"> · ${money(t)}${k ? " · " + k + " kcal" : ""}</span></h3>
          <ul class="list">${days[d].map(e => `<li><span class="small" style="width:80px">${esc(e.meal)}</span><span class="grow">${esc(e.food)}</span>
          <span>${e.cost ? money(+e.cost) : ""}</span><span class="small">${e.kcal ? esc(e.kcal) + " kcal" : ""}</span>
          <button class="chip" data-del="${e.i}" aria-label="Delete ${esc(e.food)}">Delete</button></li>`).join("")}</ul>`;
      }).join("");
    }
    const wk = new Date(today); wk.setDate(wk.getDate() - 6);
    const spend = entries.filter(e => e.date >= iso(wk)).reduce((s, e) => s + (+e.cost || 0), 0);
    $("#d-week").textContent = money(spend);
    const sug = $("#d-suggest");
    if (!prefs.suggest) { sug.innerHTML = '<p class="small">Personal suggestions are off. Turn them on to see swaps based on what you log.</p>'; return; }
    const hasSausage = entries.some(e => /sausage|banger/i.test(e.food));
    const best = D.items.filter(x => x.grade === "A" && !x.oos).slice(0, 3);
    sug.innerHTML = hasSausage
      ? `<p>You've logged sausages. These packs give the most pork for your money right now:</p><ul class="list">${best.map(x => `<li><span class="g gA">A</span><a class="grow" href="${root}p/${x.id}.html">${esc(x.name)}</a><span>${money(x.kg)}/kg pork</span></li>`).join("")}</ul>`
      : '<p class="small">No suggestions yet. Swap ideas appear when you log foods we compare. Sausages are the first aisle.</p>';
  }
  $("#d-form").addEventListener("submit", e => {
    e.preventDefault();
    const food = $("#d-food").value.trim(); if (!food) return;
    entries.push({date: $("#d-date").value, meal: $("#d-meal").value, food, cost: $("#d-cost").value, kcal: $("#d-kcal").value});
    store.set(KEY, entries); $("#d-food").value = ""; $("#d-cost").value = ""; $("#d-kcal").value = ""; render();
  });
  $("#d-list").addEventListener("click", e => { const b = e.target.closest("[data-del]"); if (!b) return; entries.splice(+b.dataset.del, 1); store.set(KEY, entries); render(); });
  $("#d-copy").addEventListener("click", async () => {
    const csv = "date,meal,food,cost,kcal\n" + entries.map(e => [e.date, e.meal, '"' + e.food.replace(/"/g, '""') + '"', e.cost, e.kcal].join(",")).join("\n");
    try { await navigator.clipboard.writeText(csv); $("#d-copy").textContent = "Copied"; } catch (err) { $("#d-copy").textContent = "Copy not allowed here"; }
    setTimeout(() => $("#d-copy").textContent = "Copy as CSV", 2000);
  });
  $("#d-clear").addEventListener("click", () => { if (!entries.length) return; entries = []; store.set(KEY, entries); render(); });
  render();
}

// ---------- header search on inner pages ----------
$$("form[data-search]").forEach(f => f.addEventListener("submit", e => {
  e.preventDefault();
  const q = $("input", f).value.trim().toLowerCase();
  if (!q) return;
  const hit = D.items.find(x => x.name.toLowerCase().includes(q));
  if (/saus|pork|banger/.test(q) && !hit) location.href = root + "sausages.html";
  else if (hit) location.href = root + "p/" + hit.id + ".html";
  else location.href = root + "sausages.html";
}));
}
