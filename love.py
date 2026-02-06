# love.py
# Generates a cute heart webpage: draws heart on open + shows her name in the middle + nice effects.
# Run: python love.py

from pathlib import Path

def escape_html(text: str) -> str:
    return (
        text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#39;")
    )

def build_html(her_name: str) -> str:
    name = escape_html(her_name.strip() or "حبيبتي")

    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>رسالة حب</title>

  <style>
    :root{{
      --pink1:#ff2d55;
      --pink2:#ff5aa5;
      --bg1:#fff;
      --bg2:#ffe6ef;
      --bg3:#ffd1e3;
    }}

    body{{
      margin:0;
      min-height:100vh;
      display:grid;
      place-items:center;
      background: radial-gradient(circle at top, var(--bg1), var(--bg2) 45%, var(--bg3) 100%);
      font-family: system-ui, -apple-system, Segoe UI, Roboto, Arial, "Noto Naskh Arabic", "Noto Sans Arabic", sans-serif;
      overflow:hidden;
    }}

    .card{{
      position:relative;
      text-align:center;
      padding: 26px 20px;
      border-radius: 22px;
      background: rgba(255,255,255,0.62);
      box-shadow: 0 18px 60px rgba(0,0,0,0.15);
      backdrop-filter: blur(8px);
      width: min(560px, 92vw);
    }}

    .frame{{
      position:relative;
      width: 320px;
      height: 320px;
      margin: 0 auto;
      display:grid;
      place-items:center;
      isolation:isolate;
    }}

    /* glow behind heart */
    .glow{{
      position:absolute;
      width: 220px;
      height: 220px;
      border-radius: 999px;
      background: radial-gradient(circle, rgba(255,45,85,0.35), rgba(255,45,85,0) 65%);
      filter: blur(2px);
      opacity:0;
      transform: scale(0.9);
      transition: opacity .8s ease, transform .8s ease;
      z-index:0;
    }}
    .glow.on{{
      opacity:1;
      transform: scale(1.05);
      animation: glowPulse 1.8s ease-in-out infinite;
    }}

    @keyframes glowPulse{{
      0%,100%{{ filter: blur(2px); transform: scale(1.02); }}
      50%{{ filter: blur(5px); transform: scale(1.10); }}
    }}

    /* Heart drawing */
    svg.heart-svg{{
      width: 260px;
      height: 260px;
      z-index:2;
      cursor:pointer;
      user-select:none;
      filter: drop-shadow(0 16px 30px rgba(255,45,85,0.25));
    }}

    #heartPath{{
      stroke: url(#grad);
      stroke-width: 14;
      fill: none;
      stroke-linecap: round;
      stroke-linejoin: round;
      stroke-dasharray: 1600;
      stroke-dashoffset: 1600;
    }}

    /* Draw animation (runs on load & when replay) */
    .draw #heartPath{{
      animation: drawHeart 2.6s ease forwards;
    }}

    @keyframes drawHeart{{
      to{{ stroke-dashoffset: 0; }}
    }}

    /* After draw: subtle heartbeat */
    .beat svg.heart-svg{{
      animation: beat 1.25s ease-in-out infinite;
    }}

    @keyframes beat{{
      0%,100%{{ transform: scale(1); }}
      50%{{ transform: scale(1.06); }}
    }}

    /* Name inside */
    .name{{
      position:absolute;
      z-index:3;
      top:50%;
      left:50%;
      transform: translate(-50%, -50%) scale(0.9);
      font-weight: 900;
      font-size: 34px;
      letter-spacing: .5px;
      opacity:0;
      color: white;
      text-shadow: 0 2px 16px rgba(0,0,0,0.25);
      padding: 6px 14px;
      border-radius: 14px;
      background: linear-gradient(135deg, rgba(255,45,85,0.90), rgba(255,90,165,0.80));
      box-shadow: 0 12px 35px rgba(255,45,85,0.25);
      backdrop-filter: blur(6px);
      user-select:none;
      pointer-events:none;
    }}

    .name.show{{
      opacity:1;
      transform: translate(-50%, -50%) scale(1);
      transition: opacity 1.0s ease, transform 1.0s cubic-bezier(.2,.9,.2,1.1);
      animation: nameShine 2.6s ease-in-out infinite;
    }}

    @keyframes nameShine{{
      0%,100%{{ filter: brightness(1); }}
      50%{{ filter: brightness(1.12); }}
    }}

    /* Sparkles around heart */
    .sparkle{{
      position:absolute;
      width: 10px; height:10px;
      border-radius: 50%;
      background: rgba(255,255,255,0.95);
      box-shadow: 0 0 18px rgba(255,255,255,0.9);
      opacity:0;
      z-index:1;
      pointer-events:none;
    }}
    .sparkle.on{{
      opacity:1;
      animation: pop 1.7s ease-in-out infinite;
    }}
    @keyframes pop{{
      0%{{ transform: scale(.7); opacity:.55; }}
      50%{{ transform: scale(1.25); opacity:1; }}
      100%{{ transform: scale(.7); opacity:.55; }}
    }}

    /* Floating hearts background */
    .bg-heart{{
      position:absolute;
      bottom:-40px;
      font-size: 18px;
      opacity:0;
      animation: rise 6.5s linear infinite;
      filter: drop-shadow(0 8px 10px rgba(0,0,0,0.15));
      user-select:none;
      pointer-events:none;
      z-index:0;
    }}

    @keyframes rise{{
      0%{{ transform: translateY(0) translateX(0) scale(0.9); opacity:0; }}
      10%{{ opacity:0.55; }}
      75%{{ opacity:0.55; }}
      100%{{ transform: translateY(-110vh) translateX(50px) scale(1.25); opacity:0; }}
    }}

    .hint{{
      margin-top: 12px;
      font-size: 13px;
      color: rgba(107,0,48,0.65);
    }}
  </style>
