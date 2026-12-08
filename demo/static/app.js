const $ = (s, el = document) => el.querySelector(s);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
let lastInput = "";

async function api(path, body) {
  const r = await fetch(path, body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {});
  if (!r.ok) throw new Error((await r.json().catch(() => ({}))).detail || r.statusText);
  return r.json();
}

function setStep(i) {
  document.querySelectorAll("#steps li").forEach((li) => {
    const n = +li.dataset.step;
    li.classList.toggle("done", n < i);
    li.classList.toggle("active", n === i);
  });
}

function renderDraft(net, d) {
  if (net === "linkedin") {
    return `<div class="hook">${esc(d.hook)}</div>\n${esc(d.corps)}\n\n<div class="cta">${esc(d.cta)}</div>\n<span class="tags">${esc(d.hashtags.join(" "))}</span>`;
  }
  if (net === "x") {
    return d.tweets.map((t) => `<div class="tweet">${esc(t)}<span class="count ${t.length > 280 ? "over" : ""}">${t.length}/280</span></div>`).join("");
  }
  return `${esc(d.legende)}\n\n<span class="tags">${esc(d.hashtags.join(" "))}</span><div class="visual"><b>Prompt visuel</b>${esc(d.prompt_visuel)}</div>`;
}

function fillCard(r) {
  const card = $(`.card[data-net="${r.network}"]`);
  card.classList.remove("validated", "rejected");
  card.dataset.id = r.id;
  const body = $(".body", card);
  body.className = "body";
  body.innerHTML = renderDraft(r.network, r.draft);
  const tok = r.usage.input_tokens + r.usage.output_tokens;
  $(".meta", card).textContent = tok
    ? `${r.seconds}s · ${tok} tokens · local, 0 $`
    : `${r.seconds}s · simulé`;
  card.querySelector(".issues")?.remove();
  const iss = document.createElement("div");
  iss.className = "issues" + (r.issues.length ? "" : " ok");
  iss.textContent = r.issues.length
    ? "⚠ " + r.issues.join(" · ")
    : `✓ Garde-fous respectés${r.attempts > 1 ? " après 1 régénération" : ""} · exemples : ${r.few_shots.map((s) => s.score).join(", ")}`;
  card.insertBefore(iss, $("footer", card));
  $("footer", card).innerHTML = `<button class="btn-ok">Valider</button><button class="btn-no">Rejeter</button><button class="btn-re">Régénérer</button>`;
}

function renderRag(ctx) {
  $("#rag").classList.remove("hidden");
  $("#ragList").innerHTML = ctx.map((c) => `<div class="rag-item"><div class="head"><span>${esc(c.source)}</span><span class="score">${c.score.toFixed(2)}</span></div><p>${esc(c.text.replace(/^## .*\n/, ""))}</p></div>`).join("");
}

async function loadQueue() {
  const rows = await api("/api/drafts");
  $("#queue").innerHTML = rows.map((r) => `<tr><td>${esc(r.date)}</td><td>${esc(r.sujet)}</td><td>${esc(r.reseau)}</td><td><span class="st st-${esc(r.statut)}">${esc(r.statut)}</span></td></tr>`).join("") ||
    `<tr><td colspan="4" style="color:var(--muted)">Aucun brouillon pour l'instant.</td></tr>`;
}

async function generate() {
  const input = $("#src").value.trim();
  if (!input) return $("#src").focus();
  lastInput = input;
  $("#go").disabled = true;
  document.querySelectorAll(".card").forEach((c) => {
    c.classList.remove("validated", "rejected");
    $(".body", c).className = "body loading";
    $("footer", c).innerHTML = "";
    c.querySelector(".issues")?.remove();
    $(".meta", c).textContent = "génération…";
  });
  setStep(0);
  const timers = [setTimeout(() => setStep(1), 300), setTimeout(() => setStep(2), 900)];
  try {
    const out = await api("/api/generate", { input });
    timers.forEach(clearTimeout);
    setStep(3);
    renderRag(out.context);
    Object.values(out.results).forEach(fillCard);
    setStep(4);
    loadQueue();
  } catch (e) {
    timers.forEach(clearTimeout);
    setStep(-1);
    document.querySelectorAll(".card .body").forEach((b) => { b.className = "body empty"; b.textContent = "Erreur : " + e.message; });
  } finally {
    $("#go").disabled = false;
  }
}

document.addEventListener("click", async (e) => {
  const chip = e.target.closest(".chip");
  if (chip) { $("#src").value = chip.dataset.ex; return; }
  const card = e.target.closest(".card");
  if (!card || !card.dataset.id) return;
  const id = card.dataset.id;
  if (e.target.matches(".btn-ok, .btn-no")) {
    const statut = e.target.matches(".btn-ok") ? "validé" : "rejeté";
    await api(`/api/drafts/${id}/status`, { statut });
    card.classList.toggle("validated", statut === "validé");
    card.classList.toggle("rejected", statut === "rejeté");
    loadQueue();
  } else if (e.target.matches(".btn-re")) {
    $(".body", card).className = "body loading";
    e.target.disabled = true;
    try {
      fillCard(await api(`/api/drafts/${id}/regenerate`, { input: lastInput }));
      loadQueue();
    } catch (err) {
      $(".body", card).className = "body empty";
      $(".body", card).textContent = "Erreur : " + err.message;
    }
  }
});

$("#go").addEventListener("click", generate);
$("#src").addEventListener("keydown", (e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) generate(); });

api("/api/info").then((i) => {
  const b = $("#mode");
  b.textContent = i.mock ? "Mode démo · réponses préenregistrées" : `En direct · ${i.model}`;
  b.className = "badge " + (i.mock ? "mock" : "live");
});
loadQueue();

// ?auto=<texte> : lance une génération au chargement (pratique pour une démo ou une capture).
const auto = new URLSearchParams(location.search).get("auto");
if (auto) { $("#src").value = auto; generate(); }
