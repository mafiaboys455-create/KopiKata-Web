from flask import Flask, render_template_string
import os

# ==============================
# GANTI NAMA WEB DI SINI
# ==============================
NAMA_WEB = "KopiKata"
TAGLINE = "Satu Tegukan, Seribu Cerita"
# ==============================

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{{ nama_web }} — Sisfo Kafe</title>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet"/>
  <style>
    :root {
      --bg:        #0d0a14;
      --surface:   #160f26;
      --card:      #1e1535;
      --border:    #2e2050;
      --purple1:   #7c3aed;
      --purple2:   #a855f7;
      --purple3:   #d8b4fe;
      --accent:    #f0abfc;
      --gold:      #fbbf24;
      --text:      #f5f0ff;
      --muted:     #9d8fbf;
      --radius:    18px;
    }

    * { margin: 0; padding: 0; box-sizing: border-box; }

    body {
      background: var(--bg);
      color: var(--text);
      font-family: 'DM Sans', sans-serif;
      overflow-x: hidden;
    }

    /* ── ANIMATED BACKGROUND ── */
    body::before {
      content: '';
      position: fixed; inset: 0; z-index: 0;
      background:
        radial-gradient(ellipse 80% 60% at 20% 10%, rgba(124,58,237,0.22) 0%, transparent 60%),
        radial-gradient(ellipse 60% 80% at 80% 90%, rgba(168,85,247,0.18) 0%, transparent 60%),
        radial-gradient(ellipse 50% 40% at 60% 50%, rgba(240,171,252,0.07) 0%, transparent 60%);
      pointer-events: none;
      animation: bgShift 12s ease-in-out infinite alternate;
    }
    @keyframes bgShift {
      from { opacity: 1; }
      to   { opacity: 0.7; filter: hue-rotate(20deg); }
    }

    /* floating orbs */
    .orb {
      position: fixed; border-radius: 50%;
      filter: blur(80px); opacity: 0.15; pointer-events: none; z-index: 0;
      animation: float 18s ease-in-out infinite;
    }
    .orb1 { width:400px; height:400px; background:var(--purple1); top:-100px; left:-100px; }
    .orb2 { width:300px; height:300px; background:var(--purple2); bottom:-80px; right:-80px; animation-delay:-6s; }
    .orb3 { width:200px; height:200px; background:var(--accent); top:50%; left:50%; animation-delay:-3s; }
    @keyframes float {
      0%,100% { transform: translate(0,0) scale(1); }
      50%      { transform: translate(30px,-30px) scale(1.05); }
    }

    main { position: relative; z-index: 1; }

    /* ── NAVBAR ── */
    nav {
      display: flex; align-items: center; justify-content: space-between;
      padding: 20px 60px;
      backdrop-filter: blur(20px);
      background: rgba(13,10,20,0.6);
      border-bottom: 1px solid var(--border);
      position: sticky; top: 0; z-index: 100;
    }
    .logo {
      font-family: 'Playfair Display', serif;
      font-size: 1.8rem; font-weight: 900;
      background: linear-gradient(135deg, var(--purple2), var(--accent));
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      letter-spacing: -0.5px;
    }
    .nav-links { display: flex; gap: 32px; }
    .nav-links a {
      color: var(--muted); text-decoration: none; font-size: 0.9rem;
      font-weight: 500; letter-spacing: 0.5px; transition: color 0.2s;
    }
    .nav-links a:hover { color: var(--accent); }

    /* ── HERO ── */
    .hero {
      text-align: center;
      padding: 110px 20px 80px;
    }
    .hero-badge {
      display: inline-block;
      background: rgba(124,58,237,0.2);
      border: 1px solid var(--purple1);
      color: var(--purple3);
      font-size: 0.75rem; font-weight: 500; letter-spacing: 2px;
      text-transform: uppercase;
      padding: 6px 18px; border-radius: 999px; margin-bottom: 24px;
    }
    .hero h1 {
      font-family: 'Playfair Display', serif;
      font-size: clamp(3rem, 8vw, 6rem);
      font-weight: 900; line-height: 1.05;
      background: linear-gradient(135deg, #fff 0%, var(--purple3) 50%, var(--accent) 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      margin-bottom: 20px;
    }
    .hero p {
      color: var(--muted); font-size: 1.15rem; max-width: 500px; margin: 0 auto 40px;
    }
    .hero-cta {
      display: inline-block;
      background: linear-gradient(135deg, var(--purple1), var(--purple2));
      color: #fff; text-decoration: none;
      padding: 14px 36px; border-radius: 999px;
      font-weight: 500; font-size: 0.95rem;
      box-shadow: 0 8px 32px rgba(124,58,237,0.4);
      transition: transform 0.2s, box-shadow 0.2s;
    }
    .hero-cta:hover {
      transform: translateY(-2px);
      box-shadow: 0 12px 40px rgba(124,58,237,0.55);
    }

    /* ── SECTION TITLES ── */
    .section { padding: 80px 40px; max-width: 1200px; margin: 0 auto; }
    .section-head {
      text-align: center; margin-bottom: 56px;
    }
    .section-head h2 {
      font-family: 'Playfair Display', serif;
      font-size: 2.4rem; font-weight: 700;
      background: linear-gradient(135deg, var(--purple3), var(--accent));
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      margin-bottom: 10px;
    }
    .section-head p { color: var(--muted); font-size: 1rem; }

    /* ── MENU GRID ── */
    .menu-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
      gap: 24px;
    }
    .menu-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 28px 22px;
      position: relative; overflow: hidden;
      transition: transform 0.3s, box-shadow 0.3s, border-color 0.3s;
      cursor: pointer;
    }
    .menu-card::before {
      content: '';
      position: absolute; inset: 0;
      background: linear-gradient(135deg, rgba(124,58,237,0.08), transparent);
      opacity: 0; transition: opacity 0.3s;
    }
    .menu-card:hover {
      transform: translateY(-6px);
      box-shadow: 0 20px 60px rgba(124,58,237,0.25);
      border-color: var(--purple1);
    }
    .menu-card:hover::before { opacity: 1; }

    .card-emoji { font-size: 2.2rem; margin-bottom: 14px; display: block; }
    .card-rank {
      position: absolute; top: 16px; right: 16px;
      background: rgba(124,58,237,0.3); border: 1px solid var(--purple1);
      color: var(--purple3); font-size: 0.7rem; font-weight: 700;
      padding: 4px 10px; border-radius: 999px; letter-spacing: 1px;
    }
    .card-rank.hot {
      background: rgba(251,191,36,0.15); border-color: var(--gold);
      color: var(--gold);
    }
    .card-name {
      font-family: 'Playfair Display', serif;
      font-size: 1.1rem; font-weight: 700; margin-bottom: 6px;
    }
    .card-desc { color: var(--muted); font-size: 0.82rem; line-height: 1.5; margin-bottom: 14px; }
    .card-price {
      font-size: 1rem; font-weight: 600;
      color: var(--accent);
    }
    .card-tag {
      display: inline-block; margin-top: 8px;
      background: rgba(168,85,247,0.15); color: var(--purple3);
      font-size: 0.7rem; padding: 3px 10px; border-radius: 999px;
    }

    /* ── ORDER AREA ── */
    .order-section {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 24px;
      padding: 48px;
      max-width: 800px; margin: 0 auto;
    }
    .order-section h3 {
      font-family: 'Playfair Display', serif;
      font-size: 1.8rem; margin-bottom: 28px;
      background: linear-gradient(135deg, var(--purple3), var(--accent));
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
    .form-group { display: flex; flex-direction: column; gap: 8px; }
    .form-group label { font-size: 0.82rem; color: var(--muted); font-weight: 500; letter-spacing: 0.5px; }
    .form-group input,
    .form-group select,
    .form-group textarea {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 10px;
      color: var(--text);
      padding: 12px 16px;
      font-family: 'DM Sans', sans-serif;
      font-size: 0.9rem;
      outline: none;
      transition: border-color 0.2s;
    }
    .form-group input:focus,
    .form-group select:focus,
    .form-group textarea:focus { border-color: var(--purple1); }
    .form-group select option { background: var(--card); }
    .form-group textarea { resize: vertical; min-height: 80px; }
    .btn-order {
      width: 100%; margin-top: 20px;
      background: linear-gradient(135deg, var(--purple1), var(--purple2));
      color: #fff; border: none; cursor: pointer;
      padding: 15px; border-radius: 12px;
      font-family: 'DM Sans', sans-serif;
      font-size: 1rem; font-weight: 600; letter-spacing: 0.5px;
      transition: opacity 0.2s, transform 0.2s;
      box-shadow: 0 8px 32px rgba(124,58,237,0.4);
    }
    .btn-order:hover { opacity: 0.9; transform: translateY(-1px); }
    .order-success {
      display: none; text-align: center; padding: 28px;
      color: var(--purple3); font-size: 1.1rem;
    }
    .order-success .big { font-size: 3rem; margin-bottom: 12px; }

    /* ── INFO CARDS ── */
    .info-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; }
    .info-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 28px 22px; text-align: center;
    }
    .info-icon { font-size: 2rem; margin-bottom: 12px; }
    .info-title { font-weight: 600; margin-bottom: 6px; font-size: 0.95rem; }
    .info-val { color: var(--muted); font-size: 0.85rem; }

    /* ── FOOTER ── */
    footer {
      text-align: center;
      padding: 40px 20px;
      color: var(--muted); font-size: 0.82rem;
      border-top: 1px solid var(--border);
    }
    footer span { color: var(--purple3); }

    /* ── SCROLL REVEAL ── */
    .reveal { opacity: 0; transform: translateY(30px); transition: opacity 0.6s ease, transform 0.6s ease; }
    .reveal.visible { opacity: 1; transform: none; }

    @media (max-width: 768px) {
      nav { padding: 16px 20px; }
      .nav-links { display: none; }
      .section { padding: 60px 20px; }
      .form-row { grid-template-columns: 1fr; }
      .order-section { padding: 28px 20px; }
    }
  </style>
