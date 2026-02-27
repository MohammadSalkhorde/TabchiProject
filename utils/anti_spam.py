import random

class AntiSpam:
    @staticmethod
    def randomize_text(text: str) -> str:
        invisible_chars = ['\u200b', '\u200c', '\u200d', '\u200e', '\u200f']
        emojis = ["🔹", "🔸", "✅", "🚀", "💎", "✨", "📍", "🛡️"]
        
        # اضافه کردن کاراکتر نامرئی تصادفی به انتهای متن
        suffix = "".join(random.choices(invisible_chars, k=3))
        # اضافه کردن ایموجی تصافی
        random_emoji = random.choice(emojis)
        
        return f"{text}\n\n{random_emoji} {suffix}"

    @staticmethod
    def get_random_delay(min_delay: int) -> int:
        return min_delay + random.randint(1, 10)