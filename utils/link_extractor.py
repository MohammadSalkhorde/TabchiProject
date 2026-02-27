import re

class LinkExtractor:
    @staticmethod
    def extract_links(text):
        # پیدا کردن لینک گروه‌ها و کانال‌ها با ریجکس
        group_pattern = r"(https?://t\.me/(?:\+|joinchat/)[\w-]+)"
        username_pattern = r"(https?://t\.me/[A-Za-z0-9_]{5,})"
        
        links = re.findall(group_pattern, text)
        links.extend(re.findall(username_pattern, text))
        
        # حذف لینک‌های تکراری و لینک‌های غیر ضروری
        unique_links = list(set(links))
        return [l for l in unique_links if "spambot" not in l and "bot" not in l.lower()]