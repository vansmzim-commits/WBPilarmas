{
/* Nomor WhatsApp tiap divisi. Isi dengan format 62xxxxxxxxxx (tanpa + atau 0 di depan). */
/* Karakter bergerak: kembali ke gambar diam bila pengunjung memilih kurangi gerakan */
const ANIM = ["bae", "kuya", "tanbo", "monpil", "bungjin", "halaf"];
const RM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
if (RM) document.querySelectorAll("img[data-still]").forEach((im) => { im.src = im.dataset.still; });
const WA = { kolam: "6285797810150", les: "6285797810150", acara: "6285797810150", hdstar: "628119782025", hdjunior: "6285721122647", globenet: "6281563368849", hydro: "628139522476", gh: "628119112025" };

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

/* Tautan WhatsApp: data-wa="divisi" data-msg="pesan awal" */
const waLink = (key, msg) => {
  const n = WA[key] || "";
  return "https://wa.me/" + n + "?text=" + encodeURIComponent(msg || "Halo Pilarmas, saya mau tanya.");
};
for (const a of $$("[data-wa]")) a.href = waLink(a.dataset.wa, a.dataset.msg);

/* Mega menu */
const progBtn = $("#progBtn"), mega = $("#mega");
if (progBtn && mega) {
  const setMega = (open) => { progBtn.setAttribute("aria-expanded", open); mega.classList.toggle("open", open); };
  progBtn.addEventListener("click", (e) => { e.stopPropagation(); setMega(progBtn.getAttribute("aria-expanded") !== "true"); });
  document.addEventListener("click", (e) => { if (!mega.contains(e.target)) setMega(false); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") { setMega(false); progBtn.focus(); } });
  for (const a of $$("a", mega)) a.addEventListener("click", () => setMega(false));
}

/* Drawer (menu HP) */
const burger = $("#burger"), drawer = $("#drawer"), closeBtn = $("#drawerClose");
if (burger && drawer) {
  const setDrawer = (open) => {
    drawer.classList.toggle("open", open); burger.setAttribute("aria-expanded", open);
    drawer.toggleAttribute("inert", !open); document.body.style.overflow = open ? "hidden" : "";
    if (open) setTimeout(() => closeBtn.focus(), 300); else burger.focus();
  };
  drawer.setAttribute("inert", "");
  burger.addEventListener("click", () => setDrawer(true));
  closeBtn.addEventListener("click", () => setDrawer(false));
  for (const a of $$("a", drawer)) a.addEventListener("click", () => setDrawer(false));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && drawer.classList.contains("open")) setDrawer(false); });
}

