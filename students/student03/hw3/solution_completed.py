"""Homework 3 - Vigenere and Kasiski.

Copy this file to  students/studentXX/hw3/solution.py  and fill in the functions.
Keep the function names and parameters exactly as they are: the unit tests call them.
All texts are uppercase A-Z only, with no spaces.
"""
from pathlib import Path


def load_ciphertext(path=None):
    """Read hw3.txt and return the ciphertext as one string of letters. (Ready - do not change.)"""
    path = Path(path) if path else Path(__file__).with_name("hw3.txt")
    lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines()]
    return "".join(l for l in lines if l and not l.startswith("#"))


def encrypt(plaintext: str, key: str) -> str:
    """Vigenere encryption.  encrypt("ATTACKATDAWN", "LEMON") == "LXFOPVEFRNHR" """
    if not key:
        raise ValueError("key must not be empty")

    result = []
    for i, letter in enumerate(plaintext):
        plain_value = ord(letter) - ord("A")
        key_value = ord(key[i % len(key)]) - ord("A")
        cipher_value = (plain_value + key_value) % 26
        result.append(chr(cipher_value + ord("A")))

    return "".join(result)


def decrypt(ciphertext: str, key: str) -> str:
    """The inverse of encrypt."""
    if not key:
        raise ValueError("key must not be empty")

    result = []
    for i, letter in enumerate(ciphertext):
        cipher_value = ord(letter) - ord("A")
        key_value = ord(key[i % len(key)]) - ord("A")
        plain_value = (cipher_value - key_value) % 26
        result.append(chr(plain_value + ord("A")))

    return "".join(result)


def find_repeats(ciphertext: str, length: int = 3) -> dict[str, list[int]]:
    """Every sequence of `length` letters that appears at least twice.

    Returns {sequence: [all start positions, ascending, counted from 0]}.
    """
    if length <= 0:
        raise ValueError("length must be positive")

    positions = {}
    for i in range(len(ciphertext) - length + 1):
        sequence = ciphertext[i:i + length]
        positions.setdefault(sequence, []).append(i)

    return {
        sequence: indexes
        for sequence, indexes in positions.items()
        if len(indexes) >= 2
    }


def guess_key_length(ciphertext: str, max_length: int = 12) -> int:
    """The most likely key length between 2 and max_length.

    Careful: if the real length is 5, then 10 also divides all the distances.
    Return the shortest length that explains the text.
    """
    if max_length < 2:
        raise ValueError("max_length must be at least 2")
    if len(ciphertext) < 4:
        return 2

    # Kasiski examination: repeated sequences often occur at distances
    # that are multiples of the Vigenere key length.
    repeats = find_repeats(ciphertext, 3)
    kasiski_votes = {size: 0 for size in range(2, max_length + 1)}

    for indexes in repeats.values():
        for i in range(len(indexes) - 1):
            distance = indexes[i + 1] - indexes[i]
            for size in kasiski_votes:
                if distance % size == 0:
                    kasiski_votes[size] += 1

    # Index of coincidence: columns encrypted with the same key letter
    # behave like ordinary English and tend to have a higher IC.
    def average_column_ic(size):
        values = []
        for column_number in range(size):
            column = ciphertext[column_number::size]
            n = len(column)
            if n < 2:
                continue
            counts = [column.count(chr(ord("A") + j)) for j in range(26)]
            numerator = sum(count * (count - 1) for count in counts)
            values.append(numerator / (n * (n - 1)))
        return sum(values) / len(values) if values else 0.0

    max_votes = max(kasiski_votes.values(), default=0)
    scores = {}
    for size in range(2, max_length + 1):
        ic_score = average_column_ic(size)
        vote_score = kasiski_votes[size] / max_votes if max_votes else 0.0

        # A small length penalty favors the shortest plausible period,
        # since multiples of the real key length can also score well.
        scores[size] = ic_score + 0.01 * vote_score - 0.001 * (size - 2)

    return max(scores, key=scores.get)


def recover_key(ciphertext: str, key_length: int) -> str:
    """Given the key length, find the key by frequency analysis of each column."""
    if key_length <= 0:
        raise ValueError("key_length must be positive")

    # Approximate English letter frequencies, from A through Z.
    english_frequencies = [
        0.08167, 0.01492, 0.02782, 0.04253, 0.12702, 0.02228,
        0.02015, 0.06094, 0.06966, 0.00153, 0.00772, 0.04025,
        0.02406, 0.06749, 0.07507, 0.01929, 0.00095, 0.05987,
        0.06327, 0.09056, 0.02758, 0.00978, 0.02360, 0.00150,
        0.01974, 0.00074
    ]

    key = []
    for column_number in range(key_length):
        column = ciphertext[column_number::key_length]
        n = len(column)
        if n == 0:
            key.append("A")
            continue

        counts = [column.count(chr(ord("A") + j)) for j in range(26)]

        # Try every possible Caesar shift and choose the one whose
        # decrypted letter distribution best matches English.
        best_shift = 0
        best_score = float("inf")

        for shift in range(26):
            chi_squared = 0.0
            for letter_number in range(26):
                decrypted_count = counts[(letter_number + shift) % 26]
                expected_count = english_frequencies[letter_number] * n
                if expected_count > 0:
                    chi_squared += (
                        (decrypted_count - expected_count) ** 2
                        / expected_count
                    )

            if chi_squared < best_score:
                best_score = chi_squared
                best_shift = shift

        key.append(chr(best_shift + ord("A")))

    return "".join(key)


def break_cipher(ciphertext: str) -> tuple[str, str]:
    """Full attack with no hints. Returns (key, plaintext)."""
    key_length = guess_key_length(ciphertext)
    key = recover_key(ciphertext, key_length)
    plaintext = decrypt(ciphertext, key)
    return key, plaintext


if __name__ == "__main__":
    key, plaintext = break_cipher(load_ciphertext())
    print("key:", key)
    print(plaintext[:200])
