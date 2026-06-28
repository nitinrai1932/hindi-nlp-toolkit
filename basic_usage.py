"""
Examples — Hindi NLP Toolkit
=============================
Run this file to see the toolkit in action.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from hindi_nlp import *

print("=" * 60)
print("   Hindi NLP Toolkit — Live Examples")
print("=" * 60)

# ── 1. Tokenization ────────────────────────────────────────────
print("\n📌 1. Tokenization")
text = "नमस्ते! मेरा नाम नितिन है, और मैं एक सॉफ्टवेयर इंजीनियर हूँ।"
tokens = tokenize(text)
print(f"   Input : {text}")
print(f"   Tokens: {tokens}")

# ── 2. Stopword Removal ────────────────────────────────────────
print("\n📌 2. Stopword Removal")
filtered = remove_stopwords(tokens)
print(f"   Before: {tokens}")
print(f"   After : {filtered}")

# ── 3. Sentiment Analysis ──────────────────────────────────────
print("\n📌 3. Sentiment Analysis")
examples = [
    "यह फिल्म बहुत शानदार और जबरदस्त थी!",
    "यह बिल्कुल बेकार और घटिया काम था।",
    "आज मौसम ठीक है।",
]
for ex in examples:
    result = sentiment_score(ex)
    emoji = "😊" if result["label"] == "positive" else "😞" if result["label"] == "negative" else "😐"
    print(f"   {emoji} [{result['label']:8}] score={result['score']:+d}  → {ex}")

# ── 4. Language Detection ──────────────────────────────────────
print("\n📌 4. Language Detection")
lang_examples = [
    "नमस्ते दुनिया",
    "নমস্কার পৃথিবী",
    "hello world",
    "मेरा name Nitin है",
]
for ex in lang_examples:
    lang = detect_language(ex)
    print(f"   '{ex}' → {lang}")

# ── 5. Word Frequency ──────────────────────────────────────────
print("\n📌 5. Word Frequency")
article = "पानी जीवन है। पानी के बिना जीवन नहीं। पानी बचाओ, जीवन बचाओ।"
freq = word_frequency(article)
print(f"   Text : {article}")
print(f"   Freq : {freq}")

# ── 6. Keyword Extraction ──────────────────────────────────────
print("\n📌 6. Keyword Extraction (Top 3)")
keywords = extract_keywords(article, top_n=3)
print(f"   Keywords: {keywords}")

# ── 7. Sentence Splitting ──────────────────────────────────────
print("\n📌 7. Sentence Splitting")
para = "राम वन गया। सीता महल में रही। लक्ष्मण भाई के साथ था।"
sentences = split_sentences(para)
for i, s in enumerate(sentences, 1):
    print(f"   [{i}] {s}")

# ── 8. Text Normalization ──────────────────────────────────────
print("\n📌 8. Text Normalization")
messy = "नमस्ते!!!   दुनिया।।।   कैसे   हो???"
clean = normalize(messy)
print(f"   Before: {messy}")
print(f"   After : {clean}")

# ── 9. Transliteration ─────────────────────────────────────────
print("\n📌 9. Hinglish → Devanagari (Approximate)")
hinglish_words = ["namaste", "pyaar", "dost", "bharat"]
for word in hinglish_words:
    deva = transliterate_to_devanagari(word)
    print(f"   {word} → {deva}")

# ── 10. Full Text Summary ──────────────────────────────────────
print("\n📌 10. Full Text Summary")
long_text = """
भारत एक महान देश है। यहाँ अनेक भाषाएँ बोली जाती हैं।
हिंदी सबसे अधिक बोली जाने वाली भाषा है। भारत की संस्कृति बहुत समृद्ध है।
यहाँ के लोग बहुत मेहनती और प्रतिभाशाली हैं।
"""
summary = text_summary(long_text)
print(f"   Word Count       : {summary['word_count']}")
print(f"   Sentence Count   : {summary['sentence_count']}")
print(f"   Unique Words     : {summary['unique_words']}")
print(f"   Avg Words/Sent   : {summary['avg_words_per_sentence']}")
print(f"   Detected Lang    : {summary['detected_language']}")
print(f"   Sentiment        : {summary['sentiment']['label']} (score={summary['sentiment']['score']})")
print(f"   Top Keywords     : {summary['top_keywords']}")

# ── Marathi Example ────────────────────────────────────────────
print("\n📌 11. Marathi Stopword Removal")
marathi_tokens = ["नमस्कार", "आणि", "जग", "खूप", "सुंदर", "आहे"]
filtered_marathi = remove_stopwords(marathi_tokens, language="marathi")
print(f"   Before: {marathi_tokens}")
print(f"   After : {filtered_marathi}")

print("\n" + "=" * 60)
print("   All examples complete! ✅")
print("=" * 60)
