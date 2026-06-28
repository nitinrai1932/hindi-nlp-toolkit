"""
Hindi NLP Toolkit
=================
A lightweight, zero-dependency NLP toolkit for Hindi and Indian languages.
Supports tokenization, transliteration, sentiment analysis, stopword removal,
text normalization, and more.

Author: Open Source Community
License: MIT
"""

import re
import unicodedata
from typing import List, Dict, Tuple, Optional


# ─────────────────────────────────────────────
#  STOPWORDS
# ─────────────────────────────────────────────

HINDI_STOPWORDS = {
    "और", "का", "की", "के", "है", "हैं", "में", "को", "से", "पर",
    "यह", "वह", "इस", "उस", "एक", "हो", "था", "थी", "थे", "कि",
    "जो", "भी", "तो", "या", "नहीं", "हम", "तुम", "आप", "वे", "ये",
    "मैं", "मेरा", "मेरी", "मुझे", "उनका", "उनकी", "उन्हें", "इसे",
    "उसे", "कर", "करना", "किया", "करते", "करती", "करता", "होता",
    "होती", "होते", "जाता", "जाती", "जाते", "रहा", "रही", "रहे",
    "लिए", "साथ", "बाद", "पहले", "अब", "तब", "जब", "यहाँ", "वहाँ",
    "सभी", "कुछ", "बहुत", "अधिक", "कम", "ज्यादा", "इतना", "उतना",
    "क्या", "कैसे", "कब", "कहाँ", "क्यों", "कौन", "किसने", "किसको",
    "ने", "द्वारा", "तक", "बिना", "हर", "सब", "जैसे", "वैसे",
}

MARATHI_STOPWORDS = {
    "आणि", "आहे", "हे", "ते", "या", "त्या", "मी", "तू", "तो", "ती",
    "आम्ही", "तुम्ही", "ते", "काय", "कसे", "केव्हा", "कुठे", "का",
    "कोण", "नाही", "होते", "होता", "होती", "असतो", "असते", "करतो",
    "करते", "करतात", "एक", "दोन", "सर्व", "काही", "खूप", "जास्त",
    "कमी", "आता", "मग", "तर", "पण", "म्हणून", "च", "ला", "ने", "ची",
}

BENGALI_STOPWORDS = {
    "এবং", "আর", "কিন্তু", "তবে", "যে", "এই", "সেই", "তার", "তাদের",
    "আমি", "তুমি", "সে", "আমরা", "তোমরা", "তারা", "কি", "কে", "কোথায়",
    "কখন", "কেন", "কিভাবে", "না", "নেই", "হয়", "হয়েছে", "করে", "করেছে",
    "আছে", "ছিল", "থেকে", "পর্যন্ত", "জন্য", "সাথে", "মধ্যে", "উপর",
    "নিচে", "আগে", "পরে", "এখন", "তখন", "সব", "কিছু", "অনেক", "একটু",
}


# ─────────────────────────────────────────────
#  SENTIMENT LEXICON  (Hindi)
# ─────────────────────────────────────────────

POSITIVE_WORDS = {
    "अच्छा": 2, "बढ़िया": 2, "शानदार": 3, "खुश": 2, "प्यार": 3,
    "सुंदर": 2, "बेहतरीन": 3, "मजेदार": 2, "खूबसूरत": 2, "प्रसन्न": 2,
    "उत्कृष्ट": 3, "सफल": 2, "जीत": 2, "आनंद": 2, "स्वस्थ": 2,
    "महान": 3, "श्रेष्ठ": 3, "पसंद": 2, "लाजवाब": 3, "कमाल": 2,
    "धन्यवाद": 1, "शुक्रिया": 1, "अद्भुत": 3, "जबरदस्त": 3,
    "हाँ": 1, "बिल्कुल": 1, "जरूर": 1, "सही": 2, "ठीक": 1,
}

NEGATIVE_WORDS = {
    "बुरा": -2, "खराब": -2, "नफरत": -3, "दुखी": -2, "गलत": -2,
    "बेकार": -2, "घटिया": -3, "निराश": -2, "नाराज": -2, "परेशान": -2,
    "असफल": -2, "हार": -2, "बीमार": -2, "डर": -2, "चिंता": -2,
    "समस्या": -1, "मुश्किल": -1, "कठिन": -1, "दर्द": -2, "तकलीफ": -2,
    "झूठ": -2, "धोखा": -3, "बर्बाद": -3, "नुकसान": -2, "मना": -1,
    "नहीं": -1, "मत": -1, "कभी नहीं": -2,
}


