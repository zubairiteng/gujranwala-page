"""
OpenAI DALL-E 3 Image Generator for Hamara Gujranwala Facebook Page.
Generates photorealistic, high-impact poster visuals tailored to Gujranwala news,
food heritage, wrestling legends, crime crackdowns, and public announcements.
"""

import os
import requests
from openai import OpenAI

def _load_env_if_needed():
    if not os.getenv("OPENAI_API_KEY") and os.path.exists(".env"):
        try:
            with open(".env", "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
        except Exception as e:
            print(f"Warning loading .env: {e}")

def generate_gpt_image(prompt_description, output_path="gpt_generated_poster.png", size="1024x1024", quality="standard"):
    """
    Generate an image using OpenAI's latest image models.
    Reads OPENAI_API_KEY from environment variables or .env file.
    Tries available image models (chatgpt-image-latest, gpt-image-1-mini, gpt-image-1.5, gpt-image-2).
    """
    _load_env_if_needed()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set. Please provide your OpenAI API key.")

    client = OpenAI(api_key=api_key)

    # Enhance the prompt with professional editorial photography keywords
    full_prompt = (
        f"Professional editorial news photography, dramatic cinematic lighting, highly detailed, photorealistic 8k: "
        f"{prompt_description}. "
        f"Location context: Gujranwala, Punjab, Pakistan. Clean composition, suitable for a major news broadcast poster."
    )

    models_to_try = ["chatgpt-image-latest", "gpt-image-1-mini", "gpt-image-1.5", "gpt-image-2"]
    last_err = None

    for model_name in models_to_try:
        try:
            print(f"🎨 Generating image via OpenAI model '{model_name}'...")
            print(f"📝 Prompt: {prompt_description[:100]}...")

            response = client.images.generate(
                model=model_name,
                prompt=full_prompt,
                n=1
            )

            image_url = response.data[0].url
            print(f"📥 Downloading generated image from OpenAI...")
            img_data = requests.get(image_url).content
            
            os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
            with open(output_path, "wb") as f:
                f.write(img_data)

            print(f"✅ Saved generated image to: {output_path}")
            return output_path
        except Exception as e:
            last_err = e
            err_str = str(e)
            if "insufficient_quota" in err_str or "credit_balance_exhausted" in err_str:
                print(f"❌ OpenAI Quota Error: Account has $0.00 credits remaining.")
                print(f"👉 Please add prepaid API credits at: https://platform.openai.com/settings/organization/billing")
                raise e
            print(f"⚠️ Model '{model_name}' failed: {e}. Trying next candidate...")

    raise last_err
