"""
Part 2 - Frequency analysis experiment
Fill CORRECT_KEY using the key you discover manually in Part 1.
The automatic breaker maps the most frequent ciphertext letter to E,
the second most frequent to T, and so on.
"""

from pathlib import Path
from collections import Counter
import string
import csv
import matplotlib.pyplot as plt

CIPHER_FILE = Path(__file__).with_name("ciphertext.txt")
cipher_text = CIPHER_FILE.read_text(encoding="utf-8").upper()

# Cipher letter -> plaintext letter.
# Copy your completed manual key from Part 1 into this dictionary.
CORRECT_KEY = {
}

ENGLISH_ORDER = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
LENGTHS = [100, 250, 500, 1000, 2000]

def frequency_breaker(text):
    counts = Counter(c for c in text if c in string.ascii_uppercase)
    ordered = [letter for letter, _ in counts.most_common()]
    return {cipher_letter: ENGLISH_ORDER[i]
            for i, cipher_letter in enumerate(ordered[:len(ENGLISH_ORDER)])}

def evaluate(sample, guessed_key, correct_key):
    # Evaluate distinct ciphertext letters present in this sample.
    letters = set(c for c in sample if c in string.ascii_uppercase)
    correct = sum(
        guessed_key.get(letter) == correct_key.get(letter)
        for letter in letters
        if letter in correct_key
    )
    total = sum(letter in correct_key for letter in letters)
    return correct, total

def main():
    rows = []
    for length in LENGTHS:
        sample = cipher_text[:length]
        guessed = frequency_breaker(sample)
        correct, total = evaluate(sample, guessed, CORRECT_KEY)
        accuracy = 100 * correct / total if total else 0.0
        rows.append((length, correct, total, accuracy))
        print(f"{length:>4} chars: {correct}/{total} correct ({accuracy:.1f}%)")

    results_file = Path(__file__).with_name("part2_results.csv")
    with open(results_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Characters", "Correct mappings", "Evaluated letters", "Accuracy (%)"])
        writer.writerows(rows)

    plt.figure(figsize=(8, 5))
    plt.plot([r[0] for r in rows], [r[3] for r in rows], marker="o")
    plt.title("Frequency Analysis Accuracy")
    plt.xlabel("Ciphertext length (characters)")
    plt.ylabel("Correct mappings (%)")
    plt.xticks(LENGTHS)
    plt.ylim(0, 100)
    plt.grid(True)
    plt.tight_layout()
    graph_file = Path(__file__).with_name("part2_frequency_graph.png")
    plt.savefig(graph_file, dpi=160)
    plt.close()

if __name__ == "__main__":
    if not CORRECT_KEY:
        raise SystemExit("Complete CORRECT_KEY with your manually discovered key before running.")
    main()
