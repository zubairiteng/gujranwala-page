"""
Runner to generate all 6 full-bleed art-directed posters for Hamara Gujranwala.
"""

import os
import art_directed_poster_engine

OUTPUT_DIR = "renders_art"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def main():
    print("🎨 Rendering Art-Directed Full-Bleed Posters for Hamara Gujranwala...\n")

    print("--- 1. Rendering AQI (Open Arc & Giant Reading) ---")
    art_directed_poster_engine.render_art_post_1_aqi(f"{OUTPUT_DIR}/post_1_aqi_alert.png")

    print("\n--- 2. Rendering Traffic / Road (Diagonal Division Slash) ---")
    art_directed_poster_engine.render_art_post_2_traffic(f"{OUTPUT_DIR}/post_2_traffic_fog.png")

    print("\n--- 3. Rendering Local Achievement (Full-Bleed Hero Portrait) ---")
    art_directed_poster_engine.render_art_post_3_achievement(f"{OUTPUT_DIR}/post_3_achievement.png")

    print("\n--- 4. Rendering Free Clinic (Clean Split Placard) ---")
    art_directed_poster_engine.render_art_post_4_clinic(f"{OUTPUT_DIR}/post_4_hospital_clinic.png")

    print("\n--- 5. Rendering Breaking Crime / Raid (Gritty Full-Bleed Documentary) ---")
    art_directed_poster_engine.render_art_post_5_raid(f"{OUTPUT_DIR}/post_5_pfa_crackdown.png")

    print("\n--- 6. Rendering National Space Milestone (Bold Large-Scale Satellite) ---")
    art_directed_poster_engine.render_art_post_6_space(f"{OUTPUT_DIR}/post_6_suparco_space.png")

    print("\n🎉 Finished all 6 Art-Directed Full-Bleed Posters successfully!")

if __name__ == "__main__":
    main()
