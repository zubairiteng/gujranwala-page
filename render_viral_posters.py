import os
import subprocess
import base64
from PIL import Image

FONTS_DIR = os.path.abspath("assets/fonts").replace("\\", "/")


def get_browser():
    for path in [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ]:
        if os.path.exists(path):
            return path
    return "msedge"


def b64_img(path):
    ext = os.path.splitext(path)[1].lower()
    mime = "image/png" if ext == ".png" else "image/jpeg"
    with open(path, "rb") as f:
        return f"data:{mime};base64,{base64.b64encode(f.read()).decode('utf-8')}"


def render_viral_poster(
    output_png,
    bg_photo,
    alert_tag,
    headline_top,
    headline_sub,
    big_number,
    big_label,
    stat1_val,
    stat1_lbl,
    stat2_val,
    stat2_lbl,
    bottom_warning,
    theme="crimson",
):
    bg_b64 = b64_img(bg_photo)

    if theme == "crimson":
        banner_bg = "linear-gradient(135deg, #B8001F 0%, #7A0014 100%)"
        accent = "#FFE600"
        bottom_bg = "#FFE600"
        bottom_fg = "#111111"
        badge_bg = "#D90429"
    elif theme == "emerald":
        banner_bg = "linear-gradient(135deg, #046A38 0%, #024222 100%)"
        accent = "#FFE600"
        bottom_bg = "#FFE600"
        bottom_fg = "#0A1F14"
        badge_bg = "#058C42"
    else:  # cobalt / energy
        banner_bg = "linear-gradient(135deg, #003580 0%, #001D4A 100%)"
        accent = "#FFE600"
        bottom_bg = "#FFE600"
        bottom_fg = "#081426"
        badge_bg = "#D90429"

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
    font-family: 'JameelNoori';
    src: url('file:///{FONTS_DIR}/JameelNooriNastaleeq-Regular.ttf') format('truetype');
  }}
  @font-face {{
    font-family: 'BarlowBold';
    src: url('file:///{FONTS_DIR}/BarlowCondensed-ExtraBold.ttf') format('truetype');
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1080px;
    overflow: hidden;
    background: #0B1320;
    font-family: 'JameelNoori', serif;
  }}

  .canvas {{
    width: 1080px;
    height: 1080px;
    position: relative;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  /* Full-bleed bright upper photo with smooth lower scrim */
  .bg-photo {{
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 760px;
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
      rgba(6, 12, 24, 0.55) 38%,
      rgba(8, 16, 30, 0.94) 64%,
      rgba(8, 16, 30, 0.99) 100%
    );
    z-index: 2;
  }}

  .content {{
    position: relative;
    z-index: 3;
    width: 1080px;
    height: 1080px;
    padding: 20px 24px 20px 24px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  /* Top bar: Brand + Alert Pill */
  .top-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
  }}
  .brand-pill {{
    background: rgba(8, 16, 30, 0.88);
    border: 2px solid {accent};
    color: #FFFFFF;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 28px;
    line-height: 1.5;
    padding: 4px 22px 8px 22px;
    border-radius: 999px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.45);
  }}
  .alert-pill {{
    background: {badge_bg};
    color: #FFFFFF;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 30px;
    line-height: 1.5;
    padding: 4px 26px 8px 26px;
    border-radius: 10px;
    border: 2px solid #FFFFFF;
    box-shadow: 0 4px 18px rgba(0,0,0,0.5);
  }}

  /* Spacer lets photo breathe clearly in top-left/center */
  .photo-window {{
    height: 140px;
  }}

  /* Huge Shocking Headline Banner */
  .headline-banner {{
    background: {banner_bg};
    border: 3px solid #FFFFFF;
    border-radius: 16px;
    padding: 40px 24px 20px 24px;
    box-shadow: 0 12px 32px rgba(0,0,0,0.65);
    text-align: center;
  }}
  .hl-main {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 70px;
    color: {accent};
    line-height: 1.4;
    text-shadow: 0 4px 12px rgba(0,0,0,0.75);
    white-space: nowrap;
  }}
  .hl-sub {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 52px;
    color: #FFFFFF;
    line-height: 1.45;
    margin-top: 32px;
    text-shadow: 0 3px 10px rgba(0,0,0,0.65);
    white-space: nowrap;
  }}

  /* Middle High-Density Stat Row */
  .stats-row {{
    display: flex;
    gap: 16px;
    width: 100%;
    align-items: stretch;
  }}
  .hero-stat {{
    flex: 1.25;
    background: #B8001F;
    border: 3px solid {accent};
    border-radius: 14px;
    padding: 10px 16px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    box-shadow: 0 8px 22px rgba(0,0,0,0.5);
  }}
  .hero-num {{
    font-family: 'BarlowBold', sans-serif;
    font-size: 86px;
    color: {accent};
    line-height: 0.95;
    letter-spacing: -1px;
    direction: ltr;
  }}
  .hero-lbl {{
    font-family: 'JameelNoori', serif;
    font-size: 48px;
    color: #FFFFFF;
    line-height: 1.3;
    margin-top: 4px;
    white-space: nowrap;
  }}

  .side-stats {{
    flex: 1.45;
    display: flex;
    flex-direction: column;
    gap: 12px;
    justify-content: space-between;
  }}
  .stat-card {{
    flex: 1;
    background: #FFFFFF;
    border-radius: 12px;
    padding: 8px 18px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 6px 16px rgba(0,0,0,0.4);
  }}
  .stat-lbl {{
    font-family: 'JameelNoori', serif;
    font-size: 46px;
    color: #111827;
    line-height: 1.25;
    white-space: nowrap;
  }}
  .stat-val {{
    font-family: 'BarlowBold', sans-serif;
    font-size: 48px;
    color: #B8001F;
    direction: ltr;
    line-height: 1;
    white-space: nowrap;
  }}

  /* Bottom Urgent Yellow Strip (matches user's reference!) */
  .bottom-strip {{
    background: {bottom_bg};
    color: {bottom_fg};
    border-radius: 12px;
    border: 3px solid #FFFFFF;
    padding: 10px 20px 14px 20px;
    text-align: center;
    font-family: 'JameelNoori', serif;
    font-size: 52px;
    line-height: 1.35;
    box-shadow: 0 8px 24px rgba(0,0,0,0.55);
    white-space: nowrap;
  }}
