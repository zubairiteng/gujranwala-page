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


def render_local_breaking_poster(
    output_png,
    strip1_red,
    strip2_black_white,
    strip2_black_yellow,
    strip3_yellow,
    main_photo,
    inset_photo=None,
    top_tag="BREAKING NEWS",
):
    main_b64 = b64_img(main_photo)
    inset_b64 = b64_img(inset_photo) if inset_photo and os.path.exists(inset_photo) else main_b64

    inset_html = f"""
    <div class="inset-wrap">
      <img src="{inset_b64}" alt="Inset">
    </div>
    <svg class="inset-arrow" viewBox="0 0 120 90" fill="none">
      <path d="M110 10 C85 55, 55 68, 18 65" stroke="#D90429" stroke-width="11" stroke-linecap="round"/>
      <polygon points="8,64 34,46 30,82" fill="#D90429"/>
      <path d="M110 10 C85 55, 55 68, 18 65" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.5"/>
    </svg>
    """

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
    height: 1350px;
    overflow: hidden;
    background: #061539;
    font-family: 'NotoNastaliqBold', serif;
  }}

  .canvas {{
    width: 1080px;
    height: 1350px;
    display: flex;
    flex-direction: column;
    position: relative;
    overflow: hidden;
  }}

  /* Top Broadcast Header (175px) */
  .header {{
    width: 1080px;
    height: 175px;
    background: radial-gradient(circle at 75% 40%, #174EA6 0%, #071947 65%, #040D26 100%);
    border-bottom: 4px solid #FFE600;
    padding: 12px 28px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-shrink: 0;
    position: relative;
  }}
  .brand-right {{
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 6px;
  }}
  .brand-ur {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 46px;
    color: #FFE600;
    line-height: 1.3;
    text-shadow: 0 4px 12px rgba(0,0,0,0.85);
  }}
  .brand-sub {{
    background: #D90429;
    color: #FFFFFF;
    font-family: 'BarlowBold', sans-serif;
    font-size: 26px;
    letter-spacing: 2px;
    padding: 3px 16px;
    border-radius: 6px;
    border: 2px solid #FFFFFF;
    direction: ltr;
  }}
  .header-left {{
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 8px;
    direction: ltr;
  }}
  .live-badge {{
    background: #FFFFFF;
    color: #B8001F;
    font-family: 'BarlowBold', sans-serif;
    font-size: 36px;
    padding: 6px 22px;
    border-radius: 10px;
    border: 3px solid #D90429;
    box-shadow: 0 4px 14px rgba(0,0,0,0.5);
    letter-spacing: 1px;
  }}
  .city-tag {{
    color: #FFFFFF;
    font-family: 'BarlowBold', sans-serif;
    font-size: 24px;
    letter-spacing: 1.5px;
    opacity: 0.92;
  }}

  /* 3 Stacked High-Contrast Headline Strips */
  .strips-stack {{
    width: 1080px;
    background: #FFFFFF;
    padding: 6px 0;
    display: flex;
    flex-direction: column;
    gap: 7px;
    flex-shrink: 0;
    z-index: 5;
    box-shadow: 0 8px 24px rgba(0,0,0,0.45);
  }}

  .strip {{
    width: 1080px;
    padding: 20px 20px 14px 20px;
    text-align: center;
    display: flex;
    justify-content: center;
    align-items: center;
    white-space: nowrap;
  }}

  .strip-red {{
    background: linear-gradient(90deg, #A40014 0%, #D90429 50%, #A40014 100%);
    color: #FFFFFF;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 48px;
    line-height: 1.4;
    text-shadow: 0 4px 10px rgba(0,0,0,0.85), 2px 2px 0 #5C000A;
  }}

  .strip-black {{
    background: linear-gradient(90deg, #0A0A0A 0%, #1C1C1C 50%, #0A0A0A 100%);
    color: #FFFFFF;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 46px;
    line-height: 1.4;
    text-shadow: 0 3px 8px rgba(0,0,0,0.9);
  }}
  .strip-black .hl-yellow {{
    color: #FFE600;
  }}

  .strip-yellow {{
    background: linear-gradient(90deg, #FFD600 0%, #FFE600 50%, #FFD600 100%);
    color: #B8001F;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 46px;
    line-height: 1.4;
    padding-top: 24px;
    text-shadow: 0 2px 0 #FFFFFF, 0 4px 8px rgba(0,0,0,0.2);
  }}

  /* Bottom Real-World Photo Zone (takes remaining ~700px) */
  .photo-zone {{
    width: 1080px;
    flex-grow: 1;
    position: relative;
    overflow: hidden;
    background: #111827;
  }}
  .main-photo {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center center;
  }}

  /* Circular Zoom Inset (Bottom Left, matching reference) */
  .inset-wrap {{
    position: absolute;
    bottom: 24px;
    left: 24px;
    width: 310px;
    height: 310px;
    border-radius: 50%;
    border: 7px solid #FFFFFF;
    outline: 5px solid #D90429;
    overflow: hidden;
    box-shadow: 0 12px 32px rgba(0,0,0,0.75);
    z-index: 6;
  }}
  .inset-wrap img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 25%;
    transform: scale(1.25);
  }}
  .inset-arrow {{
    position: absolute;
    bottom: 85px;
    left: 330px;
    width: 115px;
    height: 85px;
    z-index: 7;
    filter: drop-shadow(0 4px 6px rgba(0,0,0,0.65));
  }}
