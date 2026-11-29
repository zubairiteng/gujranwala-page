"""
Hamara Gujranwala (ہمارا گوجرانوالہ) Broadcast Poster Engine.
Generates 1080x1350 px bespoke news posters tailored specifically to each story:
- Consistent Brand Identity:
  * Page Name: "ہمارا گوجرانوالہ" placed at top as a small, readable brand mark.
  * Rendered using UL Sajid Heading Regular.
- Distinct Compositions per Story:
  1. Data-Led Public Alert (AQI & Weather)
  2. Breaking Local Crime / Raid Investigation (Photo-Dominant Hero Frame)
  3. Public Utilities / Infrastructure Relief (Split-Metric Hero Numbers)
  4. Free Public Opportunity / Healthcare Service (3-Benefit Placard & Location/Timing)
  5. National Milestone with Local Value (Cinematic Editorial Frame & Dual-Impact Cards)
  6. Urgent Travel & Road Safety Advisory (Hazard Warning, Route Strip & Emergency Helpline)
- Typography:
  * Headlines: UL Sajid Heading Regular (76-88px)
  * Body & Details: AlQalam Taj Nastaleeq Regular (48-58px)
  * Numbers: Barlow Condensed ExtraBold (86-190px)
- Exports:
  * 1080x1350 master PNG
  * 360x450 mobile preview PNG
"""

import os
import sys
import base64
import subprocess
import shutil
from PIL import Image

FONTS_DIR = os.path.abspath("assets/fonts").replace("\\", "/")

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


