// Enregistre une vidéo de démonstration de ContentFlow AI avec Playwright (Chrome installé).
const { chromium } = require("playwright-core");
const path = require("path");
const fs = require("fs");

const OUT_DIR = process.argv[2];
const URL = "http://localhost:8765/";
const W = 1440, H = 900;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// Habillage injecté dans la page : sous-titres, curseur visible, cartes de titre.
const OVERLAY = `
(() => {
  const st = document.createElement('style');
  st.textContent = \`
    #rec-cap { position: fixed; left: 50%; bottom: 34px; transform: translateX(-50%) translateY(20px);
      max-width: 1000px; padding: 14px 26px; border-radius: 14px; background: rgba(20,33,61,.94); color: #fff;
      font: 600 21px/1.4 "Segoe UI", sans-serif; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,.25);
      opacity: 0; transition: opacity .35s, transform .35s; z-index: 99999; pointer-events: none; }
    #rec-cap.on { opacity: 1; transform: translateX(-50%) translateY(0); }
    #rec-cap b { color: #ff6b5b; }
    #rec-cur { position: fixed; width: 22px; height: 22px; margin: -11px 0 0 -11px; border-radius: 50%;
      background: rgba(255,107,91,.35); border: 2px solid #ff6b5b; z-index: 100000; pointer-events: none;
      transition: transform .12s; left: -50px; top: -50px; }
    #rec-cur.down { transform: scale(.7); background: rgba(255,107,91,.7); }
    #rec-card { position: fixed; inset: 0; background: #14213d; color: #fff; z-index: 100001;
      display: flex; flex-direction: column; justify-content: center; padding: 0 140px;
      font-family: "Segoe UI", sans-serif; opacity: 0; transition: opacity .5s; pointer-events: none; }
    #rec-card.on { opacity: 1; }
    #rec-card .k { color: #ff6b5b; font-weight: 700; font-size: 22px; margin-bottom: 18px; }
    #rec-card h1 { font-size: 76px; margin: 0 0 18px; letter-spacing: -1px; }
    #rec-card p { font-size: 28px; margin: 0; opacity: .85; max-width: 1000px; line-height: 1.4; }
    #rec-timer { position: fixed; top: 88px; left: 50%; transform: translateX(-50%); padding: 10px 22px; border-radius: 99px;
      background: #ff6b5b; color: #fff; font: 700 19px/1.3 "Segoe UI", sans-serif; z-index: 99999; pointer-events: none;
      box-shadow: 0 8px 24px rgba(0,0,0,.2); display: none; }
    .rec-hl { outline: 3px solid #ff6b5b !important; outline-offset: 4px; border-radius: 12px; transition: outline-color .3s; }
  \`;
  document.head.appendChild(st);
  const cap = document.createElement('div'); cap.id = 'rec-cap'; document.body.appendChild(cap);
  const cur = document.createElement('div'); cur.id = 'rec-cur'; document.body.appendChild(cur);
  const card = document.createElement('div'); card.id = 'rec-card'; document.body.appendChild(card);
  document.addEventListener('mousemove', e => { cur.style.left = e.clientX + 'px'; cur.style.top = e.clientY + 'px'; });
  document.addEventListener('mousedown', () => cur.classList.add('down'));
  document.addEventListener('mouseup', () => cur.classList.remove('down'));
  window.recCaption = (html) => { cap.classList.remove('on'); setTimeout(() => { cap.innerHTML = html; if (html) cap.classList.add('on'); }, html ? 200 : 0); };
  window.recCard = (k, title, sub) => { if (!title) { card.classList.remove('on'); return; } card.innerHTML = '<div class="k">' + k + '</div><h1>' + title + '</h1><p>' + sub + '</p>'; card.classList.add('on'); };
  const tm = document.createElement('div'); tm.id = 'rec-timer'; document.body.appendChild(tm);
  let tmI = null;
  window.recTimer = (label) => {
    clearInterval(tmI);
    if (!label) { tm.style.display = 'none'; return; }
    const t0 = Date.now();
    const draw = () => { const s = Math.floor((Date.now() - t0) / 1000); tm.textContent = '⏩ ' + label + ' · temps réel ' + Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
    draw(); tm.style.display = 'block'; tmI = setInterval(draw, 250);
  };
  window.recHl = (sel, on) => document.querySelectorAll(sel).forEach(el => el.classList.toggle('rec-hl', on));
})();`;

