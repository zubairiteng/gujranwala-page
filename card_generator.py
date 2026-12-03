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
    font-family: 'NotoNastaliqBold';
    src: url('file:///{FONTS_DIR}/NotoNastaliqUrdu-Bold.ttf') format('truetype');
    font-weight: 700;
  }}
  @font-face {{
    font-family: 'JameelNooriNastaleeq';
    src: url('file:///{FONTS_DIR}/JameelNooriNastaleeq-Regular.ttf') format('truetype');
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  html, body {{
    width: 1080px;
    height: 1080px;
    background: #08101E;
    color: #FFFFFF;
    font-family: 'JameelNooriNastaleeq', serif;
    position: relative;
    overflow: hidden;
  }}

  .bg-photo {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 700px;
    object-fit: cover;
    object-position: center 30%;
    z-index: 1;
  }}
  .bg-scrim {{
    position: absolute;
    inset: 0;
    background: linear-gradient(
      180deg,
      rgba(6, 12, 24, 0.25) 0%,
      rgba(6, 12, 24, 0.58) 38%,
      rgba(8, 16, 30, 0.95) 62%,
      rgba(8, 16, 30, 0.99) 100%
    );
    z-index: 2;
  }}

  .content {{
    position: relative;
    z-index: 3;
    width: 1080px;
    height: 1080px;
    padding: 18px 22px 18px 22px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  /* Top Bar */
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
  }}
  .brand-text-ur {{
    background: rgba(8, 16, 30, 0.88);
    border: 2px solid #FFE600;
    color: #FFFFFF;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 28px;
    line-height: 1.5;
    padding: 4px 22px 8px 22px;
    border-radius: 999px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.45);
  }}
  .alert-pill {{
    background: #D90429;
    color: #FFFFFF;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 28px;
    line-height: 1.5;
    padding: 4px 24px 8px 24px;
    border-radius: 10px;
    border: 2px solid #FFFFFF;
    box-shadow: 0 4px 16px rgba(0,0,0,0.5);
  }}

  .photo-window {{
    height: 120px;
  }}

  /* Big Shocking Headline Box */
  .headline-card {{
    background: linear-gradient(135deg, #B8001F 0%, #7A0014 100%);
    border: 3px solid #FFFFFF;
    border-radius: 16px;
    padding: 36px 24px 18px 24px;
    text-align: center;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.65);
  }}
  .hl-row1 {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 66px;
    color: #FFE600;
    line-height: 1.4;
    text-align: center;
    text-shadow: 0 4px 12px rgba(0,0,0,0.75);
  }}
  .hl-row2 {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 50px;
    color: #FFFFFF;
    line-height: 1.45;
    margin-top: 26px;
    text-align: center;
    text-shadow: 0 3px 10px rgba(0,0,0,0.65);
  }}

  /* High Readability 3-Bullet Points Box */
  .points-card {{
    background: #FAF8F2;
    border-radius: 14px;
    padding: 14px 22px;
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    gap: 8px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.45);
  }}
  .point-item {{
    display: flex;
    align-items: center;
    gap: 14px;
    direction: rtl;
    text-align: right;
  }}
  .bullet-badge {{
    width: 30px;
    height: 30px;
    border-radius: 50%;
    background: #B8001F;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    font-weight: 900;
    flex-shrink: 0;
  }}
  .point-content {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 46px;
    color: #08101E;
    line-height: 1.3;
    word-break: break-word;
    overflow-wrap: break-word;
  }}

  /* Bottom Yellow Alert Bar */
  .footer-row {{
    background: #FFE600;
    color: #08101E;
    border-radius: 10px;
    border: 2px solid #FFFFFF;
    padding: 6px 20px 10px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: rtl;
  }}
  .footer-brand {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 26px;
    color: #08101E;
    line-height: 1.4;
  }}
  .footer-source {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 34px;
    color: #7A0014;
    line-height: 1.2;
  }}
</style>
</head>
<body>
  <img class="bg-photo" src="{photo_b64}" alt="Background">
  <div class="bg-scrim"></div>
  <div class="content">
    <!-- Top Bar -->
    <div class="top-bar">
      <div class="brand-text-ur">ہمارا گوجرانوالہ</div>
      <div class="alert-pill">{badge_text}</div>
    </div>

    <div class="photo-window"></div>

    <!-- Big Shocking Headline Box -->
    <div class="headline-card">
      <div class="hl-row1">{line1}</div>
      {f'<div class="hl-row2">{line2}</div>' if line2 else ''}
    </div>

    <!-- High-Readability 3 Key Bullet Points -->
    <div class="points-card">
      {points_html}
    </div>

    <!-- Footer Row -->
    <div class="footer-row">
      <div class="footer-brand">ہمارا گوجرانوالہ • سچی خبر</div>
      <div class="footer-source">{date_str}</div>
    </div>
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