def get_base64_image(file_path):
    if not file_path or not os.path.exists(file_path):
        return ""
    ext = os.path.splitext(file_path)[1].lower()
    mime = "image/png" if ext == ".png" else "image/jpeg"
    with open(file_path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{data}"


def render_poster(html_content, output_png, width=1080, height=1350):
    os.makedirs(os.path.dirname(os.path.abspath(output_png)), exist_ok=True)
    html_file = output_png.replace(".png", ".html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    browser_exe = get_browser_executable()
    cmd = [
        browser_exe,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--hide-scrollbars",
        f"--window-size={width},{height}",
        f"--screenshot={os.path.abspath(output_png)}",
        os.path.abspath(html_file)
    ]
    subprocess.run(cmd, check=True)

    # 360px mobile preview
    preview_png = output_png.replace(".png", "_preview_360.png")
    with Image.open(output_png) as img:
        img_preview = img.resize((360, 450), Image.Resampling.LANCZOS)
        img_preview.save(preview_png, "PNG")

    print(f"✅ Master 1080x1350: {output_png}")
    print(f"📱 Mobile Preview:   {preview_png}")
    return output_png, preview_png


FONTS_CSS = f"""
  @font-face {{
    font-family: 'ULSajidHeading';
    src: url('file:///{FONTS_DIR}/UL-Sajid-Heading-Regular.ttf') format('truetype');
  }}
  @font-face {{
    font-family: 'AlQalamTajNastaleeq';
    src: url('file:///{FONTS_DIR}/AlQalamTajNastaleeq-Regular.ttf') format('truetype');
  }}
  @font-face {{
    font-family: 'Inter';
    src: url('file:///{FONTS_DIR}/Inter-Variable.ttf') format('truetype');
    font-weight: 700;
  }}
  @font-face {{
    font-family: 'BarlowCondensed';
    src: url('file:///{FONTS_DIR}/BarlowCondensed-ExtraBold.ttf') format('truetype');
    font-weight: 800;
  }}
"""

BRAND_HEADER_HTML = """
    <div class="hg-brand-mark">
      <span class="hg-dot">●</span>
      <span class="hg-name">ہمارا گوجرانوالہ</span>
    </div>
"""

BRAND_HEADER_CSS = """
  .hg-brand-mark {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(0, 0, 0, 0.65);
    border: 1.5px solid rgba(255, 224, 68, 0.7);
    border-radius: 30px;
    padding: 4px 18px 4px 14px;
    direction: rtl;
  }
  .hg-dot {
    color: #E60026;
    font-size: 16px;
    line-height: 1;
  }
  .hg-name {
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 30px;
    color: #FFFFFF;
    line-height: 1;
  }
"""


# ==============================================================================
# POST 1: DATA-LED PUBLIC ALERT (AQI & SMOG)
# ==============================================================================
def render_post_1_aqi(
    output_png="renders_hg/post_1_aqi_alert.png",
    aqi_value="318",
    pm25_val="248 µg/m³",
    temp_val="18°C",
    wind_val="4 km/h",
    humidity_val="68%",
    date_str="29 نومبر 2026ء",
    time_str="صبح 8:00 بجے"
):
    bg_b64 = get_base64_image("assets/photos/gujranwala_clock_tower_v2.jpg")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1080px;
    height: 1350px;
    position: relative;
    overflow: hidden;
    background: #080204;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20px 18px 22px 18px;
  }}
  .bg-img {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 520px;
    z-index: 0;
    object-fit: cover;
    object-position: left 25%;
    filter: brightness(0.90) contrast(1.05);
  }}
  .bg-gradient {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1350px;
    z-index: 1;
    background: linear-gradient(180deg, 
      rgba(8, 2, 4, 0.20) 0%, 
      rgba(8, 2, 4, 0.45) 26%, 
      rgba(8, 2, 4, 0.92) 42%, 
      #080204 55%, 
      #040102 100%);
  }}
  .content {{
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 60px;
  }}
  {BRAND_HEADER_CSS}
  .category-badge {{
    background: linear-gradient(135deg, #D90429 0%, #700D22 100%);
    border: 2px solid #FFE044;
    border-radius: 12px;
    padding: 6px 28px;
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 38px;
    color: #FFFFFF;
  }}

  .headline-banner {{
    background: #FFFFFF;
    border-radius: 18px;
    padding: 12px 26px 10px;
    margin: 6px 0;
    text-align: center;
    box-shadow: 0 8px 24px rgba(0,0,0,0.6);
    border: 3.5px solid #FFE044;
  }}
  .headline-text {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 88px;
    color: #0E1726;
    line-height: 1.25;
  }}

  .datetime-row {{
    background: rgba(22, 6, 9, 0.94);
    border: 1.5px solid rgba(255, 255, 255, 0.4);
    border-radius: 12px;
    padding: 6px 28px;
    margin: 2px auto 6px;
    display: flex;
    align-items: center;
    gap: 20px;
    direction: rtl;
    font-family: 'Inter', sans-serif;
    font-size: 30px;
    font-weight: 700;
    color: #FFFFFF;
  }}
  .dt-urdu {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 36px;
  }}

  .aqi-card {{
    background: linear-gradient(180deg, #7A0A1C 0%, #4D030F 100%);
    border: 4px solid #FFE044;
    border-radius: 24px;
    padding: 16px 30px;
    margin: 6px 0;
    box-shadow: 0 10px 32px rgba(217, 4, 41, 0.55);
    display: flex;
    align-items: center;
    justify-content: space-between;
    direction: ltr;
    height: 300px;
  }}
  .aqi-label-group {{
    display: flex;
    flex-direction: column;
    align-items: flex-start;
  }}
  .aqi-main-label {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 94px;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 0.85;
  }}
  .aqi-sub-label {{
    font-family: 'Inter', sans-serif;
    font-size: 26px;
    color: #FFE044;
    font-weight: 800;
  }}
  .aqi-sep {{
    width: 3.5px;
    height: 140px;
    background: rgba(255, 255, 255, 0.35);
  }}
  .aqi-number {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 190px;
    font-weight: 800;
    color: #FFE044;
    line-height: 0.78;
    letter-spacing: -5px;
    text-shadow: 0 6px 24px rgba(255, 224, 68, 0.55);
  }}
  .aqi-status-pill {{
    background: #D90429;
    border: 2.5px solid #FFFFFF;
    border-radius: 16px;
    padding: 8px 24px;
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  .aqi-status-title {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 52px;
    color: #FFFFFF;
    line-height: 1.1;
    white-space: nowrap;
  }}
  .aqi-status-sub {{
    font-family: 'Inter', sans-serif;
    font-size: 24px;
    font-weight: 800;
    color: #FFE044;
    text-transform: uppercase;
  }}
  .gasmask-svg {{
    width: 105px;
    height: 105px;
    filter: drop-shadow(0 4px 14px rgba(0,0,0,0.6));
  }}

  .pm25-row {{
    background: #FFFFFF;
    color: #0E1726;
    border-radius: 12px;
    padding: 6px 40px;
    margin: 2px auto 8px;
    font-family: 'Inter', sans-serif;
    font-size: 34px;
    font-weight: 800;
    box-shadow: 0 4px 14px rgba(0,0,0,0.3);
  }}

  .weather-row {{
    display: flex;
    justify-content: space-between;
    gap: 16px;
    direction: rtl;
    margin: 6px 0;
  }}
  .weather-box {{
    flex: 1;
    background: #FFFFFF;
    border-radius: 16px;
    padding: 12px 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    color: #0E1726;
    box-shadow: 0 6px 16px rgba(0,0,0,0.35);
  }}
  .wb-icon {{ font-size: 36px; }}
  .wb-label {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 38px;
    color: #334155;
    line-height: 1;
  }}
  .wb-val {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 48px;
    font-weight: 800;
    color: #0F172A;
    direction: ltr;
    display: inline-block;
  }}

  .advisory-ribbon {{
    background: linear-gradient(90deg, #FFE044 0%, #FBBF24 100%);
    border-radius: 14px;
    padding: 10px 24px 8px;
    text-align: center;
    margin: 8px 0 6px;
    box-shadow: 0 4px 14px rgba(251, 191, 36, 0.4);
  }}
  .advisory-title {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 56px;
    color: #0E1726;
    line-height: 1.1;
  }}

  .advisory-grid {{
    background: linear-gradient(180deg, #4A040F 0%, #250207 100%);
    border: 2.5px solid rgba(255, 224, 68, 0.55);
    border-radius: 20px;
    padding: 16px 14px;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    direction: rtl;
    box-shadow: 0 8px 24px rgba(0,0,0,0.6);
  }}
  .adv-card {{
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    padding: 4px;
  }}
  .adv-icon {{ width: 60px; height: 60px; margin-bottom: 8px; }}
  .adv-text {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 34px;
    color: #FFFFFF;
    line-height: 1.35;
    text-align: center;
  }}

  .footer-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    padding: 8px 6px 0;
    border-top: 1.5px solid rgba(255, 255, 255, 0.2);
  }}
  .footer-left {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #94A3B8;
    font-weight: 700;
  }}
  .footer-right {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 36px;
    color: #FFE044;
    direction: rtl;
  }}
