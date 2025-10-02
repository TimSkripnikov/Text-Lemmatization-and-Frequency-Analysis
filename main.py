import nltk
import spacy
import pymorphy3
from nltk.corpus import stopwords
from nltk.probability import FreqDist
import matplotlib.pyplot as plt
import os
import sys

# Download NLTK resources (first run only)
nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)

# Load spaCy English model
nlp_en = spacy.load("en_core_web_sm")
# Russian morphological analyzer
morph_ru = pymorphy3.MorphAnalyzer()


def lemmatization_ru(words: list[str]) -> list[str]:
    """Lemmatize Russian words using pymorphy3."""
    return [morph_ru.parse(word)[0].normal_form for word in words]


def lemmatization_en(words: list[str]) -> list[str]:
    """Lemmatize English words using spaCy."""
    doc = nlp_en(" ".join(words))
    return [token.lemma_ for token in doc]


def preprocess_text(text: str) -> list[str]:
    """
    Tokenize text, lowercase, remove non-alphabetic tokens and stopwords.
    Works for both Russian and English.
    """
    words = nltk.word_tokenize(text)
    words = [word.lower() for word in words if word.isalpha()]

    stop_words = set(stopwords.words("russian")).union(set(stopwords.words("english")))
    words = [word for word in words if word not in stop_words]

    return words


def lemmatize_mixed(words: list[str]) -> list[str]:
    """Detect language (Russian/English) and lemmatize separately."""
    ru_words = [w for w in words if any("а" <= ch <= "я" for ch in w)]
    en_words = [w for w in words if any("a" <= ch <= "z" for ch in w)]

    lemmatized_ru = lemmatization_ru(ru_words) if ru_words else []
    lemmatized_en = lemmatization_en(en_words) if en_words else []

    return lemmatized_ru + lemmatized_en


def analyze_text(text: str, output_path: str, top_n: int = 10):
    """
    Full pipeline: preprocessing → lemmatization → frequency analysis → bar plot.
    The resulting PNG plot will be saved to `output_path`.
    """
    words = preprocess_text(text)
    lemmas = lemmatize_mixed(words)

    fdist = FreqDist(lemmas)

    # Prepare plot
    top_words = [word for word, count in fdist.most_common(top_n)]
    counts = [count for word, count in fdist.most_common(top_n)]

    plt.figure(figsize=(12, 6))
    plt.bar(top_words, counts, color="skyblue", edgecolor="black")
    plt.xlabel("Lemmas", fontsize=12)
    plt.ylabel("Frequency", fontsize=12)
    plt.title(f"Top-{top_n} most frequent lemmas", fontsize=14)
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Save to PNG
    plt.savefig(output_path, dpi=300)
    plt.close()

    print(f"[INFO] Plot saved to: {output_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <input_file> [output_file]")
        sys.exit(1)

    input_path = sys.argv[1]

    if not os.path.exists(input_path):
        print(f"[ERROR] Input file not found: {input_path}")
        sys.exit(1)

    # Default output file
    output_path = sys.argv[2] if len(sys.argv) >= 3 else "results/frequency_plot.png"

    with open(input_path, "r", encoding="utf-8") as f:
        text = f.read()

    analyze_text(text, output_path, top_n=10)


if __name__ == "__main__":
    main()
