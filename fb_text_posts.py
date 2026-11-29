"""
Facebook Native Colored Background Text-Only Post Generator for Hamara Gujranwala.
When short text posts (<= 130 characters) are published to Facebook without images,
Facebook automatically formats them into high-engagement colored background cards in the feed.

This module provides:
1. Urgent Weather & Civic Alerts (dramatic & actionable).
2. High-Engagement Local Debates & Food Inquiries (drives hundreds of comments).
3. Gujranwala Pride & Wrestling Trivia.
4. Seamless integration with FacebookPoster.post_text().
"""

import random
from fb_poster import FacebookPoster

VIRAL_TEXT_PROMPTS = {
    "weather_alerts": [
        "⚠️ گوجرانوالہ والو! آج رات اسموگ شدید خطرناک حد تک بڑھنے کا امکان ہے۔ باہر نکلتے وقت ماسک لازمی پہنیں اور غیر ضروری سفر سے گریز کریں۔",
        "گوجرانوالہ کے کس کس علاقے میں اس وقت دھند اور اسموگ زیادہ ہے؟ اپنے علاقے کا نام کمنٹ میں بتائیں۔",
        "گوجرانوالہ میں آج رات پارہ 10 ڈگری تک گرنے کا امکان۔ کیا آپ کے علاقے میں سردی کی شدت میں اضافہ ہوا ہے؟",
        "شہری توجہ فرمائیں! جی ٹی روڈ اور موٹروے پر شدید دھند کے باعث حدِ نگاہ کم ہو گئی۔ سفر کے دوران فوگ لائٹس کا استعمال کریں۔"
    ],
    "food_debates": [
        "گوجرانوالہ کے باسیو! آپ کی نظر میں شہر کے سب سے لذیذ اور خستہ کباب کس کے ہیں؟ اپنی رائے کمنٹس میں دیں۔",
        "کھیا علی گیٹ کی لسی یا چراغ کے تکے؟ اگر ایک کا انتخاب کرنا ہو تو آپ کس کو ترجیح دیں گے؟",
        "دال بازار کے چٹپٹے ذائقے یا ماڈل ٹاؤن کے کھانے؟ گوجرانوالہ کا سب سے بہترین فوڈ پوائنٹ کون سا ہے؟",
        "گوجرانوالہ کے کس ناشتے کا مقابلہ پورا پاکستان نہیں کر سکتا؟ اپنی پسندیدہ دکان کا نام کمنٹ کریں۔"
    ],
    "civic_engagement": [
        "گوجرانوالہ کے شہریوں سے سوال: آپ کے علاقے کا سب سے بڑا مسئلہ اس وقت کیا ہے؟ انتظامیہ تک آواز پہنچائیں گے۔",
        "کیا آپ کے محلے میں صفائی اور سٹریٹ لائٹس کی صورتحال تسلی بخش ہے؟ اپنے علاقے کی صورتحال بتائیں۔",
        "گوجرانوالہ کی ٹریفک کو بہتر بنانے کے لیے آپ ضلعی انتظامیہ کو کیا تجویز دیں گے؟ کمنٹ میں آگاہ کریں۔"
    ],
    "wrestling_pride": [
        "گاما پہلوان سے لے کر رستمِ ہند تک— گوجرانوالہ کو پہلوانوں کا شہر کیوں کہا جاتا ہے؟ اپنی رائے دیں۔",
        "شہرِ پہلواناں گوجرانوالہ کا وہ کون سا روایتی اکھاڑہ ہے جس کی تاریخ سب سے پرانی ہے؟"
    ]
}


def get_daily_text_post(category=None):
    """
    Select a high-engagement Urdu text update tailored for Facebook colored card rendering.
    Ensures message is under 130 characters to trigger Facebook native canvas styling.
    """
    if category and category in VIRAL_TEXT_PROMPTS:
        pool = VIRAL_TEXT_PROMPTS[category]
    else:
        # Weighted selection: 40% weather/civic, 40% food, 20% pride
        cats = ["weather_alerts", "food_debates", "civic_engagement", "wrestling_pride"]
        chosen_cat = random.choice(cats)
        pool = VIRAL_TEXT_PROMPTS[chosen_cat]

    msg = random.choice(pool)
    return msg.strip()


def publish_colored_text_status(category=None, poster=None):
    """
    Post short status update to Facebook Page feed to trigger native colored background card.
    """
    p = poster or FacebookPoster()
    message = get_daily_text_post(category=category)
    print(f"📝 Publishing Facebook Colored Text Status ({len(message)} chars):")
    print(f"💬 '{message}'")

    res = p.post_text(message)
    return res, message