</style>
</head>
<body>
  <img class="bg-img" src="{bg_b64}" alt="Smog Visual">
  <div class="bg-gradient"></div>

  <div class="content">
    <div class="top-bar">
      {BRAND_HEADER_HTML}
      <div class="category-badge">ماحولیاتی ایمرجنسی</div>
    </div>

    <div class="headline-banner">
      <div class="headline-text">فضائی آلودگی خطرناک حد تک پہنچ گئی</div>
    </div>

    <div class="datetime-row">
      <div class="dt-item">
        <span>🗓️</span>
        <span class="dt-urdu">{date_str}</span>
      </div>
      <span>•</span>
      <div class="dt-item">
        <span>⏱️</span>
        <span class="dt-urdu">{time_str}</span>
      </div>
    </div>

    <div class="aqi-card">
      <div class="aqi-label-group">
        <div class="aqi-main-label">AQI</div>
        <div class="aqi-sub-label">(US AQI)</div>
      </div>
      <div class="aqi-sep"></div>
      <div class="aqi-number">{aqi_value}</div>
      <div class="aqi-status-pill">
        <div class="aqi-status-title">انتہائی مضر</div>
        <div class="aqi-status-sub">Hazardous</div>
      </div>
      <svg class="gasmask-svg" viewBox="0 0 100 100" fill="none">
        <circle cx="50" cy="50" r="46" fill="#FFFFFF"/>
        <path d="M50 18 C32 18 22 28 22 46 C22 64 36 78 50 82 C64 78 78 64 78 46 C78 28 68 18 50 18 Z" fill="#700D22"/>
        <circle cx="36" cy="40" r="10" fill="#FFFFFF"/>
        <circle cx="64" cy="40" r="10" fill="#FFFFFF"/>
        <circle cx="50" cy="62" r="14" fill="#FFE044" stroke="#FFFFFF" stroke-width="3"/>
        <circle cx="50" cy="62" r="6" fill="#700D22"/>
      </svg>
    </div>

    <div class="pm25-row">PM2.5: {pm25_val}</div>

    <div class="weather-row">
      <div class="weather-box">
        <span class="wb-icon">🌡️</span>
        <span class="wb-label">درجہ حرارت:</span>
        <span class="wb-val">{temp_val}</span>
      </div>
      <div class="weather-box">
        <span class="wb-icon">💨</span>
        <span class="wb-label">ہوا کی رفتار:</span>
        <span class="wb-val">{wind_val}</span>
      </div>
      <div class="weather-box">
        <span class="wb-icon">💧</span>
        <span class="wb-label">ہوا میں نمی:</span>
        <span class="wb-val">{humidity_val}</span>
      </div>
    </div>

    <div class="advisory-ribbon">
      <div class="advisory-title">شہریوں کے لیے احتیاطی تدابیر</div>
    </div>

    <div class="advisory-grid">
      <div class="adv-card">
        <div class="adv-icon"><svg viewBox="0 0 48 48" fill="none"><path d="M24 4 L44 22 H37 V42 H11 V22 H4 Z" fill="#FFFFFF"/><rect x="19" y="26" width="10" height="16" fill="#700D22"/></svg></div>
        <div class="adv-text">غیر ضروری طور پر گھروں سے باہر نہ نکلیں</div>
      </div>
      <div class="adv-card">
        <div class="adv-icon"><svg viewBox="0 0 48 48" fill="none"><rect x="6" y="12" width="36" height="24" rx="8" fill="#FFFFFF"/><circle cx="16" cy="24" r="3.5" fill="#700D22"/><circle cx="32" cy="24" r="3.5" fill="#700D22"/><path d="M4 18 C4 18 8 20 8 24 C8 28 4 30 4 30" stroke="#FFFFFF" stroke-width="2.5"/><path d="M44 18 C44 18 40 20 40 24 C40 28 44 30 44 30" stroke="#FFFFFF" stroke-width="2.5"/></svg></div>
        <div class="adv-text">باہر نکلتے وقت N95 ماسک استعمال کریں</div>
      </div>
      <div class="adv-card">
        <div class="adv-icon"><svg viewBox="0 0 48 48" fill="none"><circle cx="16" cy="11" r="5" fill="#FFFFFF"/><path d="M9 19 C9 17 12 16 16 16 C20 16 23 17 23 19 V39 H9 Z" fill="#FFFFFF"/><circle cx="32" cy="13" r="4.5" fill="#FFFFFF"/><path d="M25 21 C25 19 28 18 32 18 C36 18 39 19 39 21 V39 H25 Z" fill="#FFFFFF"/><circle cx="24" cy="26" r="3.5" fill="#FFFFFF"/><path d="M19 32 C19 30 21 29 24 29 C27 29 29 30 29 32 V41 H19 Z" fill="#FFFFFF"/></svg></div>
        <div class="adv-text">بچوں اور بزرگوں کا خاص خیال رکھیں</div>
      </div>
      <div class="adv-card">
        <div class="adv-icon"><svg viewBox="0 0 48 48" fill="none"><circle cx="28" cy="10" r="4.5" fill="#FFFFFF"/><path d="M22 18 L28 16 L34 22 L31 28 L26 22 L22 34 L18 40" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/><circle cx="24" cy="24" r="19" stroke="#E60026" stroke-width="3.5"/><line x1="10" y1="10" x2="38" y2="38" stroke="#E60026" stroke-width="3.5"/></svg></div>
        <div class="adv-text">کھلی فضا میں ورزش سے مکمل گریز کریں</div>
      </div>
    </div>

    <div class="footer-bar">
      <div class="footer-left">EPD Punjab & AirVisual Verified • Gujranwala Station</div>
      <div class="footer-right">ہمارا گوجرانوالہ • عوامی صحت اولین ترجیح</div>
    </div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 2: BREAKING LOCAL NEWS / CRIME RAID (PHOTO-DOMINANT HERO)
