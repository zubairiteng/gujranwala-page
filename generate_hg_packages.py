"""
Runner script to generate all 6 Hamara Gujranwala (ہمارا گوجرانوالہ) posters
and export both 1080x1350 PNG and 360x450 mobile feed previews.
"""

import os
import hg_poster_engine

OUTPUT_DIR = "renders_hg"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def main():
    print("🚀 Starting Batch Rendering for Hamara Gujranwala (ہمارا گوجرانوالہ)...\n")

    print("--- 1. Rendering AQI & Smog Public Alert ---")
    hg_poster_engine.render_post_1_aqi(f"{OUTPUT_DIR}/post_1_aqi_alert.png")

    print("\n--- 2. Rendering Breaking Crime / PFA Raid ---")
    hg_poster_engine.render_post_2_pfa(f"{OUTPUT_DIR}/post_2_pfa_crackdown.png")

    print("\n--- 3. Rendering GEPCO Civic Infrastructure Relief ---")
    hg_poster_engine.render_post_3_gepco(f"{OUTPUT_DIR}/post_3_gepco_upgrade.png")

    print("\n--- 4. Rendering DHQ Free Healthcare Opportunity ---")
    hg_poster_engine.render_post_4_hospital(f"{OUTPUT_DIR}/post_4_hospital_clinic.png")

    print("\n--- 5. Rendering SUPARCO Space & Science Milestone ---")
    hg_poster_engine.render_post_5_space(f"{OUTPUT_DIR}/post_5_suparco_space.png")

    print("\n--- 6. Rendering Traffic Fog & Road Safety Alert ---")
    hg_poster_engine.render_post_6_traffic(f"{OUTPUT_DIR}/post_6_traffic_fog.png")

    print("\n🎉 Finished generating all 6 Hamara Gujranwala posters successfully!")

if __name__ == "__main__":
    main()