</head>
<body>
<div class="orb orb1"></div>
<div class="orb orb2"></div>
<div class="orb orb3"></div>

<main>
  <!-- NAVBAR -->
  <nav>
    <div class="logo">{{ nama_web }}</div>
    <div class="nav-links">
      <a href="#menu">Menu</a>
      <a href="#pesan">Pesan</a>
      <a href="#info">Info</a>
    </div>
  </nav>

  <!-- HERO -->
  <section class="hero reveal">
    <div class="hero-badge">☕ Sistem Informasi Kafe</div>
    <h1>{{ nama_web }}</h1>
    <p>{{ tagline }}</p>
    <a href="#menu" class="hero-cta">Lihat Menu Trending →</a>
  </section>

  <!-- MENU -->
  <section class="section reveal" id="menu">
    <div class="section-head">
      <h2>Menu Trending 🔥</h2>
      <p>Pilihan favorit anak muda yang lagi hits banget sekarang</p>
    </div>
    <div class="menu-grid">

      <div class="menu-card reveal">
        <span class="card-rank hot">🔥 #1</span>
        <span class="card-emoji">🧋</span>
        <div class="card-name">Brown Sugar Boba Latte</div>
        <div class="card-desc">Susu segar, espresso, sirup gula merah, topping boba kenyal.</div>
        <div class="card-price">Rp 35.000</div>
        <span class="card-tag">Best Seller</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank hot">🔥 #2</span>
        <span class="card-emoji">🍵</span>
        <div class="card-name">Matcha Latte Oat</div>
        <div class="card-desc">Matcha Jepang premium, oat milk creamy, sedikit madu organik.</div>
        <div class="card-price">Rp 38.000</div>
        <span class="card-tag">Healthy Pick</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank">☕ #3</span>
        <span class="card-emoji">🌸</span>
        <div class="card-name">Sakura Cold Brew</div>
        <div class="card-desc">Cold brew 18 jam, sirup sakura Jepang, foam susu lembut.</div>
        <div class="card-price">Rp 40.000</div>
        <span class="card-tag">New Arrival</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank">☕ #4</span>
        <span class="card-emoji">🍫</span>
        <div class="card-name">Dark Choco Espresso</div>
        <div class="card-desc">Espresso double shot, cokelat hitam 70%, topped whipped cream.</div>
        <div class="card-price">Rp 33.000</div>
        <span class="card-tag">Mood Booster</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank">☕ #5</span>
        <span class="card-emoji">🧊</span>
        <div class="card-name">Dirty Iced Chai Latte</div>
        <div class="card-desc">Chai spiced tea, espresso shot, susu full cream, es serut.</div>
        <div class="card-price">Rp 36.000</div>
        <span class="card-tag">Viral TikTok</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank">☕ #6</span>
        <span class="card-emoji">🍋</span>
        <div class="card-name">Yuzu Sparkling Americano</div>
        <div class="card-desc">Americano segar, soda yuzu citrus Jepang, ice cube besar.</div>
        <div class="card-price">Rp 37.000</div>
        <span class="card-tag">Refreshing</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank">🍰 #7</span>
        <span class="card-emoji">🫐</span>
        <div class="card-name">Blueberry Cheesecake Latte</div>
        <div class="card-desc">Espresso, sirup blueberry, cream cheese foam tebal di atas.</div>
        <div class="card-price">Rp 42.000</div>
        <span class="card-tag">Instagramable</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank">🍰 #8</span>
        <span class="card-emoji">🌿</span>
        <div class="card-name">Pandan Coconut Latte</div>
        <div class="card-desc">Espresso lokal, santan kelapa muda, ekstrak pandan asli.</div>
        <div class="card-price">Rp 34.000</div>
        <span class="card-tag">Local Flavor</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank">🍰 #9</span>
        <span class="card-emoji">🍯</span>
        <div class="card-name">Honey Lavender Cortado</div>
        <div class="card-desc">Espresso ristretto, madu asli, susu oat, bunga lavender.</div>
        <div class="card-price">Rp 39.000</div>
        <span class="card-tag">Aesthetic</span>
      </div>

      <div class="menu-card reveal">
        <span class="card-rank">🍰 #10</span>
        <span class="card-emoji">🍑</span>
        <div class="card-name">Peach Oolong Fizz</div>
        <div class="card-desc">Teh oolong dingin, sirup persik, soda water, jelly leci.</div>
        <div class="card-price">Rp 32.000</div>
        <span class="card-tag">Non-Coffee</span>
      </div>

    </div>
  </section>

  <!-- ORDER FORM -->
  <section class="section reveal" id="pesan">
    <div class="section-head">
      <h2>Ruang Pesanan 📋</h2>
      <p>Pesan sekarang, siap disajikan dengan cinta</p>
    </div>
    <div class="order-section">
      <h3>Form Pemesanan</h3>
      <div id="orderForm">
        <div class="form-row">
          <div class="form-group">
            <label>NAMA PEMESAN</label>
            <input type="text" id="nama" placeholder="Nama kamu..." />
          </div>
          <div class="form-group">
            <label>NOMOR MEJA</label>
            <input type="text" id="meja" placeholder="Contoh: Meja 3" />
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label>PILIHAN MENU</label>
            <select id="menu-pilih">
              <option value="">— Pilih menu —</option>
              <option>Brown Sugar Boba Latte — Rp 35.000</option>
              <option>Matcha Latte Oat — Rp 38.000</option>
              <option>Sakura Cold Brew — Rp 40.000</option>
              <option>Dark Choco Espresso — Rp 33.000</option>
              <option>Dirty Iced Chai Latte — Rp 36.000</option>
              <option>Yuzu Sparkling Americano — Rp 37.000</option>
              <option>Blueberry Cheesecake Latte — Rp 42.000</option>
              <option>Pandan Coconut Latte — Rp 34.000</option>
              <option>Honey Lavender Cortado — Rp 39.000</option>
              <option>Peach Oolong Fizz — Rp 32.000</option>
            </select>
          </div>
          <div class="form-group">
            <label>JUMLAH</label>
            <input type="number" id="jumlah" min="1" max="20" placeholder="1" value="1" />
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label>TINGKAT KEMANISAN</label>
            <select id="manis">
              <option>Normal (100%)</option>
              <option>Kurang Manis (75%)</option>
              <option>Sedikit Manis (50%)</option>
              <option>Tanpa Gula (0%)</option>
            </select>
          </div>
          <div class="form-group">
            <label>SUHU</label>
            <select id="suhu">
              <option>Dingin (Iced)</option>
              <option>Panas (Hot)</option>
            </select>
          </div>
        </div>
        <div class="form-group">
          <label>CATATAN KHUSUS</label>
          <textarea id="catatan" placeholder="Contoh: tanpa topping, extra foam, dll..."></textarea>
        </div>
        <button class="btn-order" onclick="submitOrder()">☕ Kirim Pesanan</button>
      </div>
      <div class="order-success" id="successMsg">
        <div class="big">✅</div>
        <strong>Pesanan berhasil dikirim!</strong><br/>
        <span id="orderSummary"></span><br/><br/>
        Pesananmu sedang kami siapkan dengan penuh cinta 💜
      </div>
    </div>
  </section>

  <!-- INFO -->
  <section class="section reveal" id="info">
    <div class="section-head">
      <h2>Informasi Kafe</h2>
      <p>Semua yang perlu kamu tahu tentang {{ nama_web }}</p>
    </div>
    <div class="info-grid">
      <div class="info-card reveal">
        <div class="info-icon">📍</div>
        <div class="info-title">Lokasi</div>
        <div class="info-val">Jl. Kopi Indah No. 88<br/>Makassar, Sulawesi Selatan</div>
      </div>
      <div class="info-card reveal">
        <div class="info-icon">🕐</div>
        <div class="info-title">Jam Operasional</div>
        <div class="info-val">Setiap Hari<br/>07.00 – 23.00 WITA</div>
      </div>
      <div class="info-card reveal">
        <div class="info-icon">📱</div>
        <div class="info-title">Kontak</div>
        <div class="info-val">@kopikata.id<br/>+62 812-0000-0000</div>
      </div>
      <div class="info-card reveal">
        <div class="info-icon">💳</div>
        <div class="info-title">Pembayaran</div>
        <div class="info-val">Tunai, QRIS, GoPay<br/>OVO, Dana, Transfer</div>
      </div>
      <div class="info-card reveal">
        <div class="info-icon">🛵</div>
        <div class="info-title">Layanan</div>
        <div class="info-val">Dine In · Take Away<br/>Delivery (GoFood/Grab)</div>
      </div>
      <div class="info-card reveal">
        <div class="info-icon">🌐</div>
        <div class="info-title">WiFi</div>
        <div class="info-val">KopiKata_Guest<br/>Gratis untuk pelanggan</div>
      </div>
    </div>
  </section>