/* Pencari program (beranda) */
const chips = $$(".chip[data-f]"), tiles = $$(".tile[data-for]"), count = $("#count");
if (chips.length) {
  let started = false, buka = false;
  const semuaBtn = $("#semuaBtn"), AWAL = 6;
  const apply = (f) => {
    let n = 0;
    for (const c of chips) c.setAttribute("aria-pressed", c.dataset.f === f);
    for (const t of tiles) {
      const show = f === "semua" || t.dataset.for.split(" ").includes(f);
      t.classList.toggle("hide", !show); t.classList.toggle("lebih", !!semuaBtn && f === "semua" && !buka && n >= AWAL); t.classList.remove("pop");
      if (show) { void t.offsetWidth; t.classList.add("pop"); n++; }
    }
    if (semuaBtn) semuaBtn.hidden = f !== "semua" || buka || n <= AWAL;
    if (count) count.textContent = n + " program cocok untuk Anda";
    const who = { semua: "bae", anak: "monpil", keluarga: "bae", sekolah: "kuya", komunitas: "bungjin", dewasa: "tanbo", rumah: "halaf", karier: "bungjin" };
    const NAME = { bae: "Bae", monpil: "Monpil & Ubbie", kuya: "Kuya", bungjin: "Bung Jin", tanbo: "Tanbo", halaf: "Halaf" };
    const bub = $("#bubble"), say = {
      semua: "Ada " + n + " program di Pilarmas. Pilih untuk siapa, nanti aku tunjukkan!",
      anak: "Les renang dan pesta ulang tahun di kolam, favorit anak-anak!",
      keluarga: "Ajak keluarga berenang. Orang tua bisa santai di gazebo.",
      sekolah: "Edu Trip seru: renang, air bersih, dan bahasa Inggris dalam sehari.",
      komunitas: "Kumpul di pinggir kolam lebih seru daripada di aula.",
      dewasa: "Belum bisa berenang? Tidak apa-apa, kita mulai dari nol.",
      rumah: "Internet dan air galon untuk rumah juga ada, lho.",
      karier: "Mau kerja di hotel? Tanya Global Hospitality."
    };
    if (bub && started) {
      const g = $("#guideChar"), k = who[f] || "bae";
      if (g) { g.src = (ANIM.includes(k) && !RM ? "assets/anim-" : "assets/char-") + k + ".webp"; g.alt = NAME[k] + ", karakter Pilarmas"; g.classList.remove("hop"); void g.getBoundingClientRect(); g.classList.add("hop"); }
      $("#guideName").textContent = NAME[k];
      bub.textContent = say[f]; const p = bub.parentElement; p.classList.remove("pop"); void p.offsetWidth; p.classList.add("pop");
    }
    started = true;
    try { localStorage.setItem("pilarmas-f", f); } catch (e) {}
  };
  for (const c of chips) c.addEventListener("click", () => apply(c.dataset.f));
  if (semuaBtn) semuaBtn.addEventListener("click", () => { buka = true; apply("semua"); const t = tiles[AWAL]; if (t) t.focus({ preventScroll: true }); });
  let start = "semua";
  try { start = localStorage.getItem("pilarmas-f") || "semua"; } catch (e) {}
  if (!chips.some((c) => c.dataset.f === start)) start = "semua";
  apply(start);
}

/* Sub menu bagian halaman, dengan penanda yang bergeser */
const sub = $(".subnav .wrap");
if (sub) {
  const links = $$("a", sub), pill = $(".pill", sub);
  const move = (a) => {
    for (const l of links) l.classList.toggle("on", l === a);
    pill.style.width = a.offsetWidth + "px";
    pill.style.transform = "translateX(" + a.offsetLeft + "px)";
    const left = a.offsetLeft - sub.clientWidth / 2 + a.offsetWidth / 2;
    sub.scrollTo({ left, behavior: "smooth" });
  };
  const secs = links.map((l) => $(l.getAttribute("href"))).filter(Boolean);
  const spy = new IntersectionObserver((ents) => {
    for (const e of ents) if (e.isIntersecting) {
      const l = links.find((x) => x.getAttribute("href") === "#" + e.target.id);
      if (l) move(l);
    }
  }, { rootMargin: "-45% 0px -50% 0px" });
  for (const s of secs) spy.observe(s);
  move(links[0]);
  const ro = new ResizeObserver(() => { const on = links.find((l) => l.classList.contains("on")) || links[0]; move(on); });
  ro.observe(sub);
}