# ==============================================================================
def render_post_2_pfa(
    output_png="renders_hg/post_2_pfa_crackdown.png"
):
    photo_b64 = get_base64_image("assets/photos/pfa_grand_raid.jpg")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1080px;
    height: 1350px;
    position: relative;
    overflow: hidden;
    background: #0A0204;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20px 18px 22px 18px;
  }}
  .content {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 60px;
  }}
  {BRAND_HEADER_CSS}
  .breaking-badge {{
    background: #D90429;
    color: #FFFFFF;
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 36px;
    padding: 6px 26px;
    border-radius: 10px;
    border: 2px solid #FFE044;
    box-shadow: 0 4px 14px rgba(217, 4, 41, 0.5);
  }}

  /* Headline Block */
  .headline-card {{
    background: linear-gradient(180deg, #660718 0%, #3D030C 100%);
    border: 3.5px solid #FFE044;
    border-radius: 20px;
    padding: 16px 24px 12px;
    text-align: center;
    box-shadow: 0 10px 28px rgba(0,0,0,0.6);
    margin: 8px 0;
  }}
  .hl-row1 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 86px;
    color: #FFE044;
    line-height: 1.25;
  }}
  .hl-row2 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 70px;
    color: #FFFFFF;
    line-height: 1.25;
  }}

  /* DOMINANT HERO PHOTO FRAME (Height 470px) */
  .hero-photo {{
    width: 1044px;
    height: 470px;
    border-radius: 22px;
    overflow: hidden;
    position: relative;
    border: 3.5px solid rgba(255, 224, 68, 0.95);
    box-shadow: 0 12px 32px rgba(0,0,0,0.7);
    margin: 6px 0;
  }}
  .hero-photo img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 30%;
  }}
  .location-pill {{
    position: absolute;
    bottom: 16px;
    right: 18px;
    background: rgba(10, 2, 4, 0.95);
    border: 2px solid #FFE044;
    color: #FFE044;
    font-family: 'Inter', sans-serif;
    font-size: 26px;
    font-weight: 700;
    padding: 6px 24px;
    border-radius: 10px;
    direction: rtl;
  }}

  /* Facts Box */
  .facts-card {{
    background: #FFFFFF;
    border-radius: 20px;
    padding: 18px 26px;
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    height: 310px;
    box-shadow: 0 10px 28px rgba(0,0,0,0.5);
    border: 2.5px solid #FFE044;
    margin: 6px 0;
  }}
  .point-row {{
    display: flex;
    align-items: center;
    gap: 16px;
    direction: rtl;
  }}
  .point-badge {{
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: #D90429;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    font-weight: 900;
    flex-shrink: 0;
  }}
  .point-text {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 54px;
    color: #0F172A;
    line-height: 1.35;
  }}

  .footer-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    padding: 8px 6px 0;
    border-top: 1.5px solid rgba(255, 255, 255, 0.2);
  }}
  .footer-left {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #94A3B8;
    font-weight: 700;
  }}
  .footer-right {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 36px;
    color: #FFE044;
    direction: rtl;
  }}
</style>
</head>
<body>
  <div class="content">
    <div class="top-bar">
      {BRAND_HEADER_HTML}
      <div class="breaking-badge">🚨 بریکنگ نیوز | گرینڈ آپریشن</div>
    </div>

    <div class="headline-card">
      <div class="hl-row1">ملاوٹ مافیا کے خلاف گرینڈ آپریشن</div>
      <div class="hl-row2">جعلی گھی اور مصالحہ فیکٹریاں موقع پر سیل</div>
    </div>

    <div class="hero-photo">
      <img src="{photo_b64}" alt="Raid Scene">
      <div class="location-pill">📍 جی ٹی روڈ و بائی پاس، گوجرانوالہ</div>
    </div>

    <div class="facts-card">
      <div class="point-row">
        <div class="point-badge">✓</div>
        <div class="point-text">جی ٹی روڈ اور بائی پاس پر مضر صحت گھی تیار کرنے والے 3 یونٹس سربمہر</div>
      </div>
      <div class="point-row">
        <div class="point-badge">✓</div>
        <div class="point-text">5 ہزار کلو سے زائد غیر معیاری خام مال اور ملاوٹ شدہ اشیاء موقع پر تلف</div>
      </div>
      <div class="point-row">
        <div class="point-badge">✓</div>
        <div class="point-text">ملزمان کے خلاف فوڈ ایکٹ کے تحت مقدمات درج، بھاری جرمانے عائد</div>
      </div>
    </div>

    <div class="footer-bar">
      <div class="footer-left">پنجاب فوڈ اتھارٹی ہیڈکوارٹرز گوجرانوالہ • 29 نومبر 2026ء</div>
      <div class="footer-right">ہمارا گوجرانوالہ • باوثوق اور سچی خبریں</div>
    </div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 3: CIVIC UTILITIES / INFRASTRUCTURE RELIEF (SPLIT-METRICS LAYOUT)
