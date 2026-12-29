import pandas as pd
import tiktoken
from transformers import AutoTokenizer

# Model 1: OpenAI cl100k_base (GPT-4 / GPT-3.5-turbo)
enc1 = tiktoken.get_encoding("cl100k_base")
# Model 2: GPT-2 (Hugging Face open tokenizer - downloads small files once, no API key needed)
enc2 = AutoTokenizer.from_pretrained("gpt2")


def count_both(text: str) -> tuple[int, int]:
    return len(enc1.encode(text)), len(enc2.encode(text))


# --- Task 3: 10 Business Sentences (Wool Scarves Shop) ---
# (You can add your Task 2 provided 10 sentences the exact same way.)
business_sentences = [
    ("EN", "Do you have this wool scarf in black?"),
    ("RU", "Kya yeh wool scarf black color mein available hai?"),
    ("UR", "کیا یہ اون کا اسکارف کالے رنگ میں دستیاب ہے؟"),
    ("EN", "What is the price of the winter deal?"),
    ("RU", "Winter deal ki price kya hai?"),
    ("UR", "ونٹر ڈیل کی قیمت کیا ہے؟"),
    ("EN", "How long does delivery take to Faisalabad?"),
    ("RU", "Faisalabad mein delivery kitne din mein hoti hai?"),
    ("UR", "فیصل آباد میں ڈیلیوری کتنے دن میں ہوتی ہے؟"),
    ("EN", "Can I pay cash on delivery?"),
    ("RU", "Kya main cash on delivery pay kar sakta hoon?"),
    ("UR", "کیا میں کیش آن ڈیلیوری ادائیگی کر سکتا ہوں؟"),
    ("EN", "Please send me the full price list."),
    ("RU", "Meharbani karke mujhe poori price list bhej dein."),
    ("UR", "براہ کرم مجھے مکمل پرائس لسٹ بھیج دیں۔"),
    ("EN", "Is there a discount on three scarves?"),
    ("RU", "Kya teen scarves par discount hai?"),
    ("UR", "کیا تین اسکارف پر رعایت ہے؟"),
    ("EN", "My order has not arrived yet."),
    ("RU", "Mera order abhi tak nahi aaya."),
    ("UR", "میرا آرڈر ابھی تک نہیں آیا۔"),
    ("EN", "Can I exchange the color if I don't like it?"),
    ("RU", "Agar mujhe color pasand na aaye to kya exchange ho sakta hai?"),
    ("UR", "اگر مجھے رنگ پسند نہ آئے تو کیا میں تبدیل کروا سکتا ہوں؟"),
    ("EN", "Where can I scan the QR code to order?"),
    ("RU", "Order karne ke liye QR code kahan scan karoon?"),
    ("UR", "آرڈر کرنے کے لیے کیو آر کوڈ کہاں اسکین کروں؟"),
    ("EN", "Thank you for the fast service!"),
    ("RU", "Tez service ke liye shukriya!"),
    ("UR", "تیز سروس کے لیے شکریہ!"),
]

rows = []
for i, (lang, text) in enumerate(business_sentences, start=1):
    t1, t2 = count_both(text)
    rows.append({
        "id": (i - 1) // 3 + 1,
        "language": lang,
        "text": text,
        "cl100k_tokens": t1,
        "gpt2_tokens": t2,
    })

df = pd.DataFrame(rows)
df.to_csv("my_token_counts.csv", index=False, encoding="utf-8-sig")
print("=== Summary by Language (Average Tokens per Sentence) ===")
print(df.groupby("language")[["cl100k_tokens", "gpt2_tokens"]].agg(["mean", "sum"]).round(2))

# --- Task 4: 4 Words, Each with 3 Spellings ---
spellings = [
    ("price", ["price", "pryce", "p r i c e"]),
    ("delivery", ["delivery", "delivry", "dlvry"]),
    ("discount", ["discount", "disount", "discont"]),
    ("scarf", ["scarf", "skarf", "scarff"]),
]

print("\n=== Spelling Comparison Table ===")
print(f"{'Word':<10} | {'Spelling':<12} | {'cl100k':<6} | {'gpt2':<6}")
print("-" * 44)
for base, variants in spellings:
    for v in variants:
        t1, t2 = count_both(v)
        print(f"{base:<10} | {v:<12} | {t1:<6} | {t2:<6}")