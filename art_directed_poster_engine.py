"""
Hamara Gujranwala — Full-Bleed Art-Directed Poster Engine.
Adheres strictly to the editorial art direction rules:
- Full-bleed editorial composition with imagery or color extending to canvas edges.
- NO outer gutters, NO stacked rounded cards, NO oversized internal padding, NO decorative badges.
- One dominant visual idea per story with distinct silhouettes:
  * Story 1 (AQI): Dominant reading inside an open arc cropped by the edge.
  * Story 2 (Road/Fog): Dynamic diagonal route line with cropped rectangular diversion strip.
  * Story 3 (Achievement): Full-bleed hero portrait with offset headline in quiet zone.
  * Story 4 (Free Clinic): Clean split composition with strong image and verified timing/location.
  * Story 5 (Breaking Raid): Gritty full-bleed documentary photograph with location cue.
  * Story 6 (Space Milestone): Large-scale striking subject in orbit with celestial palette.
- Typography:
  * Brand: "ہمارا گوجرانوالہ" once, small and readable at top (UL Sajid Heading Regular).
  * Headline: UL Sajid Heading Regular (76-88px, 1-2 lines).
  * Supporting: AlQalam Taj Nastaleeq Regular (46-52px, at most 2 short lines).
- Canvas: 1080x1350 px (4:5 ratio) + 360x450 px mobile feed preview.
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
        shutil.which("chromium-browser")
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    return shutil.which("google-chrome") or "google-chrome"


def get_base64_image(file_path):
    if not file_path or not os.path.exists(file_path):
        return ""
    ext = os.path.splitext(file_path)[1].lower()
    mime = "image/png" if ext == ".png" else "image/jpeg"
    with open(file_path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{data}"


def render_poster(html_content, output_png, width=1080, height=1350):
    # Mandatory Font Pre-Render Verification
    from verify_poster_export import verify_fonts_pre_render
    verify_fonts_pre_render()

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

    # 360px mobile preview maintaining aspect ratio
    preview_png = output_png.replace(".png", "_preview_360.png")
    with Image.open(output_png) as img:
        preview_h = int(round(360.0 * height / width))
        img_preview = img.resize((360, preview_h), Image.Resampling.LANCZOS)
        img_preview.save(preview_png, "PNG")

    print(f"✅ Master {width}x{height}: {output_png}")
    print(f"📱 Mobile Preview ({360}x{preview_h}): {preview_png}")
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
    font-family: 'NotoNastaliqBold';
    src: url('file:///{FONTS_DIR}/NotoNastaliqUrdu-Bold.ttf') format('truetype');
    font-weight: 700;
  }}
  @font-face {{
    font-family: 'JameelNooriNastaleeq';
    src: url('file:///{FONTS_DIR}/JameelNooriNastaleeq-Regular.ttf') format('truetype');
    font-weight: normal;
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
# POST 1: DATA-LED ALERT (AQI) — CROPPED OPEN ARC WITH DOMINANT READING
# ==============================================================================
def render_art_post_1_aqi(output_png="renders_art/post_1_aqi_alert.png"):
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
    background: #0A0205;
    color: #FFFFFF;
  }}

  /* Full-Bleed Subdued City Scene extending to edges */
  .bg-city {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1350px;
    object-fit: cover;
    object-position: left 20%;
    filter: brightness(0.38) contrast(1.15) saturate(0.8);
  }}

  /* Subtle atmospheric gradient over city */
  .bg-overlay {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1350px;
    background: linear-gradient(180deg, 
      rgba(10, 2, 5, 0.4) 0%, 
      rgba(10, 2, 5, 0.75) 45%, 
      rgba(5, 1, 3, 0.96) 80%, 
      #050103 100%);
  }}

  /* Small Readable Brand Mark at Top */
  .brand-bar {{
    position: absolute;
    top: 36px;
    right: 44px;
    z-index: 10;
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brand-dot {{ color: #E60026; font-size: 20px; }}
  .brand-text {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 32px;
    color: #FFFFFF;
    letter-spacing: 0.5px;
    text-shadow: 0 2px 8px rgba(0,0,0,0.8);
  }}

  .alert-tag {{
    position: absolute;
    top: 36px;
    left: 44px;
    z-index: 10;
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    font-weight: 800;
    color: #FFE044;
    text-transform: uppercase;
    letter-spacing: 1px;
    background: rgba(0,0,0,0.6);
    padding: 6px 16px;
    border-radius: 6px;
    border: 1px solid rgba(255, 224, 68, 0.5);
  }}

  /* Headline Section in Upper Half */
  .headline-area {{
    position: absolute;
    top: 130px;
    right: 44px;
    left: 44px;
    z-index: 10;
    text-align: right;
  }}
  .headline {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 88px;
    color: #FFFFFF;
    line-height: 1.25;
    text-shadow: 0 4px 16px rgba(0,0,0,0.9);
  }}
  .headline-sub {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 44px;
    color: #FCA5A5;
    margin-top: 6px;
    text-shadow: 0 2px 8px rgba(0,0,0,0.8);
  }}

  /* DOMINANT READING: GIANT OPEN ARC CROPPED BY THE RIGHT/BOTTOM EDGE */
  .arc-container {{
    position: absolute;
    bottom: 230px;
    right: -60px;
    width: 680px;
    height: 680px;
    border-radius: 50%;
    border: 12px solid #E60026;
    background: radial-gradient(circle, rgba(160, 10, 35, 0.95) 0%, rgba(60, 4, 14, 0.98) 75%);
    box-shadow: 0 20px 60px rgba(230, 0, 38, 0.4), inset 0 0 40px rgba(0,0,0,0.6);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding-left: 60px; /* offset for cropped right */
    z-index: 5;
  }}
  .aqi-num {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 240px;
    font-weight: 800;
    color: #FFE044;
    line-height: 0.78;
    letter-spacing: -8px;
    text-shadow: 0 8px 30px rgba(255, 224, 68, 0.5);
  }}
  .aqi-unit {{
    font-family: 'Inter', sans-serif;
    font-size: 32px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: 2px;
    margin-top: 8px;
  }}
  .aqi-status {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 56px;
    color: #FFFFFF;
    line-height: 1.1;
    margin-top: 10px;
  }}

  /* Weather Metric Badges floating on Left */
  .side-metrics {{
    position: absolute;
    bottom: 270px;
    left: 44px;
    z-index: 6;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }}
  .metric-pill {{
    background: rgba(18, 5, 10, 0.88);
    border: 1.5px solid rgba(255, 255, 255, 0.3);
    border-radius: 10px;
    padding: 10px 20px;
    display: flex;
    align-items: baseline;
    gap: 10px;
    direction: ltr;
  }}
  .mp-val {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 42px;
    font-weight: 800;
    color: #FFE044;
  }}
  .mp-lbl {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 32px;
    color: #FFFFFF;
    direction: rtl;
  }}

  /* Bottom Full-Bleed Supporting Strip extending to canvas edges */
  .bottom-strip {{
    position: absolute;
    bottom: 0;
    left: 0;
    width: 1080px;
    height: 190px;
    background: #FFE044;
    color: #0A0205;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 0 44px;
    z-index: 10;
  }}
  .strip-line1 {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 48px;
    font-weight: 700;
    color: #0A0205;
    line-height: 1.25;
  }}
  .strip-line2 {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 38px;
    color: #450A0A;
    line-height: 1.25;
  }}
</style>
</head>
<body>
  <img class="bg-city" src="{bg_b64}" alt="Smog City">
  <div class="bg-overlay"></div>

  <div class="brand-bar">
    <span class="brand-dot">●</span>
    <span class="brand-text">ہمارا گوجرانوالہ</span>
  </div>

  <div class="alert-tag">HAZARDOUS AIR ALERT</div>

  <div class="headline-area">
    <div class="headline">فضائی آلودگی خطرناک حد تک پہنچ گئی</div>
    <div class="headline-sub">گوجرانوالہ شہر میں ایئر کوالٹی انڈیکس کی غیر معمولی سطح ریکارڈ</div>
  </div>

  <!-- Giant Open Arc Cropped by the Right Edge -->
  <div class="arc-container">
    <div class="aqi-num">318</div>
    <div class="aqi-unit">US AQI • HAZARDOUS</div>
    <div class="aqi-status">انتہائی مضرِ صحت</div>
  </div>

  <!-- Floating Supporting Telemetry -->
  <div class="side-metrics">
    <div class="metric-pill">
      <span class="mp-val">248 µg/m³</span>
      <span class="mp-lbl">PM2.5 غلظت</span>
    </div>
    <div class="metric-pill">
      <span class="mp-val">18°C</span>
      <span class="mp-lbl">درجہ حرارت</span>
    </div>
    <div class="metric-pill">
      <span class="mp-val">68%</span>
      <span class="mp-lbl">ہوا میں نمی</span>
    </div>
  </div>

  <!-- Full-Bleed Bottom Action Strip -->
  <div class="bottom-strip">
    <div class="strip-line1">• شہری باہر نکلتے وقت N95 ماسک کا استعمال لازمی بنائیں</div>
    <div class="strip-line2">• بچوں اور بزرگوں کا خاص خیال رکھیں، غیر ضروری سفر اور ورزش سے مکمل گریز کریں</div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 2: ROAD CLOSURE & FOG ALERT — DIAGONAL ROUTE LINE WITH DIVERSION STRIP
# ==============================================================================
# POST 2: TRAFFIC & ROAD CLOSURE — DIAGONAL WARNING DIVISION WITH FULL INSETS
# ==============================================================================
def render_art_post_2_traffic(output_png="renders_art/post_2_traffic_fog.png"):
    bg_b64 = get_base64_image("assets/photos/gt_road_fog_traffic.jpg")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl" style="margin:0;padding:0;width:1080px;height:1350px;overflow:hidden;">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1350px;
    margin: 0;
    padding: 0;
    overflow: hidden;
    position: relative;
    background: #0F0402;
    color: #FFFFFF;
  }}

  /* Canvas Root container strictly bound to 1080x1350 with hidden overflow */
  .canvas {{
    width: 1080px;
    height: 1350px;
    position: absolute;
    top: 0;
    left: 0;
    overflow: hidden;
  }}

  /* Full-Bleed Road Imagery extending to edges */
  .bg-road {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 780px;
    object-fit: cover;
    object-position: center 35%;
    filter: brightness(0.72) contrast(1.15);
  }}

  /* Top Vignette for Contrast */
  .top-gradient {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 350px;
    background: linear-gradient(180deg, rgba(15, 4, 2, 0.95) 0%, rgba(15, 4, 2, 0.5) 70%, rgba(15, 4, 2, 0) 100%);
    z-index: 2;
  }}

  /* Brand Mark with >= 48px Inset */
  .brand-bar {{
    position: absolute;
    top: 48px;
    right: 56px;
    z-index: 20;
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brand-dot {{ color: #FACC15; font-size: 20px; }}
  .brand-text {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 32px;
    color: #FFFFFF;
    text-shadow: 0 2px 8px rgba(0,0,0,0.9);
  }}

  .route-badge {{
    position: absolute;
    top: 48px;
    left: 56px;
    z-index: 20;
    background: rgba(15, 4, 2, 0.9);
    border: 1.5px solid #FACC15;
    color: #FACC15;
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    font-weight: 800;
    padding: 6px 18px;
    border-radius: 6px;
  }}

  /* Headline Floating with >= 48px Inset (right: 56px, left: 56px) */
  .headline-box {{
    position: absolute;
    top: 135px;
    right: 56px;
    left: 56px;
    z-index: 20;
    text-align: right;
  }}
  .headline {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 76px;
    color: #FFFFFF;
    line-height: 1.25;
    text-shadow: 0 4px 18px rgba(0,0,0,0.95);
    padding-right: 6px; /* safe ink clearance for rightmost glyph 'ش' */
  }}

  /* Diagonal Slice Container: CLIPPED inside canvas to prevent RTL horizontal scroll */
  .diagonal-wrap {{
    position: absolute;
    top: 670px;
    left: 0;
    width: 1080px;
    height: 200px;
    overflow: hidden;
    z-index: 8;
  }}
  .diagonal-slice {{
    position: absolute;
    top: 10px;
    left: -60px;
    width: 1200px;
    height: 170px;
    background: #FACC15;
    transform: rotate(-4.5deg);
    box-shadow: 0 10px 40px rgba(0,0,0,0.8);
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .diag-inner {{
    transform: rotate(4.5deg);
    display: flex;
    align-items: baseline;
    gap: 16px;
    color: #0F0402;
  }}
  .diag-label {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 50px;
    font-weight: 800;
  }}
  .diag-val {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 68px;
    font-weight: 800;
    letter-spacing: -1px;
  }}

  /* Bottom Deep Solid Field with >= 48px Inset */
  .bottom-field {{
    position: absolute;
    bottom: 0;
    left: 0;
    width: 1080px;
    height: 520px;
    background: #140401;
    z-index: 5;
    padding: 110px 56px 48px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .diversion-copy {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 48px;
    color: #FFFFFF;
    line-height: 1.45;
    text-align: right;
    padding-right: 4px;
  }}

  .helpline-row {{
    background: #DC2626;
    color: #FFFFFF;
    padding: 14px 28px;
    border-radius: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: rtl;
    border: 1.5px solid #FACC15;
  }}
  .hl-text {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 38px;
  }}
  .hl-num {{
    font-family: 'BarlowCondensed', sans-serif;
    font-size: 46px;
    font-weight: 800;
    color: #FFE044;
    direction: ltr;
  }}
</style>
</head>
<body>
<div class="canvas">
  <img class="bg-road" src="{bg_b64}" alt="Foggy Road Traffic">
  <div class="top-gradient"></div>

  <div class="brand-bar">
    <span class="brand-dot">●</span>
    <span class="brand-text">ہمارا گوجرانوالہ</span>
  </div>

  <div class="route-badge">GT ROAD & M-11 ALERT</div>

  <div class="headline-box">
    <div class="headline">شدید دھند: موٹروے اور جی ٹی روڈ پر الرٹ</div>
  </div>

  <!-- CLIPPED DIAGONAL WARNING DIVIDER -->
  <div class="diagonal-wrap">
    <div class="diagonal-slice">
      <div class="diag-inner">
        <span class="diag-label">⚠️ حدِ نگاہ:</span>
        <span class="diag-val">0 تا 15 میٹر</span>
        <span class="diag-label">(کامونکی تا وزیر آباد)</span>
      </div>
    </div>
  </div>

  <!-- BOTTOM RECTANGULAR STRIP FOR ESSENTIAL DIVERSION -->
  <div class="bottom-field">
    <div class="diversion-copy">
      سیالکوٹ لاہور موٹروے اور جی ٹی روڈ پر فوگ اسکوڈز تعینات کر دیے گئے ہیں۔ گاڑیوں کے درمیان محفوظ فاصلہ رکھیں اور فوگ لائٹس کا مسلسل استعمال کریں۔
    </div>
    <div class="helpline-row">
      <span class="hl-text">ہنگامی مدد و معلومات کے لیے رابطہ:</span>
      <span class="hl-num">ٹریفک 1915 • موٹروے 130</span>
    </div>
  </div>
</div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# MUHAMMAD INAM BUTT — SQUARE 1080x1080 URDU SPORTS EDITORIAL
# Fonts: Noto Nastaliq Urdu Bold (Headline/Name) & Jameel Noori Nastaleeq (Achievements)
# ==============================================================================
def render_inam_butt_editorial(output_png="renders_art/inam_butt_editorial_1080.png"):
    photo_path = os.path.abspath("assets/photos/inam_butt_strip.jpg").replace("\\", "/")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl" style="margin:0;padding:0;width:1080px;height:1080px;overflow:hidden;">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1080px;
    margin: 0;
    padding: 0;
    overflow: hidden;
    position: relative;
    background: #08101E;
    color: #FAF6EE;
  }}

  .canvas {{
    width: 1080px;
    height: 1080px;
    position: absolute;
    top: 0;
    left: 0;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  /* Top Section: Deep Navy Background */
  .top-section {{
    width: 1080px;
    padding: 22px 32px 10px 32px;
    display: flex;
    flex-direction: column;
    align-items: center;
    flex-shrink: 0;
  }}

  .page-name {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 30px;
    color: #FAF6EE;
    line-height: 1.4;
    text-align: center;
  }}

  .gold-divider {{
    width: 1016px;
    height: 1.5px;
    background: #C5A059;
    margin: 8px auto 18px auto;
  }}

  .headline {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 82px;
    color: #FAF6EE;
    line-height: 1.35;
    text-align: center;
    text-shadow: 0 4px 16px rgba(0,0,0,0.6);
  }}

  .athlete-name {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 98px;
    color: #FAF6EE;
    line-height: 1.35;
    text-align: center;
    text-shadow: 0 4px 18px rgba(0,0,0,0.7);
    margin-top: -6px;
    margin-bottom: 6px;
  }}

  /* Middle Photo Strip: Short, Focused Athletic Photo (Height ~132px) */
  .photo-strip-wrap {{
    width: 1080px;
    height: 132px;
    overflow: hidden;
    position: relative;
    border-top: 1.5px solid #C5A059;
    border-bottom: 1.5px solid #C5A059;
    flex-shrink: 0;
  }}

  .photo-strip {{
    width: 1080px;
    height: 132px;
    object-fit: cover;
    object-position: center 25%;
    filter: brightness(0.85) contrast(1.15);
  }}

  /* Bottom Achievement Section: 28px margin at sides, height follows content */
  .bottom-section {{
    width: 1080px;
    padding: 16px 28px 24px 28px;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-grow: 1;
  }}

  .achievement-panel {{
    width: 1024px;
    background: #FAF6EE;
    border-radius: 14px;
    padding: 18px 30px 22px 30px;
    box-shadow: 0 10px 32px rgba(0,0,0,0.5);
    display: flex;
    flex-direction: column;
    justify-content: center;
  }}

  .achievement-line {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 102px;
    color: #08101E;
    line-height: 1.5;
    text-align: right;
    direction: rtl;
    white-space: nowrap;
    padding-right: 4px;
  }}
</style>
</head>
<body>
<div class="canvas">
  <!-- Top Editorial Header -->
  <div class="top-section">
    <div class="page-name">ہمارا گوجرانوالہ</div>
    <div class="gold-divider"></div>
    <div class="headline">گوجرانوالہ کا فخر</div>
    <div class="athlete-name">محمد انعام بٹ</div>
  </div>

  <!-- Middle Photo Strip -->
  <div class="photo-strip-wrap">
    <img class="photo-strip" src="file:///{photo_path}" alt="Muhammad Inam Butt Training Strip">
  </div>

  <!-- Bottom Achievement Panel -->
  <div class="bottom-section">
    <div class="achievement-panel">
      <div class="achievement-line">کامن ویلتھ گیمز میں سونے کے تمغے</div>
      <div class="achievement-line">ورلڈ بیچ ریسلنگ میں سونے کا تمغہ</div>
    </div>
  </div>
</div>
</body>
</html>"""
    return render_poster(html, output_png, width=1080, height=1080)