# ==============================================================================
def render_post_3_gepco(
    output_png="renders_hg/post_3_gepco_upgrade.png"
):
    photo_b64 = get_base64_image("assets/photos/gepco_pristine.jpg")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1080px;
    height: 1350px;
    position: relative;
    overflow: hidden;
    background: #030C19;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20px 18px 22px 18px;
  }}
  .content {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 60px;
  }}
  {BRAND_HEADER_CSS}
  .utility-badge {{
    background: linear-gradient(135deg, #1D4ED8 0%, #0F2A4A 100%);
    color: #FFFFFF;
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 38px;
    padding: 6px 28px;
    border-radius: 12px;
    border: 2px solid #FFE044;
  }}

  /* Headline */
  .headline-box {{
    background: linear-gradient(180deg, #0F2A4A 0%, #081728 100%);
    border: 3.5px solid #FFE044;
    border-radius: 20px;
    padding: 16px 24px 12px;
    text-align: center;
    margin: 6px 0;
    box-shadow: 0 10px 28px rgba(0,0,0,0.6);
  }}
  .hl-row1 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 84px;
    color: #FFE044;
    line-height: 1.25;
  }}
  .hl-row2 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 68px;
    color: #FFFFFF;
    line-height: 1.25;
  }}

  /* SPLIT DUAL METRIC CARDS */
  .metrics-row {{
    display: flex;
    gap: 16px;
    direction: rtl;
    margin: 6px 0;
  }}
  .metric-card {{
    flex: 1;
    background: linear-gradient(180deg, #1E3A8A 0%, #172554 100%);
    border: 3px solid #60A5FA;
    border-radius: 20px;
    padding: 16px 20px;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    box-shadow: 0 8px 24px rgba(0,0,0,0.45);
  }}
  .metric-num {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 88px;
    font-weight: 800;
    color: #FFE044;
    line-height: 0.9;
    letter-spacing: -2px;
  }}
  .metric-label {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 44px;
    color: #FFFFFF;
    line-height: 1.2;
    margin-top: 6px;
  }}

  /* Medium Photo Frame */
  .photo-frame {{
    width: 1044px;
    height: 290px;
    border-radius: 20px;
    overflow: hidden;
    position: relative;
    border: 3px solid #60A5FA;
    box-shadow: 0 8px 24px rgba(0,0,0,0.6);
    margin: 6px 0;
  }}
  .photo-frame img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 30%;
  }}
  .photo-tag {{
    position: absolute;
    bottom: 14px;
    right: 16px;
    background: rgba(3, 12, 25, 0.94);
    border: 1.5px solid #60A5FA;
    color: #93C5FD;
    font-size: 24px;
    font-weight: 700;
    padding: 6px 20px;
    border-radius: 8px;
    direction: rtl;
    font-family: 'Inter', sans-serif;
  }}

  /* Detailed Highlights Container */
  .details-card {{
    background: #FFFFFF;
    border-radius: 20px;
    padding: 18px 24px;
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    height: 250px;
    border: 2.5px solid #FFE044;
    box-shadow: 0 10px 26px rgba(0,0,0,0.45);
    margin: 6px 0;
  }}
  .detail-row {{
    display: flex;
    align-items: center;
    gap: 16px;
    direction: rtl;
  }}
  .detail-icon {{
    width: 42px;
    height: 42px;
    border-radius: 50%;
    background: #1D4ED8;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    font-weight: 900;
    flex-shrink: 0;
  }}
  .detail-text {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 52px;
    color: #0F172A;
    line-height: 1.35;
  }}

  .footer-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    padding: 8px 6px 0;
    border-top: 1.5px solid rgba(255, 255, 255, 0.2);
  }}
  .footer-left {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #94A3B8;
    font-weight: 700;
  }}
  .footer-right {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 36px;
    color: #FFE044;
    direction: rtl;
  }}
</style>
</head>
<body>
  <div class="content">
    <div class="top-bar">
      {BRAND_HEADER_HTML}
      <div class="utility-badge">⚡ بجلی انفراسٹرکچر ریلیف</div>
    </div>

    <div class="headline-box">
      <div class="hl-row1">گیپکو کا گوجرانوالہ کے شہریوں کے لیے تحفہ</div>
      <div class="hl-row2">132 کے وی ٹرانسمیشن لائن اور نئے فیڈرز فعال</div>
    </div>

    <!-- SPLIT DUAL METRIC CARDS -->
    <div class="metrics-row">
      <div class="metric-card">
        <div class="metric-num">85,000+</div>
        <div class="metric-label">مستفید گھریلو و کمرشل صارفین</div>
      </div>
      <div class="metric-card">
        <div class="metric-num">12 فیڈرز</div>
        <div class="metric-label">شہر کے اہم گنجان آباد روٹس</div>
      </div>
    </div>

    <div class="photo-frame">
      <img src="{photo_b64}" alt="GEPCO Grid">
      <div class="photo-tag">📸 گیپکو ہیڈکوارٹرز پاور گرڈ پراجیکٹ</div>
    </div>

    <div class="details-card">
      <div class="detail-row">
        <div class="detail-icon">⚡</div>
        <div class="detail-text">نندی پور اور اروپ گرڈ سے جڑے فیڈرز پر ٹرپنگ اور لو وولٹیج کا مسئلہ حل</div>
      </div>
      <div class="detail-row">
        <div class="detail-icon">⚡</div>
        <div class="detail-text">موسم سرما میں بلا تعطل بجلی کی فراہمی کے لیے سپیشل مانیٹرنگ سیل قائم</div>
      </div>
    </div>

    <div class="footer-bar">
      <div class="footer-left">ترجمان گیپکو (GEPCO) ہیڈکوارٹرز • 29 نومبر 2026ء</div>
      <div class="footer-right">ہمارا گوجرانوالہ • عوامی سہولیات کی باوثوق خبریں</div>
    </div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 4: FREE HEALTHCARE OPPORTUNITY / PLACARD
