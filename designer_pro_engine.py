"""
Professional Graphic Designer Engine for Hamara Gujranwala Facebook Page.
V3 Ultra-Tight Edge-to-Edge Architecture:
- Zero blank space / minimal dead padding (outer padding reduced to 18px 20px, 96.5% canvas utilization).
- Inter-box vertical gaps reduced to 6-10px so content sits tightly packed and bold.
- Inner card padding tightened to 10-14px so text and mega numbers fill 85-90% of their boxes.
- Massively scaled typography:
  * Urdu Nastaliq Headlines: 74-90px
  * Mega Statistics (AQI, Temp): 165-175px
  * Sub-headings & Advisories: 34-50px
- Content-tailored designs:
  1. Weather Forecast (Dual 510px Temp Dials, 170px numbers, 50px Warning Banner)
  2. AQI / Smog Emergency (Master AQI 175px, PM2.5, 3 Weather Pills, 4-Col Advisory)
  3. Breaking Civic News (74px Nastaliq, 250px photo strip, 34px Takeaways)
"""

import os
import sys
import base64
import subprocess
import shutil
from datetime import datetime
from PIL import Image

FONTS_DIR = os.path.abspath("assets/fonts").replace("\\", "/")
CLOCK_TOWER_IMG = os.path.abspath("assets/photos/gujranwala_clock_tower_v2.jpg").replace("\\", "/")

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


def render_html_to_png(html_content, output_png, width=1080, height=1080):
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

    # Generate high quality 360x360 mobile preview
    preview_png = output_png.replace(".png", "_preview_360.png")
    with Image.open(output_png) as img:
        img_preview = img.resize((360, 360), Image.Resampling.LANCZOS)
        img_preview.save(preview_png, "PNG")

    print(f"✅ Generated 1080x1080: {output_png}")
    print(f"📱 Generated 360x360 Mobile Preview: {preview_png}")
    return output_png


