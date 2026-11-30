import os
import subprocess
from PIL import Image

def generate_hospital_poster():
    fonts_dir = os.path.abspath("assets/fonts").replace("\\", "/")
    photo_path = os.path.abspath("assets/photos/hospital_strip.jpg").replace("\\", "/")
    
    html = f"""<!DOCTYPE html>
<html lang="ur" dir="rtl" style="margin:0;padding:0;width:1080px;height:1080px;overflow:hidden;">
<head>
<meta charset="utf-8">
<style>
  @font-face {{
    font-family: 'NotoNastaliqBold';
    src: url('file:///{fonts_dir}/NotoNastaliqUrdu-Bold.ttf') format('truetype');
    font-weight: 700;
    font-style: normal;
  }}
  @font-face {{
    font-family: 'JameelNooriNastaleeq';
    src: url('file:///{fonts_dir}/JameelNooriNastaleeq-Regular.ttf') format('truetype');
    font-weight: normal;
    font-style: normal;
  }}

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

    os.makedirs("renders_art", exist_ok=True)
    html_file = "renders_art/daily_poster_dhq_clinic_1080.html"
    png_file = "renders_art/daily_poster_dhq_clinic_1080.png"
    preview_file = "renders_art/daily_poster_dhq_clinic_1080_preview_360.png"

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    browser = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--window-size=1080,1080",
        f"--screenshot={os.path.abspath(png_file)}",
        os.path.abspath(html_file)
    ]
    subprocess.run(cmd, check=True)

    with Image.open(png_file) as img:
        preview_img = img.resize((360, 360), Image.Resampling.LANCZOS)
        preview_img.save(preview_file, "PNG")

    print("Rendered:", png_file, preview_file)

if __name__ == "__main__":
    generate_hospital_poster()
