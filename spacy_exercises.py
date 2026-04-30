from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import spacy
from sklearn.metrics.pairwise import cosine_distances


ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "outputs"
NEWS_FILE = ROOT / "news_amazon.txt"


def load_model(name: str):
    try:
        return spacy.load(name)
    except OSError as exc:
        raise SystemExit(
            f"Unable to load model '{name}'. Install it with "
            f"`python -m spacy download {name}`."
        ) from exc


def exercise_1() -> None:
    print("\n=== Exercise 1: Embedding 1 ===")
    nlp = load_model("en_core_web_sm")
    doc = nlp("car")
    vector = doc[0].vector

    print("Embedding shape for 'car':", vector.shape)
    first_20_sum = float(vector[:20].sum())
    print("Sum of first 20 values:", first_20_sum)
    print("As integer ratio:", first_20_sum.as_integer_ratio())


def exercise_2() -> None:
    print("\n=== Exercise 2: Tokenization ===")
    nlp = load_model("en_core_web_sm")
    text = "Tokenize this sentence. And this one too."
    doc = nlp(text)
    print([token.text for token in doc])


def exercise_3() -> None:
    print("\n=== Exercise 3: Embeddings 2 ===")
    nlp = load_model("en_core_web_md")
    # Note: using version 3.7.1 (compatible with Python 3.12)
    text = "laptop computer coffee tea water liquid dog cat kitty"
    doc = nlp(text)
    tokens = [token for token in doc if not token.is_space]
    words = [token.text for token in tokens]
    vectors = [token.vector for token in tokens]

    distance_matrix = cosine_distances(vectors)
    df = pd.DataFrame(distance_matrix, index=words, columns=words)
    print(df.round(4))

    OUTPUT_DIR.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 6))
    image = ax.imshow(df.values, cmap="viridis")
    ax.set_xticks(range(len(words)))
    ax.set_yticks(range(len(words)))
    ax.set_xticklabels(words, rotation=45, ha="right")
    ax.set_yticklabels(words)
    ax.set_title("Pairwise Cosine Distances")
    fig.colorbar(image, ax=ax)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "exercise_3_heatmap.png", dpi=150)
    plt.close(fig)
    print(f"Heatmap saved to: {OUTPUT_DIR / 'exercise_3_heatmap.png'}")


def exercise_4() -> None:
    print("\n=== Exercise 4: Sentences' similarity ===")
    nlp = load_model("en_core_web_sm")

    sentence_1 = "I want to buy shoes"
    sentence_2 = "I would love to purchase running shoes"
    sentence_3 = "I am in my room"

    doc_1 = nlp(sentence_1)
    doc_2 = nlp(sentence_2)
    doc_3 = nlp(sentence_3)

    print(f"similarity(s1, s2): {doc_1.similarity(doc_2):.4f}")
    print(f"similarity(s1, s3): {doc_1.similarity(doc_3):.4f}")
    print(f"similarity(s2, s3): {doc_2.similarity(doc_3):.4f}")


def exercise_5() -> None:
    print("\n=== Exercise 5: NER ===")
    nlp = load_model("en_core_web_sm")
    text = (
        "Apple Inc. is an American multinational technology company headquartered "
        "in Cupertino, California, that designs, develops, and sells consumer "
        "electronics, computer software, and online services. It is considered one "
        "of the Big Five companies in the U.S. information technology industry, "
        "along with Amazon, Google, Microsoft, and Facebook. Apple was founded by "
        "Steve Jobs, Steve Wozniak, and Ronald Wayne in April 1976 to develop and "
        "sell Wozniak's Apple I personal computer, though Wayne sold his share back "
        "within 12 days. It was incorporated as Apple Computer, Inc., in January "
        "1977, and sales of its computers, including the Apple I and Apple II, "
        "grew quickly."
    )

    doc = nlp(text)
    print("Entities in Apple text:")
    for ent in doc.ents:
        print(f"{ent.text} -> {ent.label_}")

    ambiguous_text = (
        "Paul eats an apple while watching a movie on his Apple device."
    )
    ambiguous_doc = nlp(ambiguous_text)
    print("\nEntities in ambiguous sentence:")
    for ent in ambiguous_doc.ents:
        print(
            f"{ent.text} | start_char={ent.start_char} | "
            f"end_char={ent.end_char} | label={ent.label_}"
        )


def exercise_6() -> None:
    print("\n=== Exercise 6: Part-of-speech tags ===")
    nlp = load_model("en_core_web_sm")

    if not NEWS_FILE.exists():
        print(
            "Skipping file-based output because 'news_amazon.txt' was not found in "
            f"{ROOT}."
        )
        return

    text = NEWS_FILE.read_text(encoding="utf-8")
    doc = nlp(text)

    matches = []
    for sent in doc.sents:
        for token in sent:
            if token.text == "Bezos" and token.tag_ == "NNP":
                matches.append(sent.text.strip())
                break

    if matches:
        print("Sentences mentioning Bezos as NNP:")
        for sentence in matches:
            print(sentence)
    else:
        print("No sentence found where 'Bezos' appears with tag NNP.")


def main() -> None:
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()


if __name__ == "__main__":
    main()