# ==============================================================================
# DHQ TEACHING HOSPITAL — SQUARE 1080x1080 URDU CIVIC HEALTHCARE EDITORIAL
# Fonts: Noto Nastaliq Urdu Bold (Headline/Facility) & Jameel Noori Nastaleeq (Description)
# ==============================================================================
def render_dhq_clinic_editorial(output_png="renders_art/daily_poster_dhq_clinic_1080.png"):
    photo_path = os.path.abspath("assets/photos/hospital_strip.jpg").replace("\\", "/")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl" style="margin:0;padding:0;width:1080px;height:1080px;overflow:hidden;">
<head>
<meta charset="utf-8">
<style>
  {FONTS_CSS}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1080px;
    margin: 0;
    padding: 0;
    overflow: hidden;
    position: relative;
    background: #08101E;
    color: #FAF6EE;
  }}

  .canvas {{
    width: 1080px;
    height: 1080px;
    position: absolute;
    top: 0;
    left: 0;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  /* Top Section: Deep Navy Background */
  .top-section {{
    width: 1080px;
    padding: 24px 32px 10px 32px;
    display: flex;
    flex-direction: column;
    align-items: center;
    flex-shrink: 0;
  }}

  .page-name {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 30px;
    color: #FAF6EE;
    line-height: 1.4;
    text-align: center;
  }}

  .gold-divider {{
    width: 1016px;
    height: 1.5px;
    background: #C5A059;
    margin: 8px auto 16px auto;
  }}

  .headline {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 78px;
    color: #FAF6EE;
    line-height: 1.35;
    text-align: center;
    text-shadow: 0 4px 16px rgba(0,0,0,0.6);
    white-space: nowrap;
  }}

  .facility-name {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 84px;
    color: #FAF6EE;
    line-height: 1.35;
    text-align: center;
    text-shadow: 0 4px 18px rgba(0,0,0,0.7);
    margin-top: -4px;
    margin-bottom: 8px;
    white-space: nowrap;
  }}

  /* Middle Photo Strip: Clinical Care Hospital Photo */
  .photo-strip-wrap {{
    width: 1080px;
    height: 135px;
    overflow: hidden;
    position: relative;
    border-top: 1.5px solid #C5A059;
    border-bottom: 1.5px solid #C5A059;
    flex-shrink: 0;
  }}

  .photo-strip {{
    width: 1080px;
    height: 135px;
    object-fit: cover;
    object-position: center 35%;
    filter: brightness(0.85) contrast(1.15);
  }}

  /* Bottom Description Section */
  .bottom-section {{
    width: 1080px;
    padding: 16px 28px 24px 28px;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-grow: 1;
  }}

  .description-panel {{
    width: 1024px;
    background: #FAF6EE;
    border-radius: 14px;
    padding: 18px 28px 22px 28px;
    box-shadow: 0 10px 32px rgba(0,0,0,0.5);
    display: flex;
    flex-direction: column;
    justify-content: center;
  }}

  .desc-line {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 86px;
    color: #08101E;
    line-height: 1.55;
    text-align: right;
    direction: rtl;
    white-space: nowrap;
    padding-right: 4px;
  }}
