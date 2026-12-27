import csv
import os

from sacrebleu import corpus_bleu, sentence_bleu


def find_csv():
    """Look for sample_translations.csv next to this script, or in ../data/."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "sample_translations.csv"),
        os.path.join(here, "..", "data", "sample_translations.csv"),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("sample_translations.csv not found next to this script or in ../data/")


def main():
    references = []   # trusted human French translations
    hypotheses = []   # machine-generated French translations we want to score
    ids = []

    # Read the CSV (utf-8 so French accents are read correctly).
    with open(find_csv(), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            ids.append(row["id"])
            references.append(row["reference_french_translation"])
            hypotheses.append(row["machine_generated_translation"])

    # Corpus BLEU: one overall score for the whole dataset (0-100, higher = closer to references).
    # sacreBLEU expects a LIST of reference sets, so we wrap our references in another list.
    overall = corpus_bleu(hypotheses, [references])
    print(f"Sentences evaluated: {len(hypotheses)}")
    print(f"Overall BLEU: {overall.score:.1f}")
    print(overall)  # shows n-gram precisions, brevity penalty, and lengths

    # Sentence-level BLEU: one score per sentence, to spot the lowest ones.
    scores = [(i, sentence_bleu(h, [r]).score) for i, h, r in zip(ids, hypotheses, references)]
    print("\nLowest 5 sentences (candidates for human review):")
    for sid, score in sorted(scores, key=lambda x: x[1])[:5]:
        print(f"  id {sid}: BLEU {score:.1f}")
    print("\nNote: a low BLEU does not always mean a bad translation; check the sentence manually.")


if __name__ == "__main__":
    main()