/* Paket ulang tahun: hari kerja / akhir pekan + kalkulator */
const toggle = $("#dayToggle");
if (toggle) {
  const rp = (n) => "Rp " + Math.round(n).toLocaleString("id-ID");
  const PK = { hemat: { name: "Hemat", wd: 40000, we: 50000 }, reguler: { name: "Reguler", wd: 85000, we: 95000 }, premium: { name: "Premium", wd: 150000, we: 150000 } };
  let weekend = false, calcReady = false;
  const btns = $$("button", toggle);
  const kids = $("#kids"), kidsOut = $("#kidsOut"), total = $("#total"), lines = $("#lines"), waBtn = $("#calcWa");
  const calc = () => {
    const key = ($("input[name=pk]:checked") || {}).value || "reguler";
    const p = PK[key], n = +kids.value, price = weekend ? p.we : p.wd;
    kidsOut.textContent = n + " anak";
    let sum = price * n;
    const rows = [[p.name + " × " + n + " anak", price * n]];
    for (const c of $$("input[name=ad]:checked")) {
      const v = +c.dataset.price * (c.dataset.per === "anak" ? n : 1);
      rows.push([c.dataset.name, v]); sum += v;
    }
    total.textContent = rp(sum);
    const ct = $(".calc-char"); if (ct && calcReady) { ct.classList.remove("hop"); void ct.getBoundingClientRect(); ct.classList.add("hop"); }
    lines.innerHTML = rows.map(([a, b]) => "<li><span>" + a + "</span><span>" + rp(b) + "</span></li>").join("");
    const msg = "Halo Pilarmas, saya mau pesan paket ulang tahun " + p.name + " untuk " + n + " anak (" + (weekend ? "akhir pekan" : "hari kerja") + "). Tambahan: " + (rows.slice(1).map((r) => r[0]).join(", ") || "tidak ada") + ". Perkiraan " + rp(sum) + ". Tanggal yang diinginkan: ";
    waBtn.href = waLink("acara", msg);
  };
  const setDay = (we) => {
    weekend = we; toggle.classList.toggle("right", we);
    btns.forEach((b, i) => b.setAttribute("aria-pressed", (i === 1) === we));
    for (const el of $$("[data-wd]")) el.textContent = rp(we ? +el.dataset.we : +el.dataset.wd);
    calc();
  };
  btns.forEach((b, i) => b.addEventListener("click", () => setDay(i === 1)));
  for (const i of $$(".calc input")) i.addEventListener("input", calc);
  for (const b of $$("[data-pick]")) b.addEventListener("click", () => { const r = $("input[name=pk][value=" + b.dataset.pick + "]"); if (r) { r.checked = true; calc(); } });
  setDay(false); calcReady = true;
}

/* Karcis di beranda: status buka hari ini menurut jam Sukabumi (WIB). Jumat libur. */
const bukaHari = $("#bukaHari"), bukaJam = $("#bukaJam");
if (bukaHari && bukaJam) {
  const w = new Date(Date.now() + 7 * 3600e3), hari = w.getUTCDay(), menit = w.getUTCHours() * 60 + w.getUTCMinutes();
  if (hari === 5) bukaHari.textContent = "Hari ini libur, Sabtu buka";
  else if (menit < 990) bukaHari.textContent = "Hari ini buka";
  else bukaHari.textContent = hari === 4 ? "Buka lagi Sabtu" : "Buka lagi besok";
}

/* Kartu teman Pilarmas: ketuk untuk menyapa */
for (const p of $$(".pal")) p.addEventListener("click", () => { p.classList.remove("hop"); void p.offsetWidth; p.classList.add("hop"); });
}

/* Galeri kegiatan: perbesar foto */
(() => {
  const lb = document.getElementById("lb");
  if (!lb || !lb.showModal) return;
  const img = lb.querySelector("img"), cap = lb.querySelector("p");
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-lb]");
    if (b) { img.src = b.dataset.lb; img.alt = b.dataset.cap || ""; cap.textContent = b.dataset.cap || ""; lb.showModal(); return; }
    if (e.target === lb || e.target.closest(".lb-x")) lb.close();
  });
})();