</style>
</head>
<body>
<div class="canvas">
  <div class="header">
    <div class="brand-right">
      <div class="brand-ur">ہمارا گوجرانوالہ</div>
      <div class="brand-sub">GUJRANWALA NEWS UPDATE</div>
    </div>
    <div class="header-left">
      <div class="live-badge">{top_tag}</div>
      <div class="city-tag">HAMARA GUJRANWALA OFFICIAL</div>
    </div>
  </div>

  <div class="strips-stack">
    <div class="strip strip-red">{strip1_red}</div>
    <div class="strip strip-black">{strip2_black_white} <span class="hl-yellow">{strip2_black_yellow}</span></div>
    <div class="strip strip-yellow">{strip3_yellow}</div>
  </div>

  <div class="photo-zone">
    <img class="main-photo" src="{main_b64}" alt="Scene">
    {inset_html}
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
        "--window-size=1080,1350",
        f"--screenshot={os.path.abspath(output_png)}",
        os.path.abspath(html_file),
    ]
    subprocess.run(cmd, check=True)

    preview = output_png.replace(".png", "_preview_360.png")
    with Image.open(output_png) as im:
        im.resize((360, 450), Image.Resampling.LANCZOS).save(preview, "PNG")
    print("Rendered:", output_png)


if __name__ == "__main__":
    # Story 1 (Dec 4, 2026 Real News): Peoples Colony Police Custodial Death + CPO Inquiry
    render_local_breaking_poster(
        output_png="renders_art/breaking_1_police_custody.png",
        strip1_red="پیپلز کالونی پولیس حراست میں شہری کی پراسرار ہلاکت",
        strip2_black_white="پتنگ بازی کے شبے میں گرفتار 52 سالہ شہباز",
        strip2_black_yellow="دم توڑ گیا",
        strip3_yellow="سی پی او کا نوٹس، ایس ایس پی کو انکوائری کا حکم",
        main_photo="assets/photos/pfa_grand_raid.jpg",
        inset_photo="assets/photos/gujranwala_clock_tower_v2.jpg",
        top_tag="BREAKING NEWS",
    )

    # Story 2 (Dec 4, 2026 Real News): Gujranwala 633 AQI Hazardous Alert
    render_local_breaking_poster(
        output_png="renders_art/breaking_2_aqi_633.png",
        strip1_red="گوجرانوالہ کی فضا زہریلی، ایئر کوالٹی 633 تک جا پہنچی!",
        strip2_black_white="دنیا کے آلودہ ترین شہروں میں شامل،",
        strip2_black_yellow="سانس لینا دشوار",
        strip3_yellow="شہریوں کو N95 ماسک پہننے کی ہنگامی ہدایت",
        main_photo="assets/photos/gujranwala_clock_tower_v2.jpg",
        inset_photo="assets/photos/smog_factory.jpg",
        top_tag="EMERGENCY ALERT",
    )