</style>
</head>
<body>
<div class="canvas">
  <img class="bg-photo" src="{bg_b64}" alt="Background">
  <div class="bg-scrim"></div>
  <div class="content">
    <div class="top-row">
      <div class="brand-pill">ہمارا گوجرانوالہ</div>
      <div class="alert-pill">{alert_tag}</div>
    </div>

    <div class="photo-window"></div>

    <div class="headline-banner">
      <div class="hl-main">{headline_top}</div>
      <div class="hl-sub">{headline_sub}</div>
    </div>

    <div class="stats-row">
      <div class="hero-stat">
        <div class="hero-num">{big_number}</div>
        <div class="hero-lbl">{big_label}</div>
      </div>
      <div class="side-stats">
        <div class="stat-card">
          <div class="stat-lbl">{stat1_lbl}</div>
          <div class="stat-val">{stat1_val}</div>
        </div>
        <div class="stat-card">
          <div class="stat-lbl">{stat2_lbl}</div>
          <div class="stat-val">{stat2_val}</div>
        </div>
      </div>
    </div>

    <div class="bottom-strip">{bottom_warning}</div>
  </div>
</div>
</body>
</html>"""

    os.makedirs(os.path.dirname(os.path.abspath(output_png)), exist_ok=True)
    html_file = output_png.replace(".png", ".html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    cmd = [
        get_browser(),
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--window-size=1080,1080",
        f"--screenshot={os.path.abspath(output_png)}",
        os.path.abspath(html_file),
    ]
    subprocess.run(cmd, check=True)

    preview = output_png.replace(".png", "_preview_360.png")
    with Image.open(output_png) as im:
        im.resize((360, 360), Image.Resampling.LANCZOS).save(preview, "PNG")
    print("Rendered:", output_png)


if __name__ == "__main__":
    # 1. Shocking / Fear Hook: Toxic Ghee & Spice Raid
    render_viral_poster(
        output_png="renders_art/viral_1_pfa_toxic_ghee.png",
        bg_photo="assets/photos/pfa_grand_raid.jpg",
        alert_tag="بریکنگ الرٹ",
        headline_top="گوجرانوالہ میں زہریلا گھی!",
        headline_sub="گھروں تک پہنچنے سے پہلے فیکٹریاں سیل",
        big_number="5,000 KG",
        big_label="زہریلا سامان تلف",
        stat1_val="GT ROAD",
        stat1_lbl="خفیہ یونٹس پکڑے گئے",
        stat2_val="3 UNITS",
        stat2_lbl="مالکان پر مقدمات درج",
        bottom_warning="خبردار! کھلا گھی اور مصالحہ خریدتے وقت پیکنگ لازمی چیک کریں",
        theme="crimson",
    )

    # 2. Greed / Benefit Hook: Free Smog & Chest Clinic
    render_viral_poster(
        output_png="renders_art/viral_2_dhq_free_clinic.png",
        bg_photo="assets/photos/teaching_hospital_clean.jpg",
        alert_tag="بڑی سہولت",
        headline_top="بغیر فیس مفت علاج اور دوائیں!",
        headline_sub="گوجرانوالہ والوں کے لیے خصوصی کیمپ",
        big_number="100%",
        big_label="مفت معائنہ و دوائیں",
        stat1_val="8AM - 2PM",
        stat1_lbl="ڈی ایچ کیو ہسپتال",
        stat2_val="N95 FREE",
        stat2_lbl="اسموگ و سانس کا علاج",
        bottom_warning="بغیر پرچی فیس ماہر ڈاکٹرز سے چیک اپ — آج ہی فائدہ اٹھائیں!",
        theme="emerald",
    )

    # 3. Benefit / Relief Hook: GEPCO Power Grid
    render_viral_poster(
        output_png="renders_art/viral_3_gepco_relief.png",
        bg_photo="assets/photos/gepco_pristine.jpg",
        alert_tag="بڑی خوشخبری",
        headline_top="بجلی کی ٹرپنگ سے نجات!",
        headline_sub="85 ہزار گھروں کا بڑا مسئلہ حل",
        big_number="85,000+",
        big_label="صارفین کو فائدہ",
        stat1_val="132 KV",
        stat1_lbl="نندی پور و اروپ گرڈ",
        stat2_val="12 FEEDERS",
        stat2_lbl="لو وولٹیج ختم",
        bottom_warning="سردیوں میں بلا تعطل بجلی کے لیے نئے فیڈرز فعال کر دیے گئے!",
        theme="cobalt",
    )
