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


def render_cancer_hospital_poster(output_png="renders_art/breaking_3_cancer_hospital.png"):
    bg_b64 = b64_img("assets/photos/cancer_hospital_collage_bg.png")
    tower_b64 = b64_img("assets/photos/gujranwala_clock_tower_v2.jpg")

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
    background: #87CEEB;
    font-family: 'NotoNastaliqBold', serif;
  }}

  .canvas {{
    width: 1080px;
    height: 1080px;
    position: relative;
    overflow: hidden;
  }}

  .bg-img {{
    position: absolute;
    inset: 0;
    width: 1080px;
    height: 1080px;
    object-fit: cover;
    z-index: 1;
  }}

  /* Top-Left Brand Mark */
  .brand-badge {{
    position: absolute;
    top: 18px;
    left: 18px;
    z-index: 10;
    background: linear-gradient(135deg, #065F46 0%, #064E3B 100%);
    border: 2.5px solid #FFE600;
    border-radius: 14px;
    padding: 4px 18px 8px 18px;
    color: #FFFFFF;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 28px;
    line-height: 1.4;
    box-shadow: 0 6px 18px rgba(0,0,0,0.4);
  }}

  /* Right-Side Stacked Typography Column */
  .right-col {{
    position: absolute;
    top: 12px;
    right: 20px;
    width: 610px;
    z-index: 6;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
  }}

  /* 1. Dark Green Top Banner */
  .green-banner {{
    width: 100%;
    background: linear-gradient(135deg, #045D18 0%, #023E0E 100%);
    border: 3px solid #FFFFFF;
    border-radius: 18px;
    padding: 12px 20px 10px 20px;
    text-align: center;
    box-shadow: 0 8px 22px rgba(0,0,0,0.45);
  }}
  .gb-line1 {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 38px;
    color: #FFFFFF;
    line-height: 1.35;
    white-space: nowrap;
  }}
  .gb-line2 {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 56px;
    color: #FFE600;
    line-height: 1.3;
    margin-top: 4px;
    text-shadow: 0 4px 10px rgba(0,0,0,0.65);
    white-space: nowrap;
  }}

  /* 2. Red Timeline Pill */
  .red-panel {{
    width: 100%;
    background: linear-gradient(135deg, #C80019 0%, #8E0012 100%);
    border: 3px solid #FFFFFF;
    border-radius: 16px;
    padding: 12px 20px 10px 20px;
    text-align: center;
    box-shadow: 0 8px 22px rgba(0,0,0,0.45);
  }}
  .rp-line {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 34px;
    color: #FFFFFF;
    line-height: 1.45;
    white-space: nowrap;
  }}
  .rp-line .hl-y {{
    color: #FFE600;
    font-size: 40px;
  }}

  /* 3. Giant Headline Cutout */
  .big-callout {{
    width: 100%;
    text-align: center;
    padding: 18px 0 4px 0;
  }}
  .bc-red {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 54px;
    color: #C80019;
    line-height: 1.35;
    text-shadow:
      -3px -3px 0 #FFFFFF,
       3px -3px 0 #FFFFFF,
      -3px  3px 0 #FFFFFF,
       3px  3px 0 #FFFFFF,
       0px  5px 12px rgba(0,0,0,0.45);
    white-space: nowrap;
  }}
  .bc-black {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 44px;
    color: #08101E;
    line-height: 1.35;
    margin-top: 16px;
    text-shadow:
      -2px -2px 0 #FFFFFF,
       2px -2px 0 #FFFFFF,
      -2px  2px 0 #FFFFFF,
       2px  2px 0 #FFFFFF;
    white-space: nowrap;
  }}

  /* 4. Yellow 100-Beds Card */
  .yellow-card {{
    width: 460px;
    align-self: flex-end;
    background: linear-gradient(135deg, #FFE600 0%, #FFD000 100%);
    border: 3px solid #FFFFFF;
    border-radius: 18px;
    padding: 14px 20px;
    text-align: center;
    box-shadow: 0 8px 22px rgba(0,0,0,0.4);
  }}
  .yc-text {{
    font-family: 'JameelNoori', serif;
    font-size: 44px;
    color: #08101E;
    line-height: 1.35;
    white-space: nowrap;
  }}
  .yc-num {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 50px;
    color: #C80019;
    line-height: 1.35;
    white-space: nowrap;
  }}

  /* Bottom Navy Bar (170px) */
  .bottom-bar {{
    position: absolute;
    bottom: 0;
    left: 0;
    width: 1080px;
    height: 165px;
    background: linear-gradient(90deg, #041A4D 0%, #092B7A 100%);
    border-top: 4px solid #FFE600;
    z-index: 7;
    display: flex;
    align-items: center;
    justify-content: flex-start;
    padding-right: 28px;
    padding-left: 340px;
  }}
  .bb-text {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 36px;
    color: #FFFFFF;
    line-height: 1.6;
    text-align: right;
  }}
  .bb-text .hl-y {{
    color: #FFE600;
  }}

  /* Bottom-Left Red Curved Gujranwala Badge */
  .city-corner {{
    position: absolute;
    bottom: 0;
    left: 0;
    width: 325px;
    height: 215px;
    background: linear-gradient(135deg, #D90429 0%, #9E001A 100%);
    border-top-right-radius: 190px;
    border-top: 5px solid #FFE600;
    border-right: 5px solid #FFE600;
    z-index: 9;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-end;
    padding-bottom: 14px;
    padding-right: 24px;
    box-shadow: 6px -6px 24px rgba(0,0,0,0.45);
  }}
  .tower-circle {{
    width: 96px;
    height: 96px;
    border-radius: 50%;
    border: 3px solid #FFFFFF;
    overflow: hidden;
    margin-bottom: 6px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.4);
  }}
  .tower-circle img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
  }}
  .city-pill {{
    background: #B8001F;
    border: 2.5px solid #FFFFFF;
    border-radius: 999px;
    padding: 2px 26px 6px 26px;
    color: #FFFFFF;
    font-family: 'NotoNastaliqBold', serif;
    font-size: 32px;
    line-height: 1.35;
  }}
