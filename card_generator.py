"""
Card Generator for Hamara Gujranwala Facebook Page.
High-Impact Mobile News Poster Engine:
- Text-First Architecture: 70% of canvas dedicated to ultra-legible, high-contrast text.
- Compact Focal Photo (220px height) so the image never suffocates the data.
- Headline: 68-74px Jameel Noori Nastaleeq (Gold/White on Deep Crimson/Navy) with zero clipping.
- Bullet Points: 3 high-contrast, large-size points (34-38px) readable on mobile in 1 second.
"""

import os
import re
import shutil
import subprocess
from datetime import datetime
from PIL import Image
import base64

def get_browser_executable():
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        shutil.which("msedge"),
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser"
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    return shutil.which("google-chrome") or shutil.which("chromium") or "google-chrome"

FONTS_DIR = os.path.abspath("assets/fonts").replace("\\", "/")
DEFAULT_PHOTO = "assets/photos/civic_city.jpg"


def get_base64_image(file_path):
    if not file_path or not os.path.exists(file_path):
        file_path = DEFAULT_PHOTO
    ext = os.path.splitext(file_path)[1].lower()
    mime = "image/png" if ext == ".png" else "image/jpeg"
    with open(file_path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{data}"


def get_urdu_date(dt=None):
    months_ur = [
        "جنوری", "فروری", "مارچ", "اپریل", "مئی", "جون",
        "جولائی", "اگست", "ستمبر", "اکتوبر", "نومبر", "دسمبر"
    ]
    d = dt or datetime.now()
    return f"{d.day:02d} {months_ur[d.month - 1]} {d.year}ء"


def balance_headline_to_2_lines(headline):
    if "<br>" in headline:
        parts = headline.split("<br>")
        return [p.strip() for p in parts[:2]]
    if "\n" in headline:
        parts = headline.split("\n")
        return [p.strip() for p in parts[:2]]

    words = headline.strip().split()
    if len(words) <= 5:
        return [headline.strip(), ""]

    mid = (len(words) + 1) // 2
    dangling = ["نے", "کو", "کا", "کی", "کے", "پر", "سے", "میں", "اور", "کہ", "تک", "یا", "خلاف"]
    if mid < len(words) and words[mid - 1] in dangling and mid > 2:
        mid += 1

    return [" ".join(words[:mid]), " ".join(words[mid:])]


def extract_points(description):
    """Convert description into exactly 3 clean, impactful bullet points."""
    if isinstance(description, list):
        pts = [s.strip().lstrip("-• ") for s in description if s.strip()]
        return pts[:3]
    if isinstance(description, str):
        if "\n" in description:
            pts = [l.strip().lstrip("-• ") for l in description.split("\n") if l.strip()]
            return pts[:3]
        sentences = re.split(r"[۔.!]", description)
        pts = [s.strip().lstrip("-• ") for s in sentences if len(s.strip()) > 8]
        if pts:
            return pts[:3]
    return [
        "ضلعی انتظامیہ کی جانب سے شہریوں کی سہولت کے لیے اقدامات",
        "متعلقہ اداروں نے فوری عملدرآمد کے لیے ٹیمیں تشکیل دے دیں",
        "شہریوں کو مصدقہ اور باوثوق معلومات پر عمل کرنے کی ہدایت"
    ]


def generate_templated_news_card(
    headline,
    description="ضلعی انتظامیہ کی جانب سے شہریوں کے تحفظ اور سہولت کے لیے اہم اقدامات جاری ہیں۔",
    category="شہر کی خبریں",
    photo_path=None,
    date_str=None,
    source_str="حوالہ: مستند خبر کا ذریعہ",
    output_path="news_card.png",
    alert_badge=None
):
    """
    Renders high-impact, mobile-optimized 1080x1080 card:
    - Bold Jameel Noori Nastaleeq headline (70-74px)
    - Compact 220px photo strip
    - 3 large, bold bullet points (34px) in high contrast white card
    - Zero overflow or clipping
    """
    photo_b64 = get_base64_image(photo_path)
    h_lines = balance_headline_to_2_lines(headline)
    line1 = h_lines[0]
    line2 = h_lines[1] if len(h_lines) > 1 else ""

    points = extract_points(description)
    while len(points) < 3:
        points.append("شہریوں کو مصدقہ اور باوثوق ذرائع سے آگاہ رہنے کی تاکید")

    if not date_str:
        date_str = f"تاریخ: {get_urdu_date()}"
    elif not date_str.startswith("تاریخ:"):
        date_str = f"تاریخ: {date_str.lstrip('🗓️ ')}"

    if not source_str:
        source_str = "Hamara Gujranwala • Verified Report"

    badge_text = alert_badge or category or "اہم خبر"

    points_html = "".join([
        f'<div class="point-item"><div class="bullet-badge">✓</div><div class="point-content">{p}</div></div>'
        for p in points[:3]
    ])

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  @font-face {{
    font-family: 'JameelNooriNastaleeq';
    src: url('file:///{FONTS_DIR}/JameelNooriNastaleeq-Regular.ttf') format('truetype');
  }}
  @font-face {{
    font-family: 'NotoSansArabic';
    src: url('file:///{FONTS_DIR}/NotoSansArabic-Variable.ttf') format('truetype');
    font-weight: 700;
  }}
  @font-face {{
    font-family: 'Inter';
    src: url('file:///{FONTS_DIR}/Inter-Variable.ttf') format('truetype');
    font-weight: 700;
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    width: 1080px;
    height: 1080px;
    background: #0B1C2D;
    color: #FFFFFF;
    font-family: 'NotoSansArabic', sans-serif;
    position: relative;
    overflow: hidden;
    padding: 44px 50px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  /* Top Bar */
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 52px;
  }}
  .logo-group {{
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .brand-badge {{
    background: #FFE044;
    color: #0B1C2D;
    font-family: 'Inter', sans-serif;
    font-size: 24px;
    font-weight: 800;
    padding: 4px 12px;
    border-radius: 6px;
  }}
  .brand-text-ur {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 40px;
    color: #FFFFFF;
    direction: rtl;
    line-height: 1;
  }}
  .alert-pill {{
    background: #D90429;
    color: #FFFFFF;
    font-family: 'NotoSansArabic', sans-serif;
    font-size: 28px;
    font-weight: 700;
    padding: 6px 24px;
    border-radius: 30px;
    direction: rtl;
    box-shadow: 0 4px 12px rgba(217, 4, 41, 0.4);
  }}

  /* Big Shocking Headline Box (280px) */
  .headline-card {{
    background: linear-gradient(180deg, #700D22 0%, #4D0917 100%);
    border: 3px solid #FFE044;
    border-radius: 18px;
    padding: 30px 30px 15px;
    text-align: center;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
  }}
  .hl-row1 {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 68px;
    color: #FFE044;
    line-height: 1.45;
    text-align: center;
  }}
  .hl-row2 {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 56px;
    color: #FFFFFF;
    line-height: 1.45;
    text-align: center;
  }}

  /* Compact Photo Strip (220px) */
  .photo-strip {{
    width: 980px;
    height: 220px;
    border-radius: 14px;
    overflow: hidden;
    position: relative;
    border: 2px solid rgba(255, 255, 255, 0.15);
  }}
  .photo-strip img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 35%;
  }}
  .photo-tag {{
    position: absolute;
    bottom: 12px;
    right: 14px;
    background: rgba(11, 28, 45, 0.88);
    color: #FFE044;
    font-size: 24px;
    font-weight: 700;
    padding: 4px 16px;
    border-radius: 6px;
    direction: rtl;
  }}

  /* High Readability 3-Bullet Points Box */
  .points-card {{
    background: #F7F7F2;
    border-radius: 16px;
    padding: 20px 28px;
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    min-height: 280px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.3);
  }}
  .point-item {{
    display: flex;
    align-items: flex-start;
    gap: 16px;
    direction: rtl;
    text-align: right;
  }}
  .bullet-badge {{
    width: 32px;
    height: 32px;
    border-radius: 50%;
    background: #D90429;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    font-weight: 900;
    flex-shrink: 0;
    margin-top: 4px;
  }}
  .point-content {{
    font-family: 'NotoSansArabic', sans-serif;
    font-size: 32px;
    font-weight: 700;
    color: #111E2E;
    line-height: 1.35;
    word-break: break-word;
    overflow-wrap: break-word;
  }}

  /* Footer Authority Bar */
  .footer-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    padding: 6px 12px;
    border-top: 1px solid rgba(255, 255, 255, 0.18);
  }}
  .footer-source {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #9BB0C1;
    font-weight: 600;
  }}
  .footer-brand {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 36px;
    color: #FFE044;
    direction: rtl;
    line-height: 1;
  }}