</head>

<body>
  <div class="card">
    <div id="stage" class="frame draw">
      <div id="glow" class="glow"></div>

      <svg class="heart-svg" viewBox="0 0 512 512" id="heartSvg" aria-label="heart">
        <defs>
          <linearGradient id="grad" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="#ff2d55"/>
            <stop offset="1" stop-color="#ff5aa5"/>
          </linearGradient>
        </defs>

        <path id="heartPath"
          d="M256 468s-38-22-76-48c-82-56-140-120-140-206
             0-70 48-118 112-118 44 0 80 22 104 60
             24-38 60-60 104-60 64 0 112 48 112 118
             0 86-58 150-140 206-38 26-76 48-76 48z" />
      </svg>

      <div id="name" class="name">{name}</div>

      <span class="sparkle" id="sp1" style="top: 42px; left: 52px;"></span>
      <span class="sparkle" id="sp2" style="top: 72px; right: 52px;"></span>
      <span class="sparkle" id="sp3" style="bottom: 70px; left: 68px;"></span>
      <span class="sparkle" id="sp4" style="bottom: 92px; right: 72px;"></span>
    </div>

    <div class="hint">اضغطي على القلب لإعادة التأثير 💞</div>
  </div>

  <script>
    const stage = document.getElementById("stage");
    const nameEl = document.getElementById("name");
    const glow = document.getElementById("glow");
    const heartSvg = document.getElementById("heartSvg");
    const sparkles = ["sp1","sp2","sp3","sp4"].map(id => document.getElementById(id));

    function startAnimation(){{
      stage.classList.remove("beat");
      stage.classList.remove("draw");
      nameEl.classList.remove("show");
      glow.classList.remove("on");
      sparkles.forEach(s => s.classList.remove("on"));

      // Force reflow so the CSS animation restarts
      void stage.offsetWidth;

      // Draw
      stage.classList.add("draw");

      // Show name + glow + sparkles near end of drawing
      setTimeout(() => {{
        nameEl.classList.add("show");
        glow.classList.add("on");
        sparkles.forEach((s,i) => {{
          s.classList.add("on");
          s.style.animationDelay = (i * 0.35) + "s";
        }});
      }}, 2300);

      // Heartbeat after drawing completes
      setTimeout(() => {{
        stage.classList.add("beat");
      }}, 2700);
    }}

    window.addEventListener("load", startAnimation);
    heartSvg.addEventListener("click", startAnimation);

    // Floating hearts background
    const colors = ["#ff2d55","#ff5aa5","#ff7bbd","#ff3b7a"];
    function spawnHeart(){{
      const h = document.createElement("div");
      h.className = "bg-heart";
      h.textContent = "❤";
      h.style.left = Math.random() * 100 + "vw";
      h.style.color = colors[Math.floor(Math.random() * colors.length)];
      h.style.animationDuration = (5 + Math.random() * 4) + "s";
      h.style.animationDelay = (Math.random() * 1.0) + "s";
      h.style.fontSize = (14 + Math.random() * 18) + "px";
      document.body.appendChild(h);
      setTimeout(() => h.remove(), 10000);
    }}
    setInterval(spawnHeart, 360);
  </script>
</body>
</html>
"""

def main() -> None:
    her_name = input("اكتب اسمها: ").strip()
    if not her_name:
        her_name = "حبيبتي"

    out_dir = Path("love_page")
    out_dir.mkdir(exist_ok=True)
    (out_dir / "index.html").write_text(build_html(her_name), encoding="utf-8")

    print("\n✅ تم إنشاء الصفحة بنجاح داخل مجلد: love_page")
    print("📄 افتح الملف: love_page/index.html")
    print("\nلتشغيلها كرابط محلي على جهازك:")
    print("1) افتح الطرفية داخل مجلد love_page")
    print("2) شغّل الأمر:")
    print("   python -m http.server 8000")
    print("3) افتح المتصفح على:")
    print("   http://localhost:8000\n")
    print("💡 إذا تريد رابط عام ترسله لها: ارفع مجلد love_page إلى GitHub Pages أو Netlify Drop.")

if __name__ == "__main__":
    main()