# ==============================================================================
def render_post_4_hospital(
    output_png="renders_hg/post_4_hospital_clinic.png"
):
    photo_b64 = get_base64_image("assets/photos/hospital_care.jpg")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1080px;
    height: 1350px;
    position: relative;
    overflow: hidden;
    background: #02120D;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20px 18px 22px 18px;
  }}
  .content {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 60px;
  }}
  {BRAND_HEADER_CSS}
  .free-badge {{
    background: linear-gradient(135deg, #059669 0%, #064E3B 100%);
    color: #FFE044;
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 38px;
    padding: 6px 28px;
    border-radius: 12px;
    border: 2px solid #FFE044;
  }}

  /* Headline */
  .headline-placard {{
    background: linear-gradient(180deg, #065F46 0%, #022C22 100%);
    border: 3.5px solid #FFE044;
    border-radius: 20px;
    padding: 16px 24px 12px;
    text-align: center;
    margin: 6px 0;
    box-shadow: 0 10px 28px rgba(0,0,0,0.6);
  }}
  .hl-row1 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 84px;
    color: #FFE044;
    line-height: 1.25;
  }}
  .hl-row2 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 68px;
    color: #FFFFFF;
    line-height: 1.25;
  }}

  /* 3 BENEFIT BOXES GRID */
  .benefits-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    direction: rtl;
    margin: 6px 0;
  }}
  .benefit-card {{
    background: #FFFFFF;
    border-radius: 18px;
    padding: 14px 12px;
    text-align: center;
    border: 2.5px solid #10B981;
    box-shadow: 0 6px 18px rgba(0,0,0,0.3);
  }}
  .ben-icon {{ font-size: 40px; margin-bottom: 4px; }}
  .ben-title {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 42px;
    color: #064E3B;
    line-height: 1.1;
  }}
  .ben-desc {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 34px;
    color: #1E293B;
    line-height: 1.3;
    margin-top: 4px;
  }}

  /* Photo Frame */
  .photo-frame {{
    width: 1044px;
    height: 280px;
    border-radius: 20px;
    overflow: hidden;
    position: relative;
    border: 3px solid #10B981;
    box-shadow: 0 8px 24px rgba(0,0,0,0.6);
    margin: 6px 0;
  }}
  .photo-frame img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 25%;
  }}
  .photo-tag {{
    position: absolute;
    bottom: 14px;
    right: 16px;
    background: rgba(2, 18, 13, 0.94);
    border: 1.5px solid #10B981;
    color: #A7F3D0;
    font-size: 24px;
    font-weight: 700;
    padding: 6px 20px;
    border-radius: 8px;
    direction: rtl;
    font-family: 'Inter', sans-serif;
  }}

  /* Practical Placard (Location & Timing) */
  .placard-box {{
    background: linear-gradient(90deg, #F59E0B 0%, #D97706 100%);
    border-radius: 18px;
    padding: 14px 24px;
    display: flex;
    justify-content: space-around;
    align-items: center;
    direction: rtl;
    color: #0A0204;
    box-shadow: 0 8px 22px rgba(245, 158, 11, 0.4);
    margin: 6px 0;
  }}
  .placard-item {{
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .placard-label {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 40px;
    color: #064E3B;
  }}
  .placard-val {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 44px;
    color: #000000;
    font-weight: 700;
  }}

  .footer-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    padding: 8px 6px 0;
    border-top: 1.5px solid rgba(255, 255, 255, 0.2);
  }}
  .footer-left {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #94A3B8;
    font-weight: 700;
  }}
  .footer-right {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 36px;
    color: #FFE044;
    direction: rtl;
  }}
</style>
</head>
<body>
  <div class="content">
    <div class="top-bar">
      {BRAND_HEADER_HTML}
      <div class="free-badge">🏥 100% مفت طبی سہولت</div>
    </div>

    <div class="headline-placard">
      <div class="hl-row1">اسموگ متاثرین کے لیے فری چیسٹ کلینک کا آغاز</div>
      <div class="hl-row2">ماہر ڈاکٹرز، مفت ادویات اور تشخیصی ٹیسٹ دستیاب</div>
    </div>

    <!-- 3 BENEFIT BOXES -->
    <div class="benefits-grid">
      <div class="benefit-card">
        <div class="ben-icon">🩺</div>
        <div class="ben-title">ماہر ڈاکٹرز</div>
        <div class="ben-desc">سینئر پلمونولوجسٹ کا بغیر فیس مکمل معائنہ</div>
      </div>
      <div class="benefit-card">
        <div class="ben-icon">💊</div>
        <div class="ben-title">مفت ادویات</div>
        <div class="ben-desc">ضرورت مند مریضوں میں ماسک اور انہیلر تقسیم</div>
      </div>
      <div class="benefit-card">
        <div class="ben-icon">🔬</div>
        <div class="ben-title">فری ٹیسٹ</div>
        <div class="ben-desc">سینے کے ایکسرے اور ضروری تشخیصی ٹیسٹ فری</div>
      </div>
    </div>

    <div class="photo-frame">
      <img src="{photo_b64}" alt="Hospital Ward">
      <div class="photo-tag">📸 ڈی ایچ کیو ٹیچنگ ہسپتال او پی ڈی یونٹ</div>
    </div>

    <!-- Practical Placard -->
    <div class="placard-box">
      <div class="placard-item">
        <span class="placard-label">📍 مقام:</span>
        <span class="placard-val">او پی ڈی بلاک، ڈی ایچ کیو ٹیچنگ ہسپتال گوجرانوالہ</span>
      </div>
      <div class="placard-item">
        <span class="placard-label">⏱️ اوقات:</span>
        <span class="placard-val">روزانہ صبح 8:00 بجے تا دوپہر 2:00 بجے</span>
      </div>
    </div>

    <div class="footer-bar">
      <div class="footer-left">ایم ایس ڈی ایچ کیو ٹیچنگ ہسپتال گوجرانوالہ • 29 نومبر 2026ء</div>
      <div class="footer-right">ہمارا گوجرانوالہ • عوام کے لیے مصدقہ معلومات</div>
    </div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 5: NATIONAL SCIENTIFIC MILESTONE (CINEMATIC SPACE EDITORIAL)