(async () => {
  const browser = await chromium.launch({
    executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe",
    headless: true,
  });
  const ctx = await browser.newContext({ viewport: { width: W, height: H }, recordVideo: { dir: OUT_DIR, size: { width: W, height: H } } });
  const page = await ctx.newPage();
  const T0 = Date.now();
  const marks = [];
  const mark = () => marks.push((Date.now() - T0) / 1000);
  await page.goto(URL);
  await page.waitForSelector("#go");
  await page.evaluate(OVERLAY);

  const caption = (t) => page.evaluate((t) => window.recCaption(t), t);
  const timer = (l) => page.evaluate((l) => window.recTimer(l), l || "");
  const hl = (s, on) => page.evaluate(([s, on]) => window.recHl(s, on), [s, on]);
  const scrollTo = async (sel, offset = 90) => {
    await page.evaluate(([sel, offset]) => {
      const y = document.querySelector(sel).getBoundingClientRect().top + window.scrollY - offset;
      window.scrollTo({ top: y, behavior: "smooth" });
    }, [sel, offset]);
    await sleep(900);
  };
  let mx = W / 2, my = H / 2;
  const moveTo = async (sel) => {
    const b = await page.locator(sel).first().boundingBox();
    const x = b.x + b.width / 2, y = b.y + b.height / 2;
    await page.mouse.move(x, y, { steps: 25 });
    mx = x; my = y;
    await sleep(250);
  };
  const click = async (sel) => { await moveTo(sel); await page.mouse.down(); await sleep(120); await page.mouse.up(); };

  // 1. Carte de titre
  await page.mouse.move(mx, my);
  await page.evaluate(() => window.recCard("Démonstration", "ContentFlow AI", "Une idée brute devient trois contenus adaptés à LinkedIn, X et Instagram, dans la voix de la marque, avec une validation humaine avant publication."));
  await sleep(4500);
  await page.evaluate(() => window.recCard());
  await sleep(700);

  // 2. Saisie de l'idée
  await caption("<b>1.</b> On saisit une idée brute ou le lien d'un article");
  await click("#src");
  await page.keyboard.type("Nous lançons un atelier de 2 heures pour aider les PME à automatiser la rédaction de leurs devis avec l'IA.", { delay: 32 });
  await sleep(900);

  // 3. Lancement du pipeline
  await caption("<b>2.</b> Un seul clic lance tout le pipeline");
  await moveTo("#go");
  await sleep(700);
  await click("#go");
  await sleep(400);
  await caption("Le <b>RAG</b> récupère la charte et les posts validés, puis <b>3 agents</b> rédigent avec <b>Qwen 2.5</b>, en local via <b>Ollama</b>");
  await sleep(2500);
  await timer("Génération locale en cours (accéléré)");
  mark();
  await page.waitForSelector(".card[data-net=instagram] footer .btn-ok", { timeout: 300000 });
  await page.waitForFunction(() => document.querySelectorAll(".card .body.loading").length === 0, null, { timeout: 300000 });
  mark();
  await timer("");
  await sleep(1200);

  // 4. Contexte RAG
  await scrollTo("#steps", 24);
  await hl("#rag", true);
  await caption("<b>3.</b> Les extraits retrouvés par <b>similarité de sens</b> : embeddings multilingues + ChromaDB");
  await moveTo("#ragList .rag-item:nth-child(1) .score");
  await sleep(1500);
  await moveTo("#ragList .rag-item:nth-child(3) .score");
  await sleep(1800);
  await hl("#rag", false);

  // 5. Les trois versions
  await scrollTo("#cards", 20);
  await caption("<b>4.</b> Trois versions, chacune adaptée aux codes de son réseau");
  await sleep(1200);
  await hl(".card[data-net=linkedin]", true);
  await caption("<b>LinkedIn</b> : accroche, texte aéré, appel à l'action, 3 à 5 hashtags");
  await moveTo(".card[data-net=linkedin] .hook");
  await sleep(2600);
  await hl(".card[data-net=linkedin]", false);
  await hl(".card[data-net=x]", true);
  await caption("<b>X</b> : un post ou un thread, <b>280 caractères maximum</b> par tweet, vérifiés par les garde-fous");
  await moveTo(".card[data-net=x] .tweet:nth-child(1) .count");
  await sleep(2600);
  await hl(".card[data-net=x]", false);
  await hl(".card[data-net=instagram]", true);
  await caption("<b>Instagram</b> : légende, hashtags ciblés et un <b>prompt</b> pour générer le visuel");
  await moveTo(".card[data-net=instagram] .visual");
  await sleep(2800);
  await hl(".card[data-net=instagram]", false);

  // 6. Validation humaine
  await scrollTo(".card[data-net=linkedin] footer", 520);
  await caption("<b>5.</b> Validation humaine : rien n'est publié sans accord");
  await sleep(800);
  await click(".card[data-net=linkedin] .btn-ok");
  await sleep(1300);
  await caption("Un brouillon ne convient pas ? On le <b>régénère</b>, ou on le <b>rejette</b>");
  await click(".card[data-net=x] .btn-re");
  await sleep(1500);
  await timer("Nouvelle version en cours (accéléré)");
  mark();
  await page.waitForFunction(() => !document.querySelector(".card[data-net=x] .body").classList.contains("loading"), null, { timeout: 300000 });
  mark();
  await timer("");
  await sleep(1500);
  await click(".card[data-net=x] .btn-ok");
  await sleep(900);
  await click(".card[data-net=instagram] .btn-ok");
  await sleep(1500);

  // 7. File de validation
  await scrollTo("#queue", 160);
  await hl("#queue", true);
  await caption("Chaque décision est enregistrée dans la <b>file de validation</b>, prête pour la publication");
  await moveTo("#queue tr:nth-child(1) .st");
  await sleep(3200);
  await hl("#queue", false);
  await caption("");

  // 8. Carte de fin
  await page.evaluate(() => window.recCard("ContentFlow AI", "1 idée → 3 contenus", "RAG brand voice · agents spécialisés · modèle local (Ollama) · sorties JSON · garde-fous · validation humaine"));
  await sleep(4500);

  const video = page.video();
  await ctx.close();
  await browser.close();
  const src = await video.path();
  const dst = path.join(OUT_DIR, "demo_raw.webm");
  fs.renameSync(src, dst);
  fs.writeFileSync(path.join(OUT_DIR, "marks.json"), JSON.stringify(marks));
  console.log("vidéo :", dst, "attentes :", JSON.stringify(marks));
})().catch((e) => { console.error(e); process.exit(1); });