/* Musik latar: menyala otomatis, bisa dimatikan lewat tombol. Pilihan diingat di semua halaman. */
(function () {
  const btn = document.getElementById("musik");
  if (!btn) return;
  const page = (location.pathname.split("/").pop() || "index.html").replace(".html", "") || "index";
  const TRACK = { index: "beranda", "edu-wisata": "beranda", "ulang-tahun": "ultah", "hd-star": "hdstar", "globe-net": "globenet", hydro: "hydro", "global-hospitality": "gh" };
  const src = "assets/musik-" + (TRACK[page] || "beranda") + ".mp3";
  const VOL = 0.35, KEY = "pm-musik";
  const AC = window.AudioContext || window.webkitAudioContext;
  let ctx, gain, node, buf, loading, playing = false, el;
  const save = (v) => { try { localStorage.setItem(KEY, v); } catch (e) {} };
  const saved = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  const ui = (on) => { btn.setAttribute("aria-pressed", on ? "true" : "false"); btn.setAttribute("aria-label", on ? "Matikan musik latar" : "Putar musik latar"); btn.querySelector(".mlbl").textContent = on ? "Musik menyala" : "Putar musik"; };

  // Cari batas bunyi agar loop menyambung tanpa jeda (MP3 punya sedikit hening di awal dan akhir).
  function bounds(b) {
    const d = b.getChannelData(0), t = 0.002;
    let s = 0, e = d.length - 1;
    while (s < d.length && Math.abs(d[s]) < t) s++;
    while (e > s && Math.abs(d[e]) < t) e--;
    return [s / b.sampleRate, (e + 1) / b.sampleRate];
  }
  async function startWA() {
    if (!ctx) { ctx = new AC(); gain = ctx.createGain(); gain.gain.value = 0; gain.connect(ctx.destination); }
    if (ctx.state !== "running") await Promise.race([ctx.resume(), new Promise((r) => setTimeout(r, 400))]);
    if (ctx.state !== "running") throw new Error("diblokir");
    if (!buf) {
      loading = loading || fetch(src).then((r) => r.arrayBuffer()).then((a) => new Promise((ok, no) => ctx.decodeAudioData(a, ok, no)));
      buf = await loading;
    }
    if (!playing) return;
    const [ls, le] = bounds(buf);
    node = ctx.createBufferSource(); node.buffer = buf; node.loop = true; node.loopStart = ls; node.loopEnd = le;
    node.connect(gain); node.start(0, ls);
    gain.gain.cancelScheduledValues(ctx.currentTime);
    gain.gain.setValueAtTime(gain.gain.value, ctx.currentTime);
    gain.gain.linearRampToValueAtTime(VOL, ctx.currentTime + 1.2);
  }
  function stopWA() {
    if (!ctx || !node) return;
    const n = node; node = null;
    gain.gain.cancelScheduledValues(ctx.currentTime);
    gain.gain.setValueAtTime(gain.gain.value, ctx.currentTime);
    gain.gain.linearRampToValueAtTime(0, ctx.currentTime + 0.4);
    setTimeout(() => { try { n.stop(); } catch (e) {} }, 450);
  }
  async function play() {
    playing = true; ui(true);
    try {
      if (AC) await startWA();
      else { el = el || Object.assign(new Audio(src), { loop: true, volume: VOL }); await el.play(); }
      return true;
    } catch (e) { playing = false; ui(false); return false; }
  }
  function stop() { playing = false; ui(false); if (el) el.pause(); stopWA(); }

  btn.hidden = false;
  btn.addEventListener("click", () => { if (playing) { stop(); save("off"); } else { play(); save("on"); } });

  // Musik menyala otomatis kecuali pengunjung pernah mematikannya.
  // Browser melarang suara sebelum ada interaksi. Dicoba langsung dulu; bila ditolak, dicoba lagi pada
  // setiap sentuhan/klik/tombol sampai berhasil (di HP, sentuhan untuk menggulir belum dihitung browser).
  if (saved() !== "off") {
    const ev = ["pointerup", "touchend", "click", "keydown", "mousedown"];
    let busy = false, done = false;
    const off = () => { done = true; ev.forEach((t) => removeEventListener(t, go, true)); };
    const go = (e) => {
      if (done || busy || playing) return;
      if (e && btn.contains(e.target)) return;
      busy = true;
      play().then((ok) => { busy = false; if (ok) off(); });
    };
    ev.forEach((t) => addEventListener(t, go, { capture: true, passive: true }));
    if (AC) {
      try {
        ctx = new AC(); gain = ctx.createGain(); gain.gain.value = 0; gain.connect(ctx.destination);
        if (ctx.state === "running") go();
      } catch (e) {}
    } else {
      el = Object.assign(new Audio(src), { loop: true, volume: VOL });
      el.play().then(() => { off(); playing = true; ui(true); }).catch(() => {});
    }
  }
  document.addEventListener("visibilitychange", () => { if (!ctx) return; if (document.hidden) ctx.suspend(); else if (playing) ctx.resume(); });
})();
