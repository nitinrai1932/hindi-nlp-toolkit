"""
Tests for Hindi NLP Toolkit
Run: python -m pytest tests/
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from hindi_nlp import (
    tokenize, remove_stopwords, sentiment_score,
    normalize, detect_language, word_frequency,
    extract_keywords, split_sentences, text_summary
)


def test_tokenize_basic():
    tokens = tokenize("नमस्ते दुनिया")
    assert "नमस्ते" in tokens
    assert "दुनिया" in tokens

def test_tokenize_with_punctuation():
    tokens = tokenize("राम, श्याम और गीता।")
    assert "।" not in tokens
    assert "," not in tokens

def test_tokenize_empty():
    assert tokenize("") == []
    assert tokenize(None) == []

def test_remove_stopwords():
    tokens = ["नमस्ते", "और", "दुनिया", "का", "नाम"]
    result = remove_stopwords(tokens)
    assert "और" not in result
    assert "का" not in result
    assert "नमस्ते" in result

def test_sentiment_positive():
    result = sentiment_score("यह फिल्म बहुत शानदार थी, जबरदस्त थी")
    assert result["label"] == "positive"
    assert result["score"] > 0

def test_sentiment_negative():
    result = sentiment_score("यह बहुत बुरा और खराब था")
    assert result["label"] == "negative"
    assert result["score"] < 0

def test_sentiment_neutral():
    result = sentiment_score("राम घर गया")
    assert result["label"] == "neutral"

def test_normalize_whitespace():
    result = normalize("नमस्ते   दुनिया  ")
    assert result == "नमस्ते दुनिया"

def test_normalize_repeated_danda():
    result = normalize("नमस्ते।।।")
    assert result == "नमस्ते।"

def test_detect_language_hindi():
    result = detect_language("नमस्ते दुनिया")
    assert result == "hindi_devanagari"

def test_detect_language_latin():
    result = detect_language("hello world")
    assert result == "latin"

def test_detect_language_mixed():
    result = detect_language("hello नमस्ते world")
    assert "mixed" in result

def test_word_frequency():
    freq = word_frequency("राम राम राम सीता सीता")
    assert freq["राम"] == 3
    assert freq["सीता"] == 2

def test_extract_keywords():
    keywords = extract_keywords("पानी पानी आग आग आग", top_n=2)
    words = [k[0] for k in keywords]
    assert "आग" in words

def test_split_sentences():
    sentences = split_sentences("राम गया। सीता आई। लक्ष्मण रहा।")
    assert len(sentences) == 3

def test_text_summary():
    summary = text_summary("यह एक अच्छा दिन है। मुझे खुशी है।")
    assert "word_count" in summary
    assert "sentiment" in summary
    assert "top_keywords" in summary
    assert summary["sentence_count"] == 2

def test_marathi_stopwords():
    tokens = ["नमस्कार", "आणि", "जग"]
    result = remove_stopwords(tokens, language="marathi")
    assert "आणि" not in result
    assert "नमस्कार" in result

def test_bengali_stopwords():
    tokens = ["নমস্কার", "এবং", "পৃথিবী"]
    result = remove_stopwords(tokens, language="bengali")
    assert "এবং" not in result


if __name__ == "__main__":
    tests = [
        test_tokenize_basic, test_tokenize_with_punctuation, test_tokenize_empty,
        test_remove_stopwords, test_sentiment_positive, test_sentiment_negative,
        test_sentiment_neutral, test_normalize_whitespace, test_normalize_repeated_danda,
        test_detect_language_hindi, test_detect_language_latin, test_detect_language_mixed,
        test_word_frequency, test_extract_keywords, test_split_sentences,
        test_text_summary, test_marathi_stopwords, test_bengali_stopwords,
    ]
    passed = 0
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✅ {test.__name__}")
            passed += 1
        except Exception as e:
            print(f"  ❌ {test.__name__}: {e}")
            failed += 1
    print(f"\n{passed} passed, {failed} failed")
