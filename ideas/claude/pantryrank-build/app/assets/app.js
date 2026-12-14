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

// ---------- aisle table: sort, filter by shop, hide unavailable (kept in the address) ----------
const table = $("#rank");
if (table) {
  const tbody = $("tbody", table);
  const rows = $$("tr", tbody);
  const sortSel = $("#sort"), hide = $("#hideoos");
  const thing = table.dataset.thing || "pork sausages", one = table.dataset.one || "sausage";
  const cap = t => t.charAt(0).toUpperCase() + t.slice(1);
  const keyOf = {gpp: r => -+r.dataset.gpp, shelf: r => +r.dataset.shelf, pct: r => -+r.dataset.pct};
  const params = new URLSearchParams(location.search);
  const want = (params.get("shop") || "").split(",").filter(Boolean);
  $$(".chip[data-shop]").forEach(b => b.setAttribute("aria-pressed", want.includes(b.dataset.shop) ? "true" : "false"));
  if (keyOf[params.get("sort")]) sortSel.value = params.get("sort");
  if (params.get("hide") === "1") hide.checked = true;
  const q = (params.get("q") || "").toLowerCase();
  function apply(save) {
    const k = keyOf[sortSel.value] || keyOf.gpp;
    const on = $$(".chip[data-shop][aria-pressed=true]").map(b => b.dataset.shop);
    const all = $(".chip.all"); if (all) all.setAttribute("aria-pressed", on.length ? "false" : "true");
    let n = 0;
    rows.slice().sort((a, b) => k(a) - k(b)).forEach(r => {
      const show = (!on.length || on.includes(r.dataset.shop)) && !(hide.checked && r.dataset.oos === "1")
        && (!q || $(".nm a", r).textContent.toLowerCase().includes(q));
      r.hidden = !show; if (show) n++;
      tbody.appendChild(r);
    });
    $("#t1t").textContent = q ? `Matches for "${q}"` : on.length ? cap(thing) + " at " + on.join(", ").replace(/, ([^,]*)$/, " and $1") : "All " + thing;
    $("#count").textContent = n + " " + (n === 1 ? one : (thing.split(" ").pop()));
    if (save) {
      const p = new URLSearchParams();
      if (on.length) p.set("shop", on.join(","));
      if (sortSel.value !== "gpp") p.set("sort", sortSel.value);
      if (hide.checked) p.set("hide", "1");
      history.replaceState(null, "", location.pathname + (p.toString() ? "?" + p : ""));
    }
  }
  $$(".chip[data-shop]").forEach(b => b.addEventListener("click", () => { b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") !== "true"); apply(true); }));
  const allChip = $(".chip.all");
  if (allChip) allChip.addEventListener("click", () => { $$(".chip[data-shop]").forEach(b => b.setAttribute("aria-pressed", "false")); apply(true); });
  sortSel.addEventListener("change", () => apply(true));
  hide.addEventListener("change", () => apply(true));
  apply(false);
}

// ---------- compare up to three (choices kept in the address) ----------
const cmp = $("#cmp");
if (cmp) {
  const ALL = D.all || D.items.map(x => Object.assign({aisle: "sausages", pct: x.pork}, x)), AIS = D.aisles || {sausages: {name: "Sausages", thing: "pork sausages", ing: "pork"}};
  const ids = {}; ALL.forEach(x => { ids[x.id] = x; });
  const label = x => x.name.replace(new RegExp("^" + x.brand.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\s*", "i"), "");
  const fromHash = (location.hash || "").slice(1).split(",").filter(id => ids[id]);
  let aisle = fromHash.length ? ids[fromHash[0]].aisle : Object.keys(AIS)[0];
  cmp.innerHTML = `<div class="card" style="grid-column:1/-1;padding:14px 18px"><label class="small" for="caisle">Aisle</label> <select id="caisle">${Object.keys(AIS).map(k => `<option value="${k}">${esc(AIS[k].name)}</option>`).join("")}</select></div><div id="cmpcards" style="display:contents"></div>`;
  const aisleSel = $("#caisle"); aisleSel.value = aisle;
  let sels = [];
  const flags = x => (x.oos ? '<span class="flag inline">Not available when checked</span> ' : "") + (x.stale ? '<span class="flag inline">Price may be out of date</span>' : "");
  const drawAll = () => {
    const items = ALL.filter(x => x.aisle === aisle), A = AIS[aisle], maxG = Math.max(...items.map(x => x.gpp));
    const chosen = sels.map(s => ids[s.value]).filter(Boolean);
    const bestId = chosen.length > 1 ? chosen.reduce((a, b) => (b.kg < a.kg ? b : a)).id : null;
    sels.forEach((sel, i) => {
      [...sel.options].forEach(o => { o.disabled = !!o.value && o.value !== sel.value && sels.some(t => t !== sel && t.value === o.value); });
      const x = ids[sel.value], o = $("#o" + i);
      if (!x) { o.innerHTML = '<p class="empty">Pick a pack to compare.</p>'; return; }
      o.innerHTML = (x.img ? `<img class="th cphoto" src="${x.img}" alt="">` : `<span class="th cphoto ph" aria-hidden="true">${esc(x.brand.replace(/^the\s+/i, "").slice(0, 1))}</span>`) +
        (x.id === bestId ? '<p class="bestof">Best value of these</p>' : "") +
        `<h2 class="h3" style="margin-top:12px"><a href="${root}p/${x.id}.html">${esc(x.name)}</a></h2>
        <p class="small">${esc(x.shop)} · ${x.packG}g${A.nopct ? "" : " · " + x.pct + "% " + A.ing} · ${money(x.price)}</p>${flags(x) ? `<p style="margin-top:6px">${flags(x)}</p>` : ""}
        <p class="gl"><span class="g g${x.grade}">${x.grade} – ${x.word}</span></p>
        <p class="stat" style="font-size:44px;margin-top:12px">${money(x.kg)}<small> per kg${A.nopct ? "" : " of " + A.ing}</small></p>
        <div class="bar" style="width:${Math.round(100 * x.gpp / maxG)}%;background:var(--bar${x.grade})"></div>
        <p class="small"><b>${x.gpp}g</b>${A.nopct ? "" : " of " + A.ing} per £1</p>`;
    });
    history.replaceState(null, "", location.pathname + "#" + sels.map(s => s.value).filter(Boolean).join(","));
  };
  const setup = (preset) => {
    const items = ALL.filter(x => x.aisle === aisle).sort((a, b) => a.kg - b.kg);
    const opts = items.slice().sort((a, b) => (a.brand + a.name).localeCompare(b.brand + b.name)).map(x => `<option value="${x.id}">${esc(x.brand)}: ${esc(label(x) || x.name)} (${esc(x.shop)})</option>`).join("");
    const dflt = [items[0].id, items[Math.floor(items.length / 2)].id, items[items.length - 1].id];
    const picks = [...new Set([...preset, ...dflt, ...items.map(x => x.id)])].slice(0, 3);
    $("#cmpcards").innerHTML = picks.map((id, i) => `<div class="card"><label class="small" for="s${i}">Product ${i + 1}</label>
      <select id="s${i}"><option value="">Choose a pack</option>${opts}</select><div class="out" id="o${i}"></div></div>`).join("");
    sels = [0, 1, 2].map(i => $("#s" + i));
    sels.forEach((sel, i) => { sel.value = picks[i]; sel.addEventListener("change", drawAll); });
    drawAll();
  };
  aisleSel.addEventListener("change", () => { aisle = aisleSel.value; setup([]); });
  setup(fromHash.filter(id => ids[id].aisle === aisle));
}

// ---------- live site: accounts (only when served by the PantryRank app) ----------
const LIVE = !!window.PR_LIVE;
const api = async (method, path, body) => {
  const r = await fetch(path, {method, credentials: "same-origin", headers: {"Content-Type": "application/json", "X-PR": "1"}, body: body ? JSON.stringify(body) : undefined});
  let j = {}; try { j = await r.json(); } catch (e) {}
  if (!r.ok) throw new Error(j.error || ("Something went wrong (" + r.status + ")"));
  return j;
};
let ME = null;
const ready = LIVE ? api("GET", "/api/me").then(j => (ME = j && j.email ? j : null)).catch(() => null) : Promise.resolve(null);
const markSignedIn = () => $$(".hdr .btn").forEach(b => b.textContent = "My account");
ready.then(() => { if (ME) markSignedIn(); });

const accOut = $("#acc-out");
if (accOut) {
  const msg = (id, t, bad) => { const m = $(id); m.textContent = t; m.className = "small " + (bad ? "err" : "ok"); };
  const showIn = () => {
    accOut.hidden = true; $("#acc-in").hidden = false; $("#acc-h").textContent = "Your account"; markSignedIn();
    $("#acc-email").textContent = ME.email; $("#p-sug").checked = !!ME.suggestions; $("#p-mkt").checked = !!ME.marketing;
  };
  ready.then(() => { if (ME) showIn(); });
  $$(".reveal").forEach(b => b.addEventListener("click", () => {
    const i = b.previousElementSibling, show = i.type === "password";
    i.type = show ? "text" : "password"; b.textContent = show ? "Hide" : "Show"; b.setAttribute("aria-label", show ? "Hide password" : "Show password");
  }));
  const busy = async (form, label, fn) => {
    const btn = $("button[type=submit]", form), was = btn.textContent;
    btn.disabled = true; btn.textContent = label;
    try { await fn(); } finally { btn.disabled = false; btn.textContent = was; }
  };
  $("#f-signup").addEventListener("submit", e => {
    e.preventDefault(); const f = e.target;
    busy(f, "Creating your account...", async () => { try { ME = await api("POST", "/api/signup", {email: f.email.value, password: f.password.value, diary_consent: f.diary.checked, suggestions: f.suggestions.checked, marketing: f.marketing.checked});
      const local = store.get("pantryrank-diary-v1", []);
      const left = [];
      for (const x of local) { try { await api("POST", "/api/diary", {day: x.date, meal: x.meal, food: x.food, cost: x.cost || null, kcal: x.kcal || null}); } catch (err) { left.push(x); } }
      if (local.length) store.set("pantryrank-diary-v1", left);
      showIn();
      if (left.length) msg("#m-signup", left.length + " diary entries couldn't be moved into your account. They're still saved in this browser.", true);
    } catch (err) { msg("#m-signup", err.message, true); } });
  });
  $("#f-login").addEventListener("submit", e => {
    e.preventDefault(); const f = e.target;
    busy(f, "Signing in...", async () => { try { ME = await api("POST", "/api/login", {email: f.email.value, password: f.password.value}); showIn(); } catch (err) { msg("#m-login", err.message, true); } });
  });
  const prefs = async () => { try { ME = await api("POST", "/api/prefs", {suggestions: $("#p-sug").checked, marketing: $("#p-mkt").checked}); } catch (err) { alert(err.message); } };
  $("#p-sug").addEventListener("change", prefs); $("#p-mkt").addEventListener("change", prefs);
  $("#b-logout").addEventListener("click", async () => { try { await api("POST", "/api/logout"); } catch (e) {} location.reload(); });
  $("#b-export").addEventListener("click", () => { location.href = "/api/export"; });
  $("#f-delete").addEventListener("submit", async e => {
    e.preventDefault();
    try { await api("POST", "/api/delete-account", {password: e.target.password.value}); location.href = "index.html"; } catch (err) { msg("#m-delete", err.message, true); }
  });
}

// ---------- contact, forgotten password, reset (live site only) ----------
const say = (el, t, bad) => { el.textContent = t; el.className = "small " + (bad ? "err" : "ok"); };
const post = async (form, label, fn) => {
  const btn = $("button[type=submit]", form), was = btn.textContent;
  btn.disabled = true; btn.textContent = label;
  try { await fn(); } finally { btn.disabled = false; btn.textContent = was; }
};
const fContact = $("#f-contact");
if (fContact) {
  const qs = new URLSearchParams(location.search);
  if (qs.get("topic") && [...fContact.topic.options].some(o => o.value === qs.get("topic"))) fContact.topic.value = qs.get("topic");
  if (qs.get("product")) fContact.product.value = qs.get("product").slice(0, 200);
  fContact.addEventListener("submit", e => {
    e.preventDefault(); const f = e.target, out = $("#m-contact");
    if (!LIVE) { say(out, "The contact form works on the live site, not in this preview.", true); return; }
    post(f, "Sending...", async () => {
      try {
        await api("POST", "/api/contact", {topic: f.topic.value, name: f.name.value, email: f.email.value, product: f.product.value, message: f.message.value, website: f.website.value});
        f.hidden = true; $("#contact-done").hidden = false;
      } catch (err) { say(out, err.message, true); }
    });
  });
}
const fForgot = $("#f-forgot");
if (fForgot) fForgot.addEventListener("submit", e => {
  e.preventDefault(); const f = e.target, out = $("#m-forgot");
  post(f, "Sending...", async () => {
    try { await api("POST", "/api/forgot", {email: f.email.value}); say(out, "If there's an account with that email, we've sent a link. It works for an hour.", false); }
    catch (err) { say(out, err.message, true); }
  });
});
const fReset = $("#f-reset");
if (fReset) {
  const token = () => location.hash.slice(1);
  const show = () => {
    fReset.hidden = !token();
    say($("#m-reset"), token() ? "" : "This page needs the link from your email. Please ask for a new one on the account page.", !token());
  };
  show(); addEventListener("hashchange", show);
  fReset.addEventListener("submit", e => {
    e.preventDefault(); const f = e.target, out = $("#m-reset");
    post(f, "Saving...", async () => {
      try { await api("POST", "/api/reset", {token: token(), password: f.password.value}); history.replaceState(null, "", location.pathname); location.href = "account.html"; }
      catch (err) { say(out, err.message, true); }
    });
  });
  $$(".reveal").forEach(b => b.addEventListener("click", () => {
    const i = b.previousElementSibling, shown = i.type === "password";
    i.type = shown ? "text" : "password"; b.textContent = shown ? "Hide" : "Show";
  }));
}

// ---------- food diary: in your account when signed in, otherwise in this browser ----------
const diary = $("#diary");
if (diary) {
  const KEY = "pantryrank-diary-v1", PREF = "pantryrank-prefs-v1";
  let entries = [];
  let prefs = store.get(PREF, {suggest: false, email: false});
  const today = new Date(); const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  $("#d-date").value = iso(today);
  const remote = () => !!ME;
  async function load() {
    if (remote()) {
      let j;
      try { j = await api("GET", "/api/diary"); }
      catch (err) { $("#d-where").textContent = "We couldn't load your diary just now. Please refresh the page."; $("#d-where").className = "small err"; return; }
      entries = j.entries.map(x => ({id: x.id, date: x.day, meal: x.meal, food: x.food, cost: x.cost ?? "", kcal: x.kcal ?? ""}));
      prefs = {suggest: !!ME.suggestions, email: !!ME.marketing};
      $("#d-where").textContent = "Your diary is saved in your account (" + ME.email + ").";
    } else {
      entries = store.get(KEY, []);
      if (!store.set(KEY + "-test", 1)) $("#nostore").hidden = false;
      if (LIVE) $("#d-where").innerHTML = 'Saved in this browser only. <a href="account.html">Create a free account</a> to keep it across devices.';
    }
    $("#sw-suggest").checked = !!prefs.suggest; $("#sw-email").checked = !!prefs.email;
    render();
  }
  const savePrefs = async () => {
    prefs = {suggest: $("#sw-suggest").checked, email: $("#sw-email").checked};
    if (remote()) { try { ME = await api("POST", "/api/prefs", {suggestions: prefs.suggest, marketing: prefs.email}); } catch (e) {} } else store.set(PREF, prefs);
    render();
  };
  $("#sw-suggest").addEventListener("change", savePrefs); $("#sw-email").addEventListener("change", savePrefs);
  function render() {
    const list = $("#d-list");
    const tools = $("#d-tools"); if (tools) tools.hidden = !entries.length;
    if (!entries.length) { list.innerHTML = '<p class="empty">No meals yet. Add your first one above.</p>'; }
    else {
      const days = {};
      entries.forEach((e, i) => (days[e.date] = days[e.date] || []).push({...e, i}));
      list.innerHTML = Object.keys(days).sort().reverse().map(d => {
        const t = days[d].reduce((s, e) => s + (+e.cost || 0), 0);
        const k = days[d].reduce((s, e) => s + (+e.kcal || 0), 0);
        return `<h3 style="margin-top:16px">${new Date(d + "T12:00").toLocaleDateString("en-GB", {weekday: "long", day: "numeric", month: "long"})}
          <span class="small" style="font-weight:600"> · ${money(t)}${k ? " · " + k + " kcal" : ""}</span></h3>
          <ul class="list">${days[d].map(e => `<li><span class="grow">${esc(e.food)}</span>
          <span class="meta small">${[esc(e.meal), e.cost !== "" && e.cost != null ? money(+e.cost) : "", e.kcal ? esc(e.kcal) + " kcal" : ""].filter(Boolean).join(" · ")}</span>
          <button class="chip" data-del="${e.i}" aria-label="Delete ${esc(e.food)}">Delete</button></li>`).join("")}</ul>`;
      }).join("");
    }
    const wk = new Date(today); wk.setDate(wk.getDate() - 6);
    const spend = entries.filter(e => e.date >= iso(wk)).reduce((s, e) => s + (+e.cost || 0), 0);
    $("#d-week").textContent = money(spend);
    const sug = $("#d-suggest");
    if (!prefs.suggest) { sug.innerHTML = '<p class="small">Personal suggestions are off. Turn them on to see swaps based on what you log.</p>'; return; }
    const hasSausage = entries.some(e => /sausage|banger/i.test(e.food));
    const best = D.items.filter(x => x.grade === "A" && !x.oos && !x.stale).slice(0, 3);
    sug.innerHTML = hasSausage
      ? `<p>You've logged sausages. These packs give the most pork for your money right now:</p><ul class="list">${best.map(x => `<li><span class="g gA">A</span><a class="grow" href="${root}p/${x.id}.html">${esc(x.name)}</a><span>${money(x.kg)} <small>per kg of pork</small></span></li>`).join("")}</ul>`
      : '<p class="small">No suggestions yet. Swap ideas appear when you log foods we compare. Sausages are the first aisle.</p>';
  }
  $("#d-form").addEventListener("submit", async e => {
    e.preventDefault();
    const food = $("#d-food").value.trim(); if (!food) return;
    const x = {date: $("#d-date").value, meal: $("#d-meal").value, food, cost: $("#d-cost").value, kcal: $("#d-kcal").value};
    if (remote()) { try { const j = await api("POST", "/api/diary", {day: x.date, meal: x.meal, food: x.food, cost: x.cost || null, kcal: x.kcal || null}); x.id = j.id; } catch (err) { alert(err.message); return; } }
    entries.push(x); if (!remote()) store.set(KEY, entries);
    $("#d-food").value = ""; $("#d-cost").value = ""; $("#d-kcal").value = ""; render();
  });
  $("#d-list").addEventListener("click", async e => {
    const b = e.target.closest("[data-del]"); if (!b) return;
    const x = entries[+b.dataset.del];
    if (remote()) { try { await api("DELETE", "/api/diary/" + x.id); } catch (err) { alert(err.message); return; } }
    entries.splice(+b.dataset.del, 1); if (!remote()) store.set(KEY, entries); render();
  });
  $("#d-copy").addEventListener("click", async () => {
    const csv = "date,meal,food,cost,kcal\n" + entries.map(e => [e.date, e.meal, '"' + String(e.food).replace(/"/g, '""') + '"', e.cost, e.kcal].join(",")).join("\n");
    try { await navigator.clipboard.writeText(csv); $("#d-copy").textContent = "Copied"; } catch (err) { $("#d-copy").textContent = "Copy not allowed here"; }
    setTimeout(() => $("#d-copy").textContent = "Copy as CSV", 2000);
  });
  const clearBtn = $("#d-clear");
  clearBtn.addEventListener("click", async () => {
    if (!entries.length) return;
    if (!clearBtn.dataset.armed) {
      clearBtn.dataset.armed = "1"; clearBtn.textContent = "Press again to delete every entry";
      setTimeout(() => { delete clearBtn.dataset.armed; clearBtn.textContent = "Clear diary"; }, 4000);
      return;
    }
    delete clearBtn.dataset.armed; clearBtn.textContent = "Clear diary";
    if (remote()) { try { await api("DELETE", "/api/diary"); } catch (err) { alert(err.message); return; } }
    entries = []; if (!remote()) store.set(KEY, entries); render();
  });
  ready.then(load);
}

}