</style>
</head>
<body>
<div class="canvas">
  <img class="bg-img" src="{bg_b64}" alt="Cancer Hospital Background">

  <div class="brand-badge">ہمارا گوجرانوالہ</div>

  <div class="right-col">
    <div class="green-banner">
      <div class="gb-line1">مریم نواز کا گوجرانوالہ میں</div>
      <div class="gb-line2">بڑا اعلان!</div>
    </div>

    <div class="red-panel">
      <div class="rp-line">وزیراعلیٰ پنجاب مریم نواز شریف کا</div>
      <div class="rp-line">آئندہ <span class="hl-y">12 ماہ</span> کے اندر گوجرانوالہ میں</div>
    </div>

    <div class="big-callout">
      <div class="bc-red">مکمل کینسر ہسپتال</div>
      <div class="bc-black">تعمیر کرنے کا اعلان</div>
    </div>

    <div class="yellow-card">
      <div class="yc-text">اعلان کے مطابق ہسپتال میں</div>
      <div class="yc-num">تقریباً 100 بیڈز</div>
      <div class="yc-text">کی سہولت فراہم کی جائے گی</div>
    </div>
  </div>

  <div class="bottom-bar">
    <div class="bb-text">
      جہاں کینسر کے مریضوں کو علاج معالجے کی <span class="hl-y">جدید سہولیات میسر ہوں گی</span>
    </div>
  </div>

  <div class="city-corner">
    <div class="tower-circle">
      <img src="{tower_b64}" alt="Gujranwala Clock Tower">
    </div>
    <div class="city-pill">گوجرانوالہ</div>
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
    render_cancer_hospital_poster()
