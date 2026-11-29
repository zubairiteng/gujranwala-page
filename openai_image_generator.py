"""
OpenAI DALL-E 3 Image Generator for Hamara Gujranwala Facebook Page.
Generates photorealistic, high-impact poster visuals tailored to Gujranwala news,
food heritage, wrestling legends, crime crackdowns, and public announcements.
"""

import os
import requests
from openai import OpenAI

def generate_gpt_image(prompt_description, output_path="gpt_generated_poster.png", size="1024x1024", quality="standard"):
    """
    Generate an image using OpenAI's DALL-E 3 model.
    Reads OPENAI_API_KEY from environment variables or .env file.
    """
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

    print(f"🎨 Generating image via OpenAI DALL-E 3...")
    print(f"📝 Prompt: {prompt_description[:100]}...")

    response = client.images.generate(
        model="dall-e-3",
        prompt=full_prompt,
        size=size,
        quality=quality,
        n=1
    )

    image_url = response.data[0].url
    print(f"📥 Downloading generated image from OpenAI...")
    
    img_data = requests.get(image_url).content
    with open(output_path, "wb") as f:
        f.write(img_data)

    print(f"✅ Saved generated image to: {output_path}")
    return output_path
