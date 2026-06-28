from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="hindi-nlp-toolkit",
    version="1.0.0",
    author="Nitin Rai",
    author_email="nitinrai1932@github.com",
    description="Zero-dependency NLP toolkit for Hindi, Marathi, and Bengali",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/nitinrai1932/hindi-nlp-toolkit",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Natural Language :: Hindi",
        "Topic :: Text Processing :: Linguistic",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
    ],
    python_requires=">=3.7",
    keywords=[
        "hindi", "nlp", "natural language processing", "devanagari",
        "marathi", "bengali", "indian languages", "sentiment analysis",
        "tokenization", "text processing", "hinglish"
    ],
)