BASE_FONTS_CSS = f"""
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
    font-family: 'NotoSansArabic';
    src: url('file:///{FONTS_DIR}/NotoSansArabic-Variable.ttf') format('truetype');
    font-weight: 500;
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


# ==============================================================================
# 1. ULTRA-TIGHT PRO WEATHER CARD (Zero Wasted Space, 170px Temp Dials)
# ==============================================================================
def render_pro_weather_card(
    date_ur="اتوار، 29 نومبر 2026ء",
    weather_condition="موسم خشک اور دھندلا",
    max_temp="25°C",
    min_temp="11°C",
    rain_prob="0%",
    humidity="35%",
    wind_speed="4 km/h",
    warning_text="صبح اور رات دھند/اسمگ کا امکان، سفر میں احتیاط کریں۔",
    bg_image_path=None,
    output_png="sample_renders/pro_weather_card.png"
):
    bg_path = bg_image_path or CLOCK_TOWER_IMG
    bg_b64 = get_base64_image(bg_path)

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {BASE_FONTS_CSS}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    width: 1080px;
    height: 1080px;
    position: relative;
    overflow: hidden;
    background: #060F1A;
    font-family: 'NotoSansArabic', sans-serif;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 18px 20px 20px 20px;
  }}

  /* Background Ambient Layer */
  .bg-layer {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 550px;
    z-index: 0;
  }}
  .bg-layer img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 20%;
    filter: brightness(0.85);
  }}
  .bg-overlay {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1080px;
    z-index: 1;
    background: linear-gradient(180deg, 
      rgba(6, 15, 26, 0.40) 0%, 
      rgba(6, 15, 26, 0.75) 30%, 
      #060F1A 55%, 
      #03080E 100%);
  }}

  .content-layer {{
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}

  /* Top Bar (Height ~80px) */
  .top-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 80px;
  }}
  .logo-circle {{
    width: 82px;
    height: 82px;
    border-radius: 50%;
    background: radial-gradient(circle, #D90429 0%, #700D22 100%);
    border: 3px solid #FFFFFF;
    box-shadow: 0 4px 14px rgba(0,0,0,0.5);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }}
  .logo-urdu {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 24px;
    color: #FFFFFF;
    line-height: 1.1;
    margin-top: 2px;
  }}
  .logo-tag {{
    font-family: 'Inter', sans-serif;
    font-size: 15px;
    font-weight: 800;
    color: #FFE044;
  }}

  .header-badges {{
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 6px;
    direction: rtl;
  }}
  .slanted-title-badge {{
    background: linear-gradient(135deg, #E60026 0%, #9B0018 100%);
    border: 2px solid #FFE044;
    border-radius: 10px;
    padding: 6px 26px;
    box-shadow: 0 4px 14px rgba(230, 0, 38, 0.45);
    transform: skewX(-8deg);
  }}
  .slanted-title-text {{
    transform: skewX(8deg);
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 40px;
    color: #FFFFFF;
    line-height: 1.1;
  }}
  .date-pill {{
    background: #FFFFFF;
    color: #0E1E2F;
    border-radius: 8px;
    padding: 4px 18px;
    font-family: 'NotoSansArabic', sans-serif;
    font-size: 24px;
    font-weight: 700;
    display: flex;
    align-items: center;
    gap: 8px;
    box-shadow: 0 3px 10px rgba(0,0,0,0.3);
  }}

  /* Hero Weather Condition (Height ~130px) */
  .condition-hero {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 20px;
    margin: 6px 0;
    direction: rtl;
  }}
  .condition-text {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 88px;
    color: #FFFFFF;
    text-shadow: 0 3px 12px rgba(0,0,0,0.8);
    position: relative;
    line-height: 1.35;
  }}
  .condition-text::after {{
    content: '';
    position: absolute;
    bottom: -4px;
    right: 5%;
    width: 90%;
    height: 5px;
    background: linear-gradient(90deg, transparent, #FFE044, #D90429, transparent);
    border-radius: 4px;
  }}
  .weather-icon-box {{
    width: 120px;
    height: 120px;
    flex-shrink: 0;
    filter: drop-shadow(0 4px 14px rgba(0,0,0,0.6));
  }}

  /* Dual Mega Temperature Display Cards (Height ~410px!) */
  .temp-cards-row {{
    display: flex;
    justify-content: space-between;
    gap: 16px;
    direction: rtl;
    margin: 8px 0;
  }}
  .temp-card {{
    flex: 1;
    background: linear-gradient(180deg, #0C1E30 0%, #06111D 100%);
    border-radius: 20px;
    padding: 14px 18px 12px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 8px 24px rgba(0,0,0,0.5);
    height: 410px;
  }}
  .temp-card.max-card {{
    border: 3.5px solid #FFE044;
    box-shadow: 0 0 20px rgba(255, 224, 68, 0.25);
  }}
  .temp-card.min-card {{
    border: 3.5px solid #38BDF8;
    box-shadow: 0 0 20px rgba(56, 189, 248, 0.25);
  }}

  .temp-label {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 46px;
    color: #FFFFFF;
    line-height: 1.2;
    text-shadow: 0 2px 6px rgba(0,0,0,0.5);
  }}
  .temp-stat-group {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    direction: ltr;
    margin: 6px 0;
  }}
  .temp-number {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 170px;
    font-weight: 800;
    line-height: 0.82;
    letter-spacing: -4px;
  }}
  .temp-card.max-card .temp-number {{
    color: #FFE044;
    text-shadow: 0 4px 16px rgba(255, 224, 68, 0.4);
  }}
  .temp-card.min-card .temp-number {{
    color: #38BDF8;
    text-shadow: 0 4px 16px rgba(56, 189, 248, 0.4);
  }}
  .temp-icon {{
    width: 65px;
    height: 105px;
  }}

  /* Sub-metric Bar (Rain, Humidity, Wind) (Height ~65px) */
  .sub-metrics-bar {{
    background: rgba(12, 30, 48, 0.95);
    border: 2px solid rgba(255, 255, 255, 0.25);
    border-radius: 14px;
    padding: 10px 24px;
    display: flex;
    justify-content: space-around;
    align-items: center;
    direction: rtl;
    margin: 6px 0;
  }}
  .sub-metric-item {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-family: 'NotoSansArabic', sans-serif;
    font-size: 30px;
    font-weight: 700;
    color: #FFFFFF;
  }}
  .sub-metric-val {{
    color: #FFE044;
    font-family: 'Inter', sans-serif;
    font-size: 30px;
    font-weight: 800;
  }}

  /* Bottom Warning Ribbon (Height ~130px!) */
  .warning-ribbon {{
    background: linear-gradient(90deg, #FFE044 0%, #FBBF24 100%);
    border-radius: 16px;
    padding: 14px 22px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 18px;
    direction: rtl;
    box-shadow: 0 6px 20px rgba(251, 191, 36, 0.4);
    margin-top: 6px;
  }}
  .warning-icon {{
    width: 52px;
    height: 52px;
    flex-shrink: 0;
  }}
  .warning-text {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 50px;
    color: #0E1726;
    font-weight: bold;
    line-height: 1.25;
    text-align: center;
  }}
</style>
</head>
<body>
  <div class="bg-layer"><img src="{bg_b64}" alt="Background"></div>
  <div class="bg-overlay"></div>

  <div class="content-layer">
    <!-- Top Header -->
    <div class="top-header">
      <div class="logo-circle">
        <div class="logo-urdu">گوجرانوالہ</div>
        <div class="logo-tag">HG</div>
      </div>
      <div class="header-badges">
        <div class="slanted-title-badge">
          <div class="slanted-title-text">گوجرانوالہ کا موسم</div>
        </div>
        <div class="date-pill">
          <span>🗓️</span>
          <span>{date_ur}</span>
        </div>
      </div>
    </div>

    <!-- Hero Weather Condition Banner -->
    <div class="condition-hero">
      <div class="weather-icon-box">
        <svg viewBox="0 0 100 100" fill="none">
          <circle cx="65" cy="38" r="24" fill="#FBBF24" filter="drop-shadow(0 0 14px #FBBF24)"/>
          <path d="M25 68 C20 68 15 63 15 57 C15 52 19 47 24 47 C25 36 34 28 45 28 C55 28 63 34 66 43 C70 43 74 46 76 50 C80 50 84 54 84 59 C84 64 80 68 75 68 Z" fill="#F1F5F9" stroke="#94A3B8" stroke-width="2.5"/>
        </svg>
      </div>
      <div class="condition-text">{weather_condition}</div>
    </div>

    <!-- Dual Mega Temperature Cards (Height ~410px) -->
    <div class="temp-cards-row">
      <!-- Max Temp -->
      <div class="temp-card max-card">
        <div class="temp-label">زیادہ سے زیادہ</div>
        <div class="temp-stat-group">
          <div class="temp-number">{max_temp}</div>
          <svg class="temp-icon" viewBox="0 0 24 48" fill="none">
            <rect x="9" y="4" width="6" height="28" rx="3" fill="#FFE044"/>
            <circle cx="12" cy="36" r="8" fill="#E60026"/>
            <circle cx="12" cy="36" r="4" fill="#FFE044"/>
            <rect x="10.5" y="10" width="3" height="24" fill="#E60026"/>
          </svg>
        </div>
      </div>

      <!-- Min Temp -->
      <div class="temp-card min-card">
        <div class="temp-label">کم سے کم</div>
        <div class="temp-stat-group">
          <div class="temp-number">{min_temp}</div>
          <svg class="temp-icon" viewBox="0 0 24 48" fill="none">
            <rect x="9" y="4" width="6" height="28" rx="3" fill="#38BDF8"/>
            <circle cx="12" cy="36" r="8" fill="#0284C7"/>
            <circle cx="12" cy="36" r="4" fill="#E0F2FE"/>
            <rect x="10.5" y="18" width="3" height="16" fill="#0284C7"/>
          </svg>
        </div>
      </div>
    </div>

    <!-- Sub-metrics Row (Rain, Humidity, Wind) -->
    <div class="sub-metrics-bar">
      <div class="sub-metric-item">
        <span>🌧️ بارش کا امکان:</span>
        <span class="sub-metric-val">{rain_prob}</span>
      </div>
      <div class="sub-metric-item">
        <span>💧 ہوا میں نمی:</span>
        <span class="sub-metric-val">{humidity}</span>
      </div>
      <div class="sub-metric-item">
        <span>💨 ہوا کی رفتار:</span>
        <span class="sub-metric-val">{wind_speed}</span>
      </div>
    </div>

    <!-- Bottom Advisory / Warning Ribbon -->
    <div class="warning-ribbon">
      <svg class="warning-icon" viewBox="0 0 48 48" fill="none">
        <path d="M24 4 L44 40 H4 Z" fill="#D90429" stroke="#9B0018" stroke-width="2"/>
        <rect x="22" y="16" width="4" height="12" rx="2" fill="#FFFFFF"/>
        <circle cx="24" cy="33" r="2.5" fill="#FFFFFF"/>
      </svg>
      <div class="warning-text">{warning_text}</div>
    </div>
  </div>
</body>
</html>"""
    return render_html_to_png(html, output_png)