# ==============================================================================
def render_post_5_space(
    output_png="renders_hg/post_5_suparco_space.png"
):
    photo_b64 = get_base64_image("assets/photos/pakistan_satellite_mission.jpg")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1080px;
    height: 1350px;
    position: relative;
    overflow: hidden;
    background: #030712;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20px 18px 22px 18px;
  }}
  .content {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 60px;
  }}
  {BRAND_HEADER_CSS}
  .space-badge {{
    background: linear-gradient(135deg, #4338CA 0%, #1E1B4B 100%);
    color: #38BDF8;
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 38px;
    padding: 6px 28px;
    border-radius: 12px;
    border: 2px solid #38BDF8;
  }}

  /* Headline */
  .headline-box {{
    background: linear-gradient(180deg, #1E1B4B 0%, #0F0E2A 100%);
    border: 3.5px solid #38BDF8;
    border-radius: 20px;
    padding: 16px 24px 12px;
    text-align: center;
    margin: 6px 0;
    box-shadow: 0 10px 28px rgba(0,0,0,0.6);
  }}
  .hl-row1 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 80px;
    color: #38BDF8;
    line-height: 1.25;
  }}
  .hl-row2 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 68px;
    color: #FFFFFF;
    line-height: 1.25;
  }}

  /* CINEMATIC WIDE SPACE FRAME (Height 420px) */
  .space-frame {{
    width: 1044px;
    height: 420px;
    border-radius: 22px;
    overflow: hidden;
    position: relative;
    border: 3.5px solid rgba(56, 189, 248, 0.95);
    box-shadow: 0 12px 32px rgba(0,0,0,0.7);
    margin: 6px 0;
  }}
  .space-frame img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
  }}
  .space-tag {{
    position: absolute;
    bottom: 16px;
    right: 18px;
    background: rgba(3, 7, 18, 0.95);
    border: 2px solid #38BDF8;
    color: #38BDF8;
    font-family: 'Inter', sans-serif;
    font-size: 26px;
    font-weight: 700;
    padding: 6px 24px;
    border-radius: 10px;
    direction: rtl;
  }}

  /* DUAL-IMPACT CARDS (National + Gujranwala Benefit) */
  .impact-row {{
    display: flex;
    gap: 16px;
    direction: rtl;
    margin: 6px 0;
  }}
  .impact-card {{
    flex: 1;
    background: #FFFFFF;
    border-radius: 18px;
    padding: 16px 20px;
    border: 2.5px solid #38BDF8;
    box-shadow: 0 8px 22px rgba(0,0,0,0.4);
  }}
  .impact-hdr {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 42px;
    color: #1E1B4B;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .impact-desc {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 44px;
    color: #0F172A;
    line-height: 1.35;
  }}

  .footer-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    padding: 8px 6px 0;
    border-top: 1.5px solid rgba(255, 255, 255, 0.2);
  }}
  .footer-left {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #94A3B8;
    font-weight: 700;
  }}
  .footer-right {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 36px;
    color: #FFE044;
    direction: rtl;
  }}
</style>
</head>
<body>
  <div class="content">
    <div class="top-bar">
      {BRAND_HEADER_HTML}
      <div class="space-badge">🛰️ قومی سائنسی کامیابی</div>
    </div>

    <div class="headline-box">
      <div class="hl-row1">خلائی میدان میں پاکستان کا تاریخی سنگِ میل</div>
      <div class="hl-row2">جدید ارتھ آبزرویشن سیٹلائٹ مدار میں داخل</div>
    </div>

    <div class="space-frame">
      <img src="{photo_b64}" alt="Satellite Mission">
      <div class="space-tag">🛰️ پاکستان ارتھ آبزرویشن مشن</div>
    </div>

    <!-- DUAL IMPACT CARDS -->
    <div class="impact-row">
      <div class="impact-card">
        <div class="impact-hdr">🇵🇰 قومی پیش رفت</div>
        <div class="impact-desc">پنجاب بھر میں اسموگ، فضائی آلودگی اور موسمی تغیرات کی 24 گھنٹے لائیو مانیٹرنگ</div>
      </div>
      <div class="impact-card">
        <div class="impact-hdr">🏙️ گوجرانوالہ کے لیے فائدہ</div>
        <div class="impact-desc">صنعتی زونز اور زرعی فصلوں کی ڈیجیٹل نقشہ نگاری میں سیٹلائٹ ڈیٹا استعمال ہو گا</div>
      </div>
    </div>

    <div class="footer-bar">
      <div class="footer-left">سپارکو پاکستان (SUPARCO) باضابطہ اعلامیہ • 29 نومبر 2026ء</div>
      <div class="footer-right">ہمارا گوجرانوالہ • اہم قومی و مقامی پیش رفت</div>
    </div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 6: ROAD SAFETY & TRAFFIC ADVISORY (HAZARD WARNING STRIP)