</style>
</head>
<body>
  <!-- Top Bar -->
  <div class="top-bar">
    <div class="logo-group">
      <div class="brand-badge">HG</div>
      <div class="brand-text-ur">ہمارا گوجرانوالہ</div>
    </div>
    <div class="alert-pill">🚨 {badge_text}</div>
  </div>

  <!-- Big Shocking Headline Box -->
  <div class="headline-card">
    <div class="hl-row1">{line1}</div>
    {f'<div class="hl-row2">{line2}</div>' if line2 else ''}
  </div>

  <!-- Compact Photo Strip -->
  <div class="photo-strip">
    <img src="{photo_b64}" alt="Action Visual">
    <div class="photo-tag">📸 اہم ترین تفصیلات</div>
  </div>

  <!-- High-Readability 3 Key Bullet Points -->
  <div class="points-card">
    {points_html}
  </div>

  <!-- Footer Row -->
  <div class="footer-row">
    <div class="footer-source">{source_str} • {date_str}</div>
    <div class="footer-brand">سچی خبریں • ہماری آواز</div>
  </div>
</body>
</html>"""

    html_file = output_path.replace(".png", ".html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    browser_exe = get_browser_executable()
    cmd = [
        browser_exe,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--hide-scrollbars",
        "--window-size=1080,1080",
        f"--screenshot={os.path.abspath(output_path)}",
        os.path.abspath(html_file)
    ]
    subprocess.run(cmd, check=True)

    # 360 preview
    preview_path = output_path.replace(".png", "_preview_360.png")
    with Image.open(output_path) as img:
        img.resize((360, 360), Image.Resampling.LANCZOS).save(preview_path, "PNG")


def generate_hero_card(hero, output_path="hero_card.png"):
    """Render legendary hero / wrestler tribute using the high-impact format."""
    name_ur = hero.get("name_ur", "گوجرانوالہ کی عظیم شخصیت")
    tagline = hero.get("tagline", "شہرِ پہلواناں کا تاریخی فخر")
    headline = f"گوجرانوالہ کا فخر: {name_ur}<br>{tagline}"
    
    card_desc = hero.get("card_desc") or hero.get("story_ur", "")
    points = [
        "پہلوانی اور کھیلوں کی دنیا میں گوجرانوالہ کا نام عالمی سطح پر روشن کیا",
        f"{card_desc[:65]}۔۔۔",
        "شہرِ پہلواناں کی تاریخ میں سنہری حروف سے یاد رکھے جانے والے سپوت"
    ]
    generate_templated_news_card(
        headline=headline,
        description=points,
        category="شہر کا فخر",
        photo_path=hero.get("photo") or hero.get("photo_path") or "assets/photos/gama_pehlwan.jpg",
        source_str="ہمارا گوجرانوالہ • تاریخی ورثہ",
        output_path=output_path,
        alert_badge="🏆 تاریخ ساز شخصیت"
    )
