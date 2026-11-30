import os
import subprocess
from PIL import Image

def generate_gepco_poster():
    fonts_dir = os.path.abspath("assets/fonts").replace("\\", "/")
    photo_path = os.path.abspath("assets/photos/gepco_strip.jpg").replace("\\", "/")
    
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
    padding: 16px 32px 36px 32px;
    display: flex;
    flex-direction: column;
    align-items: center;
    flex-shrink: 0;
  }}

  .page-name {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 28px;
    color: #FAF6EE;
    line-height: 1.4;
    text-align: center;
  }}

  .gold-divider {{
    width: 1016px;
    height: 1.5px;
    background: #C5A059;
    margin: 20px auto 46px auto;
  }}

  .headline {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 62px;
    color: #FAF6EE;
    line-height: 1.35;
    text-align: center;
    text-shadow: 0 4px 16px rgba(0,0,0,0.6);
    white-space: nowrap;
    margin-bottom: 6px;
  }}

  .authority-name {{
    font-family: 'NotoNastaliqBold', serif;
    font-size: 70px;
    color: #FAF6EE;
    line-height: 1.35;
    text-align: center;
    text-shadow: 0 4px 18px rgba(0,0,0,0.7);
    margin-bottom: 16px;
    white-space: nowrap;
  }}

  /* Middle Photo Strip: Power Grid & Transformers */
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
    object-position: center center;
    filter: brightness(0.9) contrast(1.15);
  }}

  /* Bottom Description Section */
  .bottom-section {{
    width: 1080px;
    padding: 12px 28px 20px 28px;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-grow: 1;
  }}

  .description-panel {{
    width: 1024px;
    background: #FAF6EE;
    border-radius: 14px;
    padding: 16px 28px 20px 28px;
    box-shadow: 0 10px 32px rgba(0,0,0,0.5);
    display: flex;
    flex-direction: column;
    justify-content: center;
  }}

  .desc-line {{
    font-family: 'JameelNooriNastaleeq', serif;
    font-size: 67px;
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
    <div class="headline">بجلی انفراسٹرکچر ریلیف</div>
    <div class="authority-name">گیپکو ہیڈکوارٹرز گوجرانوالہ</div>
  </div>

  <!-- Middle Photo Strip -->
  <div class="photo-strip-wrap">
    <img class="photo-strip" src="file:///{photo_path}" alt="GEPCO Power Grid Strip">
  </div>

  <!-- Bottom Description Panel -->
  <div class="bottom-section">
    <div class="description-panel">
      <div class="desc-line">نندی پور اور اروپ گرڈ سے جڑے فیڈرز کی اپ گریڈیشن مکمل</div>
      <div class="desc-line">85 ہزار صارفین کو موسم سرما میں ٹرپنگ اور لو وولٹیج سے نجات</div>
    </div>
  </div>
</div>
</body>
</html>"""

    os.makedirs("renders_art", exist_ok=True)
    html_file = "renders_art/daily_poster_gepco_relief_1080.html"
    png_file = "renders_art/daily_poster_gepco_relief_1080.png"
    preview_file = "renders_art/daily_poster_gepco_relief_1080_preview_360.png"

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
    generate_gepco_poster()