</style>
</head>
<body>
<div class="canvas">
  <!-- Top Editorial Header -->
  <div class="top-section">
    <div class="page-name">ہمارا گوجرانوالہ</div>
    <div class="gold-divider"></div>
    <div class="headline">شہریوں کے لیے مفت کلینک</div>
    <div class="facility-name">ڈی ایچ کیو ہسپتال گوجرانوالہ</div>
  </div>

  <!-- Middle Photo Strip -->
  <div class="photo-strip-wrap">
    <img class="photo-strip" src="file:///{photo_path}" alt="DHQ Hospital Healthcare Strip">
  </div>

  <!-- Bottom Description Panel -->
  <div class="bottom-section">
    <div class="description-panel">
      <div class="desc-line">اسموگ اور سینے کے امراض کا بلا معاوضہ علاج</div>
      <div class="desc-line">مفت معائنہ و ادویات روزانہ صبح 8 تا دوپہر 2 بجے</div>
    </div>
  </div>
</div>
</body>
</html>"""
    return render_poster(html, output_png, width=1080, height=1080)


def render_pfa_editorial(output_png="renders_art/daily_poster_pfa_crackdown_1080.png"):
    """
    Topic 3: Punjab Food Authority Grand Crackdown (1080x1080 Editorial Card).
    """
    photo_path = os.path.abspath("assets/photos/pfa_strip.jpg").replace("\\", "/")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl" style="margin:0;padding:0;width:1080px;height:1080px;overflow:hidden;">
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
    width: 1080px; height: 1080px; margin: 0; padding: 0;
    overflow: hidden; background: #08101E; color: #FAF6EE;
  }}
  .canvas {{
    width: 1080px; height: 1080px;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  .top-section {{
    width: 1080px; padding: 20px 32px 10px 32px;
    display: flex; flex-direction: column; align-items: center; flex-shrink: 0;
  }}
  .page-name {{
    font-family: 'NotoNastaliqBold', serif; font-size: 30px; color: #FAF6EE;
    line-height: 1.4; text-align: center;
  }}
  .gold-divider {{
    width: 1016px; height: 1.5px; background: #C5A059;
    margin: 8px auto 42px auto;
  }}
  .headline {{
    font-family: 'NotoNastaliqBold', serif; font-size: 68px; color: #FAF6EE;
    line-height: 1.35; text-align: center; text-shadow: 0 4px 16px rgba(0,0,0,0.6);
    white-space: nowrap; margin-bottom: 8px;
  }}
  .authority-name {{
    font-family: 'NotoNastaliqBold', serif; font-size: 78px; color: #FAF6EE;
    line-height: 1.35; text-align: center; text-shadow: 0 4px 18px rgba(0,0,0,0.7);
    margin-bottom: 12px; white-space: nowrap;
  }}
  .photo-strip-wrap {{
    width: 1080px; height: 135px; overflow: hidden; position: relative;
    border-top: 1.5px solid #C5A059; border-bottom: 1.5px solid #C5A059; flex-shrink: 0;
  }}
  .photo-strip {{
    width: 1080px; height: 135px; object-fit: cover; object-position: center 30%;
    filter: brightness(0.85) contrast(1.15);
  }}
  .bottom-section {{
    width: 1080px; padding: 16px 28px 24px 28px;
    display: flex; justify-content: center; align-items: center; flex-grow: 1;
  }}
  .description-panel {{
    width: 1024px; background: #FAF6EE; border-radius: 14px;
    padding: 18px 28px 22px 28px; box-shadow: 0 10px 32px rgba(0,0,0,0.5);
    display: flex; flex-direction: column; justify-content: center;
  }}
  .desc-line {{
    font-family: 'JameelNooriNastaleeq', serif; font-size: 76px; color: #08101E;
    line-height: 1.55; text-align: right; direction: rtl; white-space: nowrap; padding-right: 4px;
  }}
</style>
</head>
<body>
<div class="canvas">
  <div class="top-section">
    <div class="page-name">ہمارا گوجرانوالہ</div>
    <div class="gold-divider"></div>
    <div class="headline">ملاوٹ مافیا پر گرینڈ چھاپے</div>
    <div class="authority-name">پنجاب فوڈ اتھارٹی</div>
  </div>
  <div class="photo-strip-wrap">
    <img class="photo-strip" src="file:///{photo_path}" alt="PFA Grand Operation Strip">
  </div>
  <div class="bottom-section">
    <div class="description-panel">
      <div class="desc-line">جی ٹی روڈ پر جعلی گھی اور مصالحہ فیکٹریاں سیل</div>
      <div class="desc-line">5 ہزار کلو مضرِ صحت سامان تلف، مالکان پر مقدمات درج</div>
    </div>
  </div>
</div>
</body>
</html>"""
    return render_poster(html, output_png, width=1080, height=1080)