# ==============================================================================
# 2. ULTRA-TIGHT PRO AQI CARD (Zero Blank Space, 175px AQI Number)
# ==============================================================================
def render_pro_aqi_card(
    date_ur="29 نومبر 2026ء",
    time_ur="صبح 8:00 بجے",
    aqi_value="641",
    status_ur="انتہائی مضر",
    status_en="Hazardous",
    pm25_val="396 µg/m³",
    temp_val="16°C",
    wind_val="3 km/h",
    humidity_val="27%",
    advisories=None,
    bg_image_path=None,
    output_png="sample_renders/pro_aqi_card.png"
):
    bg_path = bg_image_path or CLOCK_TOWER_IMG
    bg_b64 = get_base64_image(bg_path)

    default_advisories = [
        ("غير ضروری طور پر گھروں سے باہر نہ نکلیں", "house"),
        ("باہر نکلتے وقت N95 ماسک استعمال کریں", "mask"),
        ("بچوں، بزرگوں اور مریضوں کا خاص خیال رکھیں", "family"),
        ("کھلی فضا میں ورزش سے مکمل گریز کریں", "run")
    ]
    advisories_list = advisories or default_advisories

    svg_icons = {
        "house": '<svg viewBox="0 0 48 48" fill="none"><path d="M24 4 L44 22 H37 V42 H11 V22 H4 Z" fill="#FFFFFF"/><rect x="19" y="26" width="10" height="16" fill="#700D22"/></svg>',
        "mask": '<svg viewBox="0 0 48 48" fill="none"><rect x="6" y="12" width="36" height="24" rx="8" fill="#FFFFFF"/><circle cx="16" cy="24" r="3.5" fill="#700D22"/><circle cx="32" cy="24" r="3.5" fill="#700D22"/><path d="M4 18 C4 18 8 20 8 24 C8 28 4 30 4 30" stroke="#FFFFFF" stroke-width="2.5"/><path d="M44 18 C44 18 40 20 40 24 C40 28 44 30 44 30" stroke="#FFFFFF" stroke-width="2.5"/></svg>',
        "family": '<svg viewBox="0 0 48 48" fill="none"><circle cx="16" cy="11" r="5" fill="#FFFFFF"/><path d="M9 19 C9 17 12 16 16 16 C20 16 23 17 23 19 V39 H9 Z" fill="#FFFFFF"/><circle cx="32" cy="13" r="4.5" fill="#FFFFFF"/><path d="M25 21 C25 19 28 18 32 18 C36 18 39 19 39 21 V39 H25 Z" fill="#FFFFFF"/><circle cx="24" cy="26" r="3.5" fill="#FFFFFF"/><path d="M19 32 C19 30 21 29 24 29 C27 29 29 30 29 32 V41 H19 Z" fill="#FFFFFF"/></svg>',
        "run": '<svg viewBox="0 0 48 48" fill="none"><circle cx="28" cy="10" r="4.5" fill="#FFFFFF"/><path d="M22 18 L28 16 L34 22 L31 28 L26 22 L22 34 L18 40" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/><circle cx="24" cy="24" r="19" stroke="#E60026" stroke-width="3.5"/><line x1="10" y1="10" x2="38" y2="38" stroke="#E60026" stroke-width="3.5"/></svg>'
    }

    advisories_html = "".join([
        f"""<div class="adv-card">
              <div class="adv-icon-box">{svg_icons.get(icon_key, svg_icons["house"])}</div>
              <div class="adv-text">{text}</div>
            </div>"""
        for text, icon_key in advisories_list[:4]
    ])

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {BASE_FONTS_CSS}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    width: 1080px;
    height: 1080px;
    position: relative;
    overflow: hidden;
    background: #0B0305;
    font-family: 'NotoSansArabic', sans-serif;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 16px 20px 20px 20px;
  }}

  .bg-layer {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 500px;
    z-index: 0;
  }}
  .bg-layer img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 20%;
    filter: brightness(0.7) blur(1px);
  }}
  .bg-overlay {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1080px;
    z-index: 1;
    background: linear-gradient(180deg, 
      rgba(15, 3, 6, 0.45) 0%, 
      rgba(15, 3, 6, 0.85) 30%, 
      #0B0305 55%, 
      #050102 100%);
  }}

  .content-layer {{
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}

  /* Top Bar (Height ~75px) */
  .top-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 75px;
  }}
  .logo-circle {{
    width: 78px;
    height: 78px;
    border-radius: 50%;
    background: radial-gradient(circle, #D90429 0%, #700D22 100%);
    border: 3px solid #FFFFFF;
    box-shadow: 0 4px 14px rgba(0,0,0,0.6);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }}
  .logo-urdu {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 22px;
    color: #FFFFFF;
    line-height: 1.1;
  }}
  .logo-tag {{
    font-family: 'Inter', sans-serif;
    font-size: 15px;
    font-weight: 800;
    color: #FFE044;
  }}

  .slanted-red-badge {{
    background: linear-gradient(135deg, #D90429 0%, #700D22 100%);
    border: 2px solid #FFE044;
    border-radius: 10px;
    padding: 6px 30px;
    transform: skewX(-10deg);
    box-shadow: 0 4px 14px rgba(217, 4, 41, 0.5);
  }}
  .slanted-red-text {{
    transform: skewX(10deg);
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 42px;
    color: #FFFFFF;
    line-height: 1.1;
  }}

  /* Slanted White Headline Banner (Height ~90px) */
  .headline-ribbon {{
    background: #FFFFFF;
    border-radius: 14px;
    padding: 8px 24px;
    margin: 6px 0;
    text-align: center;
    box-shadow: 0 6px 20px rgba(0,0,0,0.6);
    transform: skewX(-3deg);
    border: 2.5px solid #FFE044;
  }}
  .headline-ribbon-text {{
    transform: skewX(3deg);
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 70px;
    color: #0E1726;
    line-height: 1.3;
    text-shadow: 0 1px 2px rgba(0,0,0,0.15);
  }}

  /* Date & Time Bar (Height ~46px) */
  .datetime-bar {{
    background: rgba(22, 6, 9, 0.9);
    border: 1.5px solid rgba(255, 255, 255, 0.3);
    border-radius: 8px;
    padding: 4px 20px;
    margin: 4px auto;
    display: flex;
    align-items: center;
    gap: 16px;
    direction: rtl;
    font-family: 'NotoSansArabic', sans-serif;
    font-size: 26px;
    font-weight: 700;
    color: #FFFFFF;
  }}

  /* MEGA AQI MASTER CARD (Height ~260px) */
  .aqi-master-card {{
    background: linear-gradient(180deg, #7A0A1C 0%, #4D030F 100%);
    border: 3.5px solid #FFE044;
    border-radius: 20px;
    padding: 10px 24px;
    margin: 6px 0;
    box-shadow: 0 8px 30px rgba(217, 4, 41, 0.45);
    display: flex;
    align-items: center;
    justify-content: space-between;
    direction: ltr;
    height: 255px;
  }}
  .aqi-label-box {{
    display: flex;
    flex-direction: column;
    align-items: flex-start;
  }}
  .aqi-title {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 78px;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 0.85;
  }}
  .aqi-subtitle {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #FFE044;
    font-weight: 700;
  }}

  .aqi-divider {{
    width: 3px;
    height: 110px;
    background: rgba(255, 255, 255, 0.35);
  }}

  .aqi-huge-number {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 175px;
    font-weight: 800;
    color: #FFE044;
    line-height: 0.80;
    letter-spacing: -4px;
    text-shadow: 0 4px 18px rgba(255, 224, 68, 0.45);
  }}

  .aqi-status-box {{
    background: #D90429;
    border: 2px solid #FFFFFF;
    border-radius: 14px;
    padding: 6px 20px;
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  .aqi-status-ur {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 44px;
    color: #FFFFFF;
    line-height: 1.1;
    white-space: nowrap;
  }}
  .aqi-status-en {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    font-weight: 800;
    color: #FFE044;
    text-transform: uppercase;
  }}

  .gasmask-icon {{
    width: 90px;
    height: 90px;
    filter: drop-shadow(0 4px 12px rgba(0,0,0,0.5));
  }}

  /* PM2.5 Sub-Pill (Height ~44px) */
  .pm25-pill {{
    background: #FFFFFF;
    color: #0E1726;
    border-radius: 8px;
    padding: 4px 28px;
    margin: 2px auto 6px;
    font-family: 'Inter', sans-serif;
    font-size: 28px;
    font-weight: 800;
    box-shadow: 0 3px 10px rgba(0,0,0,0.3);
  }}

  /* 3 Weather Stats Row (Height ~80px) */
  .weather-stats-row {{
    display: flex;
    justify-content: space-between;
    gap: 14px;
    direction: rtl;
    margin: 6px 0;
  }}
  .weather-stat-card {{
    flex: 1;
    background: #FFFFFF;
    border-radius: 12px;
    padding: 8px 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    color: #0E1726;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
  }}
  .stat-label-ur {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 32px;
    color: #334155;
    line-height: 1;
  }}
  .stat-number-val {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 42px;
    font-weight: 800;
    color: #0F172A;
  }}

  /* Citizens Advisory Header (Height ~50px) */
  .advisory-header-ribbon {{
    background: linear-gradient(90deg, #FFE044 0%, #FBBF24 100%);
    border-radius: 10px;
    padding: 6px 20px;
    text-align: center;
    margin: 6px 0;
  }}
  .advisory-title-text {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 42px;
    color: #0E1726;
    font-weight: bold;
    line-height: 1.15;
  }}

  /* 4-Column Advisory Grid (Height ~210px) */
  .advisory-grid {{
    background: linear-gradient(180deg, #4A040F 0%, #250207 100%);
    border: 2px solid rgba(255, 224, 68, 0.45);
    border-radius: 16px;
    padding: 12px 14px;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    direction: rtl;
    box-shadow: 0 6px 18px rgba(0,0,0,0.5);
    margin-top: 4px;
  }}
  .adv-card {{
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    padding: 4px 2px;
  }}
  .adv-icon-box {{
    width: 52px;
    height: 52px;
    margin-bottom: 6px;
  }}
  .adv-text {{
    font-family: 'NotoSansArabic', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #FFFFFF;
    line-height: 1.35;
  }}
</style>
</head>
<body>
  <div class="bg-layer"><img src="{bg_b64}" alt="Smog Visual"></div>
  <div class="bg-overlay"></div>

  <div class="content-layer">
    <!-- Top Bar -->
    <div class="top-header">
      <div class="logo-circle">
        <div class="logo-urdu">گوجرانوالہ</div>
        <div class="logo-tag">HG</div>
      </div>
      <div class="slanted-red-badge">
        <div class="slanted-red-text">گوجرانوالہ</div>
      </div>
    </div>

    <!-- Slanted White Headline Banner -->
    <div class="headline-ribbon">
      <div class="headline-ribbon-text">فضائی آلودگی خطرناک حد تک پہنچ گئی</div>
    </div>

    <!-- Date & Time Bar -->
    <div class="datetime-bar">
      <span>🗓️ {date_ur}</span>
      <span>•</span>
      <span>⏱️ {time_ur}</span>
    </div>

    <!-- MEGA AQI MASTER CARD -->
    <div class="aqi-master-card">
      <div class="aqi-label-box">
        <div class="aqi-title">AQI</div>
        <div class="aqi-subtitle">(US AQI)</div>
      </div>
      <div class="aqi-divider"></div>
      <div class="aqi-huge-number">{aqi_value}</div>
      <div class="aqi-status-box">
        <div class="aqi-status-ur">{status_ur}</div>
        <div class="aqi-status-en">{status_en}</div>
      </div>
      <svg class="gasmask-icon" viewBox="0 0 100 100" fill="none">
        <circle cx="50" cy="50" r="46" fill="#FFFFFF"/>
        <path d="M50 18 C32 18 22 28 22 46 C22 64 36 78 50 82 C64 78 78 64 78 46 C78 28 68 18 50 18 Z" fill="#700D22"/>
        <circle cx="36" cy="40" r="10" fill="#FFFFFF"/>
        <circle cx="64" cy="40" r="10" fill="#FFFFFF"/>
        <circle cx="50" cy="62" r="14" fill="#FFE044" stroke="#FFFFFF" stroke-width="3"/>
        <circle cx="50" cy="62" r="6" fill="#700D22"/>
      </svg>
    </div>

    <!-- PM2.5 Sub-Pill -->
    <div class="pm25-pill">PM2.5: {pm25_val}</div>

    <!-- 3 Weather Stats Row -->
    <div class="weather-stats-row">
      <div class="weather-stat-card">
        <span>🌡️</span>
        <span class="stat-label-ur">درجہ حرارت:</span>
        <span class="stat-number-val">{temp_val}</span>
      </div>
      <div class="weather-stat-card">
        <span>💨</span>
        <span class="stat-label-ur">ہوا کی رفتار:</span>
        <span class="stat-number-val">{wind_val}</span>
      </div>
      <div class="weather-stat-card">
        <span>💧</span>
        <span class="stat-label-ur">نمی کا تناسب:</span>
        <span class="stat-number-val">{humidity_val}</span>
      </div>
    </div>

    <!-- Citizens Advisory Header -->
    <div class="advisory-header-ribbon">
      <div class="advisory-title-text">شہریوں کے لیے احتیاطی ہدایات</div>
    </div>

    <!-- 4-Column Advisory Grid -->
    <div class="advisory-grid">
      {advisories_html}
    </div>
  </div>
</body>
</html>"""
    return render_html_to_png(html, output_png)


# ==============================================================================
# 3. ULTRA-TIGHT PRO BREAKING CIVIC NEWS / CRACKDOWN CARD
# ==============================================================================
def render_pro_news_card(
    headline_l1="گوجرانوالہ میں ملاوٹ مافیا کے خلاف گرینڈ آپریشن",
    headline_l2="فوڈ اتھارٹی کے رات گئے چھاپے، فیکٹریاں موقع پر سیل",
    points=None,
    photo_path="assets/photos/gpt_sample_post.png",
    badge_text="گرینڈ آپریشن",
    date_ur="29 نومبر 2026ء",
    source_str="حوالہ: پنجاب فوڈ اتھارٹی • ہمارا گوجرانوالہ",
    output_png="sample_renders/pro_news_card.png"
):
    bg_b64 = get_base64_image(CLOCK_TOWER_IMG)
    photo_b64 = get_base64_image(photo_path)

    default_points = [
        "جی ٹی روڈ اور گردونواح میں جعلی گھی اور ناقص مصالحہ جات کی فیکٹریاں پکڑی گئیں",
        "5 ہزار کلو سے زائد غیر معیاری خام مال اور جعلی پروڈکٹس موقع پر ضبط کر کے تلف",
        "مالکان کے خلاف تھانوں میں سنگین مقدمات درج، فوڈ اتھارٹی کا سخت ترین کریک ڈاؤن جاری"
    ]
    pts = points or default_points

    points_html = "".join([
        f'''<div class="point-item">
              <div class="point-bullet">✓</div>
              <div class="point-content">{p}</div>
            </div>'''
        for p in pts[:3]
    ])

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl">
<head>
<meta charset="utf-8">
<style>
  {BASE_FONTS_CSS}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    width: 1080px;
    height: 1080px;
    position: relative;
    overflow: hidden;
    background: #081422;
    font-family: 'NotoSansArabic', sans-serif;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 16px 20px 18px 20px;
  }}

  .bg-layer {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 480px;
    z-index: 0;
  }}
  .bg-layer img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 20%;
    filter: brightness(0.65) blur(1px);
  }}
  .bg-overlay {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1080px;
    z-index: 1;
    background: linear-gradient(180deg, 
      rgba(8, 20, 34, 0.45) 0%, 
      rgba(8, 20, 34, 0.85) 30%, 
      #081422 55%, 
      #040B13 100%);
  }}

  .content-layer {{
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
  }}

  /* Top Bar (Height ~65px) */
  .top-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: ltr;
    height: 65px;
  }}
  .logo-circle {{
    width: 78px;
    height: 78px;
    border-radius: 50%;
    background: radial-gradient(circle, #D90429 0%, #700D22 100%);
    border: 3px solid #FFFFFF;
    box-shadow: 0 4px 14px rgba(0,0,0,0.5);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }}
  .logo-urdu {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 22px;
    color: #FFFFFF;
    line-height: 1.1;
  }}
  .logo-tag {{
    font-family: 'Inter', sans-serif;
    font-size: 15px;
    font-weight: 800;
    color: #FFE044;
  }}

  .slanted-action-badge {{
    background: linear-gradient(135deg, #D90429 0%, #80071A 100%);
    border: 2px solid #FFE044;
    border-radius: 10px;
    padding: 6px 28px;
    transform: skewX(-8deg);
    box-shadow: 0 4px 14px rgba(217, 4, 41, 0.45);
  }}
  .slanted-action-text {{
    transform: skewX(8deg);
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 40px;
    color: #FFFFFF;
    line-height: 1.1;
  }}

  /* Big Shocking Headline Card (Height ~240px) */
  .headline-card {{
    background: linear-gradient(180deg, #700D22 0%, #4D0917 100%);
    border: 3.5px solid #FFE044;
    border-radius: 18px;
    padding: 16px 22px 10px;
    text-align: center;
    box-shadow: 0 8px 26px rgba(0,0,0,0.5);
    margin: 6px 0;
  }}
  .hl-row1 {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 74px;
    color: #FFE044;
    line-height: 1.4;
    text-shadow: 0 2px 8px rgba(0,0,0,0.6);
  }}
  .hl-row2 {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 60px;
    color: #FFFFFF;
    line-height: 1.4;
    text-shadow: 0 2px 8px rgba(0,0,0,0.6);
  }}

  /* Focal Photo Strip (Height ~250px) */
  .photo-strip {{
    width: 1040px;
    height: 250px;
    border-radius: 16px;
    overflow: hidden;
    position: relative;
    border: 2.5px solid rgba(255, 224, 68, 0.8);
    box-shadow: 0 6px 20px rgba(0,0,0,0.5);
    margin: 6px 0;
  }}
  .photo-strip img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 30%;
  }}
  .photo-tag {{
    position: absolute;
    bottom: 10px;
    right: 12px;
    background: rgba(8, 20, 34, 0.94);
    border: 1.5px solid #FFE044;
    color: #FFE044;
    font-size: 24px;
    font-weight: 700;
    padding: 4px 18px;
    border-radius: 6px;
    direction: rtl;
  }}

  /* High-Readability 3-Bullet Points Box (Height ~370px) */
  .points-card {{
    background: #F8FAFC;
    border-radius: 18px;
    padding: 16px 22px;
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    height: 360px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.4);
    margin: 6px 0;
  }}
  .point-item {{
    display: flex;
    align-items: flex-start;
    gap: 16px;
    direction: rtl;
    text-align: right;
  }}
  .point-bullet {{
    width: 38px;
    height: 38px;
    border-radius: 50%;
    background: #D90429;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    font-weight: 900;
    flex-shrink: 0;
    margin-top: 4px;
    box-shadow: 0 2px 6px rgba(217, 4, 41, 0.4);
  }}
  .point-content {{
    font-family: 'NotoSansArabic', sans-serif;
    font-size: 34px;
    font-weight: 700;
    color: #0F172A;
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
    padding: 4px 6px 0;
    border-top: 1px solid rgba(255, 255, 255, 0.18);
  }}
  .footer-source {{
    font-family: 'Inter', sans-serif;
    font-size: 20px;
    color: #94A3B8;
    font-weight: 600;
  }}
  .footer-brand {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 32px;
    color: #FFE044;
    direction: rtl;
  }}
</style>
</head>
<body>
  <div class="bg-layer"><img src="{bg_b64}" alt="Backdrop"></div>
  <div class="bg-overlay"></div>

  <div class="content-layer">
    <!-- Top Header -->
    <div class="top-header">
      <div class="logo-circle">
        <div class="logo-urdu">گوجرانوالہ</div>
        <div class="logo-tag">HG</div>
      </div>
      <div class="slanted-action-badge">
        <div class="slanted-action-text">🚨 {badge_text}</div>
      </div>
    </div>

    <!-- Big Shocking Headline Card -->
    <div class="headline-card">
      <div class="hl-row1">{headline_l1}</div>
      <div class="hl-row2">{headline_l2}</div>
    </div>

    <!-- Focal Photo Strip -->
    <div class="photo-strip">
      <img src="{photo_b64}" alt="News Visual">
      <div class="photo-tag">📸 اہم ترین تفصیلات</div>
    </div>

    <!-- 3 High Readability Points -->
    <div class="points-card">
      {points_html}
    </div>

    <!-- Footer Authority Bar -->
    <div class="footer-row">
      <div class="footer-source">{source_str} • {date_ur}</div>
      <div class="footer-brand">ہماری گوجرانوالہ • باوثوق اور سچی خبریں</div>
    </div>
  </div>
</body>
</html>"""
    return render_html_to_png(html, output_png)