# ==============================================================================
def render_post_6_traffic(
    output_png="renders_hg/post_6_traffic_fog.png"
):
    photo_b64 = get_base64_image("assets/photos/gt_road_fog_traffic.jpg")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1080px;
    height: 1350px;
    position: relative;
    overflow: hidden;
    background: #140502;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20px 18px 22px 18px;
  }}
  .content {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 60px;
  }}
  {BRAND_HEADER_CSS}
  .hazard-badge {{
    background: #EA580C;
    color: #FFFFFF;
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 38px;
    padding: 6px 28px;
    border-radius: 12px;
    border: 2px solid #FFE044;
  }}

  /* Headline */
  .headline-hazard {{
    background: linear-gradient(180deg, #7C2D12 0%, #431407 100%);
    border: 3.5px solid #FFE044;
    border-radius: 20px;
    padding: 16px 24px 12px;
    text-align: center;
    margin: 6px 0;
    box-shadow: 0 10px 28px rgba(0,0,0,0.6);
  }}
  .hl-row1 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 86px;
    color: #FFE044;
    line-height: 1.25;
  }}
  .hl-row2 {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 70px;
    color: #FFFFFF;
    line-height: 1.25;
  }}

  /* High-Contrast Hazard Strip */
  .hazard-strip {{
    background: #FACC15;
    color: #0F172A;
    border-radius: 14px;
    padding: 10px 24px 8px;
    text-align: center;
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 50px;
    font-weight: 700;
    margin: 6px 0;
    box-shadow: 0 6px 18px rgba(250, 204, 21, 0.4);
  }}

  /* Road Photo Frame */
  .photo-frame {{
    width: 1044px;
    height: 330px;
    border-radius: 20px;
    overflow: hidden;
    position: relative;
    border: 3.5px solid #F59E0B;
    box-shadow: 0 10px 28px rgba(0,0,0,0.6);
    margin: 6px 0;
  }}
  .photo-frame img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
  }}
  .route-tag {{
    position: absolute;
    bottom: 14px;
    right: 16px;
    background: rgba(20, 5, 2, 0.94);
    border: 2px solid #F59E0B;
    color: #FBBF24;
    font-size: 26px;
    font-weight: 700;
    padding: 6px 24px;
    border-radius: 8px;
    direction: rtl;
    font-family: 'Inter', sans-serif;
  }}

  /* Safety Checklist Card */
  .safety-card {{
    background: #FFFFFF;
    border-radius: 20px;
    padding: 16px 24px;
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    height: 250px;
    border: 2.5px solid #F59E0B;
    box-shadow: 0 8px 24px rgba(0,0,0,0.45);
    margin: 6px 0;
  }}
  .safe-row {{
    display: flex;
    align-items: center;
    gap: 16px;
    direction: rtl;
  }}
  .safe-icon {{
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: #EA580C;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    font-weight: 900;
    flex-shrink: 0;
  }}
  .safe-text {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 52px;
    color: #0F172A;
    line-height: 1.35;
  }}

  /* Emergency Helpline Strip */
  .helpline-strip {{
    background: #DC2626;
    border: 2px solid #FFE044;
    border-radius: 12px;
    padding: 8px 20px;
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 16px;
    font-family: 'Inter', sans-serif;
    font-size: 28px;
    font-weight: 800;
    color: #FFFFFF;
    margin: 6px 0;
  }}
  .helpline-ur {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 38px;
    color: #FFE044;
  }}

  .footer-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    padding: 8px 6px 0;
    border-top: 1.5px solid rgba(255, 255, 255, 0.2);
  }}
  .footer-left {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #94A3B8;
    font-weight: 700;
  }}
  .footer-right {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 36px;
    color: #FFE044;
    direction: rtl;
  }}
</style>
</head>
<body>
  <div class="content">
    <div class="top-bar">
      {BRAND_HEADER_HTML}
      <div class="hazard-badge">⚠️ ٹریفک الرٹ</div>
    </div>

    <div class="headline-hazard">
      <div class="hl-row1">شدید دھند: موٹروے اور جی ٹی روڈ پر الرٹ</div>
      <div class="hl-row2">حدِ نگاہ صفر، غیر ضروری سفر سے گریز کی اپیل</div>
    </div>

    <div class="hazard-strip">⚠️ حدِ نگاہ: کامونکی تا وزیر آباد روٹ پر صفر تا 15 میٹر</div>

    <div class="photo-frame">
      <img src="{photo_b64}" alt="Foggy GT Road">
      <div class="route-tag">📍 جی ٹی روڈ و موٹروے M-11 صورتحال</div>
    </div>

    <div class="safety-card">
      <div class="safe-row">
        <div class="safe-icon">✓</div>
        <div class="safe-text">گاڑیوں کے درمیان فاصلہ رکھیں اور فوگ لائٹس کا مسلسل استعمال کریں</div>
      </div>
      <div class="safe-row">
        <div class="safe-icon">✓</div>
        <div class="safe-text">سیالکوٹ لاہور موٹروے (M-11) اور جی ٹی روڈ پر فوگ اسکواڈز تعینات</div>
      </div>
    </div>

    <!-- Helpline Strip -->
    <div class="helpline-strip">
      <span class="helpline-ur">📞 ہنگامی مدد کے لیے ٹریفک ہیلپ لائن:</span>
      <span>1915</span>
      <span>|</span>
      <span>موٹروے پولیس: 130</span>
    </div>

    <div class="footer-bar">
      <div class="footer-left">چیف ٹریفک آفیسر (سی ٹی او) گوجرانوالہ • 29 نومبر 2026ء</div>
      <div class="footer-right">ہمارا گوجرانوالہ • مسافروں کی حفاظت اولین ترجیح</div>
    </div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)