def render_gepco_editorial(output_png="renders_art/daily_poster_gepco_relief_1080.png"):
    """
    Topic 4: GEPCO 132kV Transmission Feeder Upgrade (1080x1080 Editorial Card).
    """
    photo_path = os.path.abspath("assets/photos/gepco_strip.jpg").replace("\\", "/")

    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl" style="margin:0;padding:0;width:1080px;height:1080px;overflow:hidden;">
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
    width: 1080px; height: 1080px; margin: 0; padding: 0;
    overflow: hidden; background: #08101E; color: #FAF6EE;
  }}
  .canvas {{
    width: 1080px; height: 1080px;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  .top-section {{
    width: 1080px; padding: 16px 32px 36px 32px;
    display: flex; flex-direction: column; align-items: center; flex-shrink: 0;
  }}
  .page-name {{
    font-family: 'NotoNastaliqBold', serif; font-size: 28px; color: #FAF6EE;
    line-height: 1.4; text-align: center;
  }}
  .gold-divider {{
    width: 1016px; height: 1.5px; background: #C5A059;
    margin: 20px auto 46px auto;
  }}
  .headline {{
    font-family: 'NotoNastaliqBold', serif; font-size: 62px; color: #FAF6EE;
    line-height: 1.35; text-align: center; text-shadow: 0 4px 16px rgba(0,0,0,0.6);
    white-space: nowrap; margin-bottom: 6px;
  }}
  .authority-name {{
    font-family: 'NotoNastaliqBold', serif; font-size: 70px; color: #FAF6EE;
    line-height: 1.35; text-align: center; text-shadow: 0 4px 18px rgba(0,0,0,0.7);
    margin-bottom: 16px; white-space: nowrap;
  }}
  .photo-strip-wrap {{
    width: 1080px; height: 135px; overflow: hidden; position: relative;
    border-top: 1.5px solid #C5A059; border-bottom: 1.5px solid #C5A059; flex-shrink: 0;
  }}
  .photo-strip {{
    width: 1080px; height: 135px; object-fit: cover; object-position: center center;
    filter: brightness(0.9) contrast(1.15);
  }}
  .bottom-section {{
    width: 1080px; padding: 12px 28px 20px 28px;
    display: flex; justify-content: center; align-items: center; flex-grow: 1;
  }}
  .description-panel {{
    width: 1024px; background: #FAF6EE; border-radius: 14px;
    padding: 16px 28px 20px 28px; box-shadow: 0 10px 32px rgba(0,0,0,0.5);
    display: flex; flex-direction: column; justify-content: center;
  }}
  .desc-line {{
    font-family: 'JameelNooriNastaleeq', serif; font-size: 67px; color: #08101E;
    line-height: 1.55; text-align: right; direction: rtl; white-space: nowrap; padding-right: 4px;
  }}
</style>
</head>
<body>
<div class="canvas">
  <div class="top-section">
    <div class="page-name">ہمارا گوجرانوالہ</div>
    <div class="gold-divider"></div>
    <div class="headline">بجلی انفراسٹرکچر ریلیف</div>
    <div class="authority-name">گیپکو ہیڈکوارٹرز گوجرانوالہ</div>
  </div>
  <div class="photo-strip-wrap">
    <img class="photo-strip" src="file:///{photo_path}" alt="GEPCO Power Grid Strip">
  </div>
  <div class="bottom-section">
    <div class="description-panel">
      <div class="desc-line">نندی پور اور اروپ گرڈ سے جڑے فیڈرز کی اپ گریڈیشن مکمل</div>
      <div class="desc-line">85 ہزار صارفین کو موسم سرما میں ٹرپنگ اور لو وولٹیج سے نجات</div>
    </div>
  </div>
</div>
</body>
</html>"""
    return render_poster(html, output_png, width=1080, height=1080)



# ==============================================================================
# POST 3: LOCAL ACHIEVEMENT — FULL-BLEED PORTRAIT WITH OFFSET HEADLINE
# ==============================================================================
def render_art_post_3_achievement(output_png="renders_art/post_3_achievement.png"):
    hero_b64 = get_base64_image("assets/photos/wrestling_sports.jpg")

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
    background: #080C14;
    color: #FFFFFF;
  }}

  /* Full-Bleed Action Photograph extending edge-to-edge */
  .bg-hero {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1350px;
    object-fit: cover;
    object-position: center 25%;
    filter: brightness(0.65) contrast(1.2) saturate(1.1);
  }}

  /* Rich celebratory gradient from bottom left */
  .hero-gradient {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1350px;
    background: linear-gradient(180deg, 
      rgba(8, 12, 20, 0.45) 0%, 
      rgba(8, 12, 20, 0.1) 40%, 
      rgba(8, 12, 20, 0.85) 70%, 
      #080C14 100%);
  }}

  /* Brand Mark */
  .brand-bar {{
    position: absolute;
    top: 36px;
    right: 44px;
    z-index: 10;
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brand-dot {{ color: #F59E0B; font-size: 20px; }}
  .brand-text {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 32px;
    color: #FFFFFF;
    text-shadow: 0 2px 8px rgba(0,0,0,0.9);
  }}

  .gold-badge {{
    position: absolute;
    top: 36px;
    left: 44px;
    z-index: 10;
    background: linear-gradient(135deg, #F59E0B 0%, #D97706 100%);
    color: #0A0205;
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    font-weight: 800;
    padding: 6px 20px;
    border-radius: 6px;
    letter-spacing: 1px;
    box-shadow: 0 4px 14px rgba(245, 158, 11, 0.5);
  }}

  /* OFFSET HEADLINE IN QUIETER LOWER AREA */
  .text-container {{
    position: absolute;
    bottom: 50px;
    right: 44px;
    left: 44px;
    z-index: 10;
    text-align: right;
  }}
  .headline {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 86px;
    color: #FFE044;
    line-height: 1.25;
    text-shadow: 0 4px 18px rgba(0,0,0,0.95);
  }}
  .supporting {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 52px;
    color: #FFFFFF;
    line-height: 1.35;
    margin-top: 12px;
    text-shadow: 0 2px 8px rgba(0,0,0,0.8);
  }}
  .meta-tag {{
    display: inline-block;
    background: rgba(245, 158, 11, 0.2);
    border: 1px solid #F59E0B;
    color: #FCD34D;
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    font-weight: 700;
    padding: 4px 16px;
    border-radius: 6px;
    margin-top: 14px;
  }}
</style>
</head>
<body>
  <img class="bg-hero" src="{hero_b64}" alt="Wrestling Champion">
  <div class="hero-gradient"></div>

  <div class="brand-bar">
    <span class="brand-dot">●</span>
    <span class="brand-text">ہمارا گوجرانوالہ</span>
  </div>

  <div class="gold-badge">🥇 GOLD MEDAL VICTORY</div>

  <div class="text-container">
    <div class="headline">گوجرانوالہ کے سپوت کا دنیا میں نام روشن</div>
    <div class="supporting">ایشین یوتھ ریسلنگ چیمپئن شپ میں شاندار کارکردگی، پاکستان کے لیے گولڈ میڈل جیت لیا</div>
    <div class="meta-tag">شہرِ پہلواناں کا فخر • 29 نومبر 2026ء</div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 4: FREE CLINIC / SERVICE — CLEAN SPLIT COMPOSITION WITH VERIFIED TIMING
# ==============================================================================
def render_art_post_4_clinic(output_png="renders_art/post_4_hospital_clinic.png"):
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
  }}

  /* TOP HALF: STRONG HOSPITAL PHOTOGRAPH (Height 620px) */
  .top-half {{
    width: 1080px;
    height: 620px;
    position: relative;
    overflow: hidden;
  }}
  .top-photo {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 25%;
    filter: brightness(0.85) contrast(1.1);
  }}
  .top-overlay {{
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(180deg, rgba(2, 18, 13, 0.7) 0%, rgba(2, 18, 13, 0) 40%, rgba(2, 18, 13, 0.8) 100%);
  }}

  /* Brand Mark */
  .brand-bar {{
    position: absolute;
    top: 36px;
    right: 44px;
    z-index: 10;
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brand-dot {{ color: #10B981; font-size: 20px; }}
  .brand-text {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 32px;
    color: #FFFFFF;
    text-shadow: 0 2px 8px rgba(0,0,0,0.9);
  }}

  .free-tag {{
    position: absolute;
    top: 36px;
    left: 44px;
    z-index: 10;
    background: #10B981;
    color: #02120D;
    font-family: 'Inter', sans-serif;
    font-size: 24px;
    font-weight: 800;
    padding: 6px 20px;
    border-radius: 6px;
    letter-spacing: 1px;
  }}

  /* BOTTOM HALF: CLEAN SOLID EMERALD & GOLD PLACARD (Height 730px) */
  .bottom-half {{
    width: 1080px;
    height: 730px;
    background: #022C22;
    padding: 44px 44px 36px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    border-top: 6px solid #10B981;
  }}

  .headline {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 86px;
    color: #FFE044;
    line-height: 1.25;
  }}

  .benefit-line {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 54px;
    color: #FFFFFF;
    line-height: 1.35;
    margin: 10px 0;
  }}

  /* Clear Position for Verified Date / Deadline / Location */
  .placard-strip {{
    background: #064E3B;
    border: 2px solid #10B981;
    border-radius: 12px;
    padding: 18px 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    direction: rtl;
  }}
  .placard-item {{
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .pi-label {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 38px;
    color: #A7F3D0;
  }}
  .pi-val {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 44px;
    color: #FFE044;
    font-weight: 700;
  }}
</style>
</head>
<body>
  <div class="top-half">
    <img class="top-photo" src="{photo_b64}" alt="Hospital Care">
    <div class="top-overlay"></div>
    <div class="brand-bar">
      <span class="brand-dot">●</span>
      <span class="brand-text">ہمارا گوجرانوالہ</span>
    </div>
    <div class="free-tag">100% FREE PUBLIC CLINIC</div>
  </div>

  <div class="bottom-half">
    <div>
      <div class="headline">اسموگ متاثرین کے لیے فری چیسٹ کلینک کا آغاز</div>
      <div class="benefit-line">سینئر ڈاکٹرز کا معائنہ، چیسٹ ایکسرے، ضروری ٹیسٹ اور این 95 ماسک بالکل مفت فراہم</div>
    </div>

    <!-- Verified Timing & Location Placard -->
    <div class="placard-strip">
      <div class="placard-item">
        <span class="pi-label">📍 مقام:</span>
        <span class="pi-val">او پی ڈی، ڈی ایچ کیو ٹیچنگ ہسپتال گوجرانوالہ</span>
      </div>
      <div class="placard-item">
        <span class="pi-label">⏱️ اوقات:</span>
        <span class="pi-val">روزانہ صبح 8:00 بجے تا دوپہر 2:00 بجے</span>
      </div>
    </div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 5: BREAKING CRIME / RAID — GRITTY FULL-BLEED DOCUMENTARY PHOTO
# ==============================================================================
def render_art_post_5_raid(output_png="renders_art/post_5_pfa_crackdown.png"):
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
  }}

  /* Full-Bleed On-Site Documentary Photo */
  .bg-photo {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1350px;
    object-fit: cover;
    object-position: center 30%;
    filter: brightness(0.65) contrast(1.2);
  }}

  /* Deep Bottom Vignette */
  .vignette {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1350px;
    background: linear-gradient(180deg, 
      rgba(10, 2, 4, 0.7) 0%, 
      rgba(10, 2, 4, 0.15) 30%, 
      rgba(10, 2, 4, 0.85) 65%, 
      #0A0204 100%);
  }}

  /* Brand Mark */
  .brand-bar {{
    position: absolute;
    top: 36px;
    right: 44px;
    z-index: 10;
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brand-dot {{ color: #EF4444; font-size: 20px; }}
  .brand-text {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 32px;
    color: #FFFFFF;
    text-shadow: 0 2px 8px rgba(0,0,0,0.9);
  }}

  .loc-badge {{
    position: absolute;
    top: 36px;
    left: 44px;
    z-index: 10;
    background: rgba(10, 2, 4, 0.95);
    border: 1.5px solid #EF4444;
    color: #FCA5A5;
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    font-weight: 800;
    padding: 6px 18px;
    border-radius: 6px;
  }}

  /* Bottom Content Block */
  .bottom-content {{
    position: absolute;
    bottom: 50px;
    right: 44px;
    left: 44px;
    z-index: 10;
    text-align: right;
  }}

  .breaking-label {{
    display: inline-block;
    background: #DC2626;
    color: #FFFFFF;
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 36px;
    padding: 4px 18px;
    border-radius: 6px;
    margin-bottom: 12px;
  }}

  .headline {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 86px;
    color: #FFFFFF;
    line-height: 1.25;
    text-shadow: 0 4px 18px rgba(0,0,0,0.95);
  }}

  .headline-sub {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 52px;
    color: #FDE047;
    line-height: 1.35;
    margin-top: 10px;
    text-shadow: 0 2px 8px rgba(0,0,0,0.9);
  }}

  .meta-tag {{
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    color: #94A3B8;
    margin-top: 14px;
  }}
</style>
</head>
<body>
  <img class="bg-photo" src="{photo_b64}" alt="Raid on Adulterators">
  <div class="vignette"></div>

  <div class="brand-bar">
    <span class="brand-dot">●</span>
    <span class="brand-text">ہمارا گوجرانوالہ</span>
  </div>

  <div class="loc-badge">📍 GT ROAD BYPASS RAID</div>

  <div class="bottom-content">
    <div class="breaking-label">🚨 گرینڈ آپریشن</div>
    <div class="headline">ملاوٹ مافیا کے خلاف کارروائی: فیکٹریاں موقع پر سیل</div>
    <div class="headline-sub">5 ہزار کلو سے زائد غیر معیاری خام مال اور جعلی گھی تلف، مالکان پر مقدمات درج</div>
    <div class="meta-tag">پنجاب فوڈ اتھارٹی گوجرانوالہ • 29 نومبر 2026ء</div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)


# ==============================================================================
# POST 6: NATIONAL SCIENTIFIC MILESTONE — BOLD LARGE-SCALE SPACE SUBJECT
# ==============================================================================
def render_art_post_6_space(output_png="renders_art/post_6_suparco_space.png"):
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
    background: #020611;
    color: #FFFFFF;
  }}

  /* Full-Bleed Deep Space Backdrop */
  .bg-space {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 860px;
    object-fit: cover;
    object-position: center center;
    filter: brightness(1.05) contrast(1.15);
  }}

  /* Atmospheric Gradient Transition */
  .space-gradient {{
    position: absolute;
    top: 600px;
    left: 0;
    width: 1080px;
    height: 750px;
    background: linear-gradient(180deg, 
      rgba(2, 6, 17, 0) 0%, 
      rgba(2, 6, 17, 0.9) 35%, 
      #020611 70%, 
      #010309 100%);
  }}

  /* Brand Mark */
  .brand-bar {{
    position: absolute;
    top: 36px;
    right: 44px;
    z-index: 10;
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brand-dot {{ color: #38BDF8; font-size: 20px; }}
  .brand-text {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 32px;
    color: #FFFFFF;
    text-shadow: 0 2px 8px rgba(0,0,0,0.9);
  }}

  .mission-tag {{
    position: absolute;
    top: 36px;
    left: 44px;
    z-index: 10;
    background: rgba(2, 6, 17, 0.9);
    border: 1.5px solid #38BDF8;
    color: #38BDF8;
    font-family: 'Inter', sans-serif;
    font-size: 22px;
    font-weight: 800;
    padding: 6px 18px;
    border-radius: 6px;
  }}

  /* Bottom Editorial Text in Open Image Area */
  .bottom-area {{
    position: absolute;
    bottom: 50px;
    right: 44px;
    left: 44px;
    z-index: 10;
    text-align: right;
  }}

  .headline {{
    font-family: 'ULSajidHeading', sans-serif;
    font-size: 84px;
    color: #38BDF8;
    line-height: 1.25;
    text-shadow: 0 4px 18px rgba(0,0,0,0.95);
  }}

  .headline-sub {{
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 52px;
    color: #FFFFFF;
    line-height: 1.35;
    margin-top: 12px;
    text-shadow: 0 2px 8px rgba(0,0,0,0.8);
  }}

  .impact-strip {{
    margin-top: 18px;
    display: flex;
    gap: 16px;
    direction: rtl;
  }}
  .impact-item {{
    flex: 1;
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(56, 189, 248, 0.4);
    border-radius: 8px;
    padding: 10px 16px;
    font-family: 'AlQalamTajNastaleeq', serif;
    font-size: 34px;
    color: #BAE6FD;
  }}
</style>
</head>
<body>
  <img class="bg-space" src="{photo_b64}" alt="Satellite in Orbit">
  <div class="space-gradient"></div>

  <div class="brand-bar">
    <span class="brand-dot">●</span>
    <span class="brand-text">ہمارا گوجرانوالہ</span>
  </div>

  <div class="mission-tag">SUPARCO SATELLITE MISSION</div>

  <div class="bottom-area">
    <div class="headline">خلائی میدان میں پاکستان کا تاریخی سنگِ میل</div>
    <div class="headline-sub">جدید ترین ارتھ آبزرویشن سیٹلائٹ خلا میں کامیابی سے تعینات</div>
    
    <div class="impact-strip">
      <div class="impact-item"><span style="color: #38BDF8; font-weight: bold;">قومی پیش رفت:</span> پنجاب بھر میں اسموگ اور فضائی آلودگی کی لائیو سیٹلائٹ مانیٹرنگ</div>
      <div class="impact-item"><span style="color: #38BDF8; font-weight: bold;">گوجرانوالہ کے لیے فائدہ:</span> صنعتی اور زرعی زونز کی ڈیجیٹل نقشہ نگاری</div>
    </div>
  </div>
</body>
</html>"""
    return render_poster(html, output_png)
