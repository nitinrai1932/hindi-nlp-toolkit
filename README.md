# 🇮🇳 Hindi NLP Toolkit

> Zero-dependency Natural Language Processing for Hindi, Marathi, and Bengali — built for Indian developers.

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue?logo=python)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Languages](https://img.shields.io/badge/Languages-Hindi%20%7C%20Marathi%20%7C%20Bengali-orange)](README.md)

---

## 🤔 Why This Exists

Most NLP libraries are built for English. When Indian developers want to process Hindi, Marathi, or Bengali text, they either:

- Use heavy ML models (spaCy, transformers) that need GPUs and gigabytes of data
- Find libraries that are abandoned or poorly documented
- Write their own regex and stopword lists from scratch

**Hindi NLP Toolkit** fills that gap — a lightweight, pure-Python library with zero external dependencies that just works.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔤 **Tokenization** | Split Devanagari / Bengali text into words, handles punctuation correctly |
| 🚫 **Stopword Removal** | Curated stopword lists for Hindi, Marathi, Bengali |
| 💬 **Sentiment Analysis** | Positive / Negative / Neutral scoring for Hindi text |
| 🔍 **Language Detection** | Detect Devanagari, Bengali, Latin, Hinglish (mixed) script |
| 📊 **Word Frequency** | Get word distribution from any text |
| 🗝️ **Keyword Extraction** | Extract top N meaningful keywords |
| ✂️ **Sentence Splitting** | Split text on Devanagari danda (।) and standard punctuation |
| 🧹 **Normalization** | Fix zero-width chars, repeated punctuation, Unicode issues |
| 🔠 **Transliteration** | Basic Hinglish (Roman) → Devanagari conversion |
| 📋 **Text Summary** | One-call full analysis report |

---

## 🚀 Installation

```bash
# Clone the repo
git clone https://github.com/nitinrai1932/hindi-nlp-toolkit.git
cd hindi-nlp-toolkit

# No dependencies needed! Just import and use.
# Or install as package:
pip install -e .
```

---

## 📖 Quick Start

```python
from src.hindi_nlp import *

# Tokenize
tokens = tokenize("नमस्ते दुनिया, कैसे हो?")
# → ['नमस्ते', 'दुनिया', 'कैसे', 'हो']

# Remove stopwords
clean = remove_stopwords(tokens)
# → ['नमस्ते', 'दुनिया']

# Sentiment Analysis
result = sentiment_score("यह फिल्म बहुत शानदार थी!")
# → {'score': 3, 'label': 'positive', 'matched': {'शानदार': 3}}

# Detect Language
lang = detect_language("नमस्ते दुनिया")
# → 'hindi_devanagari'

# Full Text Summary
summary = text_summary("भारत एक महान देश है। यहाँ अनेक भाषाएँ बोली जाती हैं।")
# → {word_count, sentence_count, top_keywords, sentiment, ...}
```

---

## 📚 Full API Reference

### `tokenize(text, language="hindi") → List[str]`
Split text into word tokens. Handles Devanagari punctuation (।॥) correctly.

```python
tokenize("राम, श्याम और गीता गए।")
# → ['राम', 'श्याम', 'और', 'गीता', 'गए']
```

### `remove_stopwords(tokens, language="hindi") → List[str]`
Remove common function words. Supports `hindi`, `marathi`, `bengali`.

```python
remove_stopwords(['नमस्ते', 'और', 'दुनिया'])
# → ['नमस्ते', 'दुनिया']
```

### `sentiment_score(text) → Dict`
Analyze Hindi text sentiment.

```python
sentiment_score("यह बहुत बुरा अनुभव था")
# → {'score': -2, 'label': 'negative', 'matched': {'बुरा': -2}}
```

### `normalize(text) → str`
Clean and standardize text — removes zero-width characters, fixes Unicode, collapses whitespace.

### `detect_language(text) → str`
Returns `hindi_devanagari`, `bengali`, `latin`, `mixed_hinglish`, or `mixed`.

### `word_frequency(text, language, include_stopwords) → Dict[str, int]`
Get word counts, sorted by frequency.

### `extract_keywords(text, language, top_n) → List[Tuple[str, int]]`
Get the top N most frequent meaningful words.

### `split_sentences(text) → List[str]`
Split on `।`, `॥`, `.`, `!`, `?`.

### `transliterate_to_devanagari(text) → str`
Basic Hinglish → Devanagari (approximate phonetic mapping).

### `text_summary(text, language) → Dict`
One call — returns word count, sentence count, unique words, top keywords, sentiment, detected language, avg words per sentence.

---

## 🧪 Running Tests

```bash
cd hindi-nlp-toolkit
python tests/test_hindi_nlp.py
```

Expected output:
```
  ✅ test_tokenize_basic
  ✅ test_tokenize_with_punctuation
  ✅ test_sentiment_positive
  ... (18 tests)
18 passed, 0 failed
```

---

## 💡 Examples

Run the full example suite:

```bash
python examples/basic_usage.py
```

---

## 🌍 Supported Languages

| Language | Stopwords | Tokenization | Sentiment |
|---|---|---|---|
| Hindi (हिंदी) | ✅ | ✅ | ✅ |
| Marathi (मराठी) | ✅ | ✅ | 🔄 Coming soon |
| Bengali (বাংলা) | ✅ | ✅ | 🔄 Coming soon |
| Hinglish (mixed) | ✅ | ✅ | ✅ |

---

## 🤝 Contributing

Contributions are welcome! Especially:

- More stopwords for regional languages (Gujarati, Punjabi, Tamil, Telugu)
- Expanded sentiment lexicon
- Better transliteration coverage
- Named Entity Recognition for Indian names/places

```bash
# Fork the repo, then:
git checkout -b feature/your-feature
# Make changes
git commit -m "Add: your feature description"
git push origin feature/your-feature
# Open a Pull Request
```

---

## 📄 License

MIT License — free to use in personal and commercial projects.

---

## 🙏 Acknowledgements

Built with ❤️ for the Indian developer community. India has 1.4 billion people and 22 official languages — they deserve good NLP tools too.

---

*Made by [Nitin Rai](https://github.com/nitinrai1932) — Software Engineer & AI Builder*