# ─────────────────────────────────────────────
#  TRANSLITERATION  (Hinglish ↔ Devanagari basic map)
# ─────────────────────────────────────────────

HINGLISH_MAP = {
    "a": "अ", "aa": "आ", "i": "इ", "ii": "ई", "u": "उ", "uu": "ऊ",
    "e": "ए", "ai": "ऐ", "o": "ओ", "au": "औ",
    "k": "क", "kh": "ख", "g": "ग", "gh": "घ", "ng": "ङ",
    "ch": "च", "chh": "छ", "j": "ज", "jh": "झ",
    "t": "त", "th": "थ", "d": "द", "dh": "ध", "n": "न",
    "p": "प", "ph": "फ", "b": "ब", "bh": "भ", "m": "म",
    "y": "य", "r": "र", "l": "ल", "v": "व", "w": "व",
    "sh": "श", "s": "स", "h": "ह",
    "kr": "क्र", "pr": "प्र", "br": "ब्र", "tr": "त्र", "dr": "द्र",
}


# ─────────────────────────────────────────────
#  CORE FUNCTIONS
# ─────────────────────────────────────────────

def tokenize(text: str, language: str = "hindi") -> List[str]:
    """
    Tokenize Hindi/Indian language text into words.

    Args:
        text: Input text string
        language: Language code ('hindi', 'marathi', 'bengali', 'mixed')

    Returns:
        List of tokens (words)

    Example:
        >>> tokenize("नमस्ते दुनिया, कैसे हो?")
        ['नमस्ते', 'दुनिया', 'कैसे', 'हो']
    """
    if not text or not isinstance(text, str):
        return []

    # Remove punctuation but keep Devanagari, Bengali, Latin chars
    text = re.sub(r'[।॥,\.\!\?\;\:\"\'\(\)\[\]\{\}\/\\\-\_\+\=\*\&\^\%\$\#\@]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    tokens = [t for t in text.split(' ') if t]
    return tokens


def remove_stopwords(tokens: List[str], language: str = "hindi") -> List[str]:
    """
    Remove stopwords from a token list.

    Args:
        tokens: List of word tokens
        language: Language ('hindi', 'marathi', 'bengali')

    Returns:
        Filtered token list without stopwords

    Example:
        >>> remove_stopwords(['नमस्ते', 'और', 'दुनिया'])
        ['नमस्ते', 'दुनिया']
    """
    stopword_sets = {
        "hindi": HINDI_STOPWORDS,
        "marathi": MARATHI_STOPWORDS,
        "bengali": BENGALI_STOPWORDS,
    }
    stopwords = stopword_sets.get(language, HINDI_STOPWORDS)
    return [t for t in tokens if t not in stopwords]


def sentiment_score(text: str) -> Dict:
    """
    Analyze sentiment of Hindi text.

    Args:
        text: Hindi input text

    Returns:
        Dict with score, label, and matched words

    Example:
        >>> sentiment_score("यह फिल्म बहुत शानदार थी")
        {'score': 3, 'label': 'positive', 'matched': {'शानदार': 3}}
    """
    tokens = tokenize(text)
    score = 0
    matched = {}

    for token in tokens:
        if token in POSITIVE_WORDS:
            score += POSITIVE_WORDS[token]
            matched[token] = POSITIVE_WORDS[token]
        elif token in NEGATIVE_WORDS:
            score += NEGATIVE_WORDS[token]
            matched[token] = NEGATIVE_WORDS[token]

    if score > 1:
        label = "positive"
    elif score < -1:
        label = "negative"
    else:
        label = "neutral"

    return {"score": score, "label": label, "matched": matched}


def normalize(text: str) -> str:
    """
    Normalize Hindi/Devanagari text:
    - Remove extra whitespace
    - Normalize Unicode (NFC)
    - Remove zero-width characters
    - Fix common encoding issues

    Args:
        text: Raw input text

    Returns:
        Cleaned, normalized text

    Example:
        >>> normalize("नमस्‍ते   दुनिया  ")
        'नमस्ते दुनिया'
    """
    if not text:
        return ""

    # Unicode normalize
    text = unicodedata.normalize("NFC", text)

    # Remove zero-width chars
    text = re.sub(r'[\u200b\u200c\u200d\ufeff]', '', text)

    # Fix multiple spaces and newlines
    text = re.sub(r'\s+', ' ', text).strip()

    # Remove repeated punctuation
    text = re.sub(r'([।!?])\1+', r'\1', text)

    return text


def detect_language(text: str) -> str:
    """
    Detect if text is Hindi (Devanagari), Bengali, or Latin script.

    Args:
        text: Input text

    Returns:
        Language string: 'hindi', 'marathi_or_hindi', 'bengali', 'latin', 'mixed', 'unknown'

    Example:
        >>> detect_language("नमस्ते दुनिया")
        'hindi_devanagari'
    """
    if not text:
        return "unknown"

    devanagari = len(re.findall(r'[\u0900-\u097F]', text))
    bengali = len(re.findall(r'[\u0980-\u09FF]', text))
    latin = len(re.findall(r'[a-zA-Z]', text))
    total = len(text.replace(' ', ''))

    if total == 0:
        return "unknown"

    scores = {
        "hindi_devanagari": devanagari / total,
        "bengali": bengali / total,
        "latin": latin / total,
    }

    dominant = max(scores, key=scores.get)

    if devanagari > 0 and latin > 0:
        return "mixed_hinglish"
    elif scores[dominant] > 0.5:
        return dominant
    else:
        return "mixed"


def word_frequency(text: str, language: str = "hindi", include_stopwords: bool = False) -> Dict[str, int]:
    """
    Get word frequency distribution from text.

    Args:
        text: Input text
        language: Language for stopword removal
        include_stopwords: Whether to include stopwords in count

    Returns:
        Dict mapping word -> frequency, sorted by frequency

    Example:
        >>> word_frequency("राम राम सीता राम")
        {'राम': 3, 'सीता': 1}
    """
    tokens = tokenize(text, language)
    if not include_stopwords:
        tokens = remove_stopwords(tokens, language)

    freq: Dict[str, int] = {}
    for token in tokens:
        freq[token] = freq.get(token, 0) + 1

    return dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))