</main>

<footer>
  © 2025 <span>{{ nama_web }}</span> — Dibuat dengan 💜 untuk para pecinta kopi
</footer>

<script>
  // Scroll reveal
  const reveals = document.querySelectorAll('.reveal');
  const observer = new IntersectionObserver(entries => {
    entries.forEach((e, i) => {
      if (e.isIntersecting) {
        setTimeout(() => e.target.classList.add('visible'), i * 60);
      }
    });
  }, { threshold: 0.1 });
  reveals.forEach(r => observer.observe(r));

  // Order submit
  function submitOrder() {
    const nama = document.getElementById('nama').value.trim();
    const meja = document.getElementById('meja').value.trim();
    const menu = document.getElementById('menu-pilih').value;
    const jumlah = document.getElementById('jumlah').value;
    if (!nama || !menu) {
      alert('Mohon isi nama dan pilih menu terlebih dahulu!');
      return;
    }
    document.getElementById('orderSummary').textContent =
      nama + ' · ' + meja + ' · ' + jumlah + 'x ' + menu;
    document.getElementById('orderForm').style.display = 'none';
    document.getElementById('successMsg').style.display = 'block';
  }
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, nama_web=NAMA_WEB, tagline=TAGLINE)

if __name__ == "__main__":
    # host="0.0.0.0" agar bisa diakses dari perangkat lain di jaringan yang sama
    app.run(debug=True, host="0.0.0.0", port=5000)