def extract_keywords(text: str, language: str = "hindi", top_n: int = 5) -> List[Tuple[str, int]]:
    """
    Extract top N keywords from text based on frequency.

    Args:
        text: Input text
        language: Language
        top_n: Number of top keywords to return

    Returns:
        List of (word, frequency) tuples

    Example:
        >>> extract_keywords("पानी पानी पानी आग आग पृथ्वी", top_n=2)
        [('पानी', 3), ('आग', 2)]
    """
    freq = word_frequency(text, language)
    return list(freq.items())[:top_n]


def split_sentences(text: str) -> List[str]:
    """
    Split Hindi text into sentences using Devanagari punctuation.

    Args:
        text: Full paragraph or document

    Returns:
        List of sentences

    Example:
        >>> split_sentences("राम गया। सीता आई। लक्ष्मण रहा।")
        ['राम गया।', 'सीता आई।', 'लक्ष्मण रहा।']
    """
    # Split on Devanagari danda (।), double danda (॥), or regular . ! ?
    sentences = re.split(r'(?<=[।॥\.\!\?])\s+', text.strip())
    return [s.strip() for s in sentences if s.strip()]


def transliterate_to_devanagari(text: str) -> str:
    """
    Basic Hinglish (Roman) to Devanagari transliteration.

    Args:
        text: Roman script Hindi (Hinglish) text

    Returns:
        Approximate Devanagari representation

    Example:
        >>> transliterate_to_devanagari("namaste")
        'नमस्ते'  # approximate
    """
    text = text.lower()
    result = ""
    i = 0
    while i < len(text):
        matched = False
        # Try 3-char matches first, then 2, then 1
        for length in [3, 2, 1]:
            chunk = text[i:i+length]
            if chunk in HINGLISH_MAP:
                result += HINGLISH_MAP[chunk]
                i += length
                matched = True
                break
        if not matched:
            result += text[i]
            i += 1
    return result


def text_summary(text: str, language: str = "hindi") -> Dict:
    """
    Generate a summary report of the text.

    Args:
        text: Input text
        language: Language

    Returns:
        Dict with word count, sentence count, top keywords, sentiment, language

    Example:
        >>> text_summary("यह एक अच्छा दिन है। मुझे खुशी है।")
        {'word_count': 7, 'sentence_count': 2, ...}
    """
    normalized = normalize(text)
    tokens = tokenize(normalized, language)
    sentences = split_sentences(normalized)
    keywords = extract_keywords(normalized, language, top_n=5)
    sentiment = sentiment_score(normalized)
    lang = detect_language(text)

    return {
        "word_count": len(tokens),
        "sentence_count": len(sentences),
        "unique_words": len(set(tokens)),
        "top_keywords": keywords,
        "sentiment": sentiment,
        "detected_language": lang,
        "avg_words_per_sentence": round(len(tokens) / max(len(sentences), 1), 2),
    }
