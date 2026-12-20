
from collections import Counter
import string

# הטקסט המוצפן
cipher = """PASTE YOUR CIPHERTEXT HERE"""

# סדר האותיות באנגלית לפי תדירות הופעתן.
# E היא הנפוצה ביותר, אחריה T, אחריה A וכן הלאה.
english_frequency = "ETAOINSHRDLCUMWFGYPBVKJXQZ"


def frequency_breaker(cipher):

    # שלב 1:
    # סופרים כמה פעמים כל אות באנגלית מופיעה בצופן.
    # מתעלמים מרווחים, מספרים וסימני פיסוק.
    letters = [
        char for char in cipher.upper()
        if char in string.ascii_uppercase
    ]

    counts = Counter(letters)

    # שלב 2:
    # ממיינים את האותיות המוצפנות מהנפוצה ביותר
    # ועד הנדירה ביותר.
    #
    # במקרה של שוויון בתדירות, משתמשים בסדר אלפביתי
    # כדי שהתוצאה תהיה עקבית.
    sorted_cipher = sorted(
        counts,
        key=lambda letter: (-counts[letter], letter)
    )

    # שלב 3:
    # משייכים לכל אות מוצפנת אות אנגלית
    # שנמצאת באותו מיקום בדירוג התדירויות.
    #
    # לדוגמה:
    # האות המוצפנת הנפוצה ביותר מקבלת E.
    # האות השנייה מקבלת T.
    # האות השלישית מקבלת A.
    mapping = {}

    for i, letter in enumerate(sorted_cipher):
        mapping[letter] = english_frequency[i]

    # שלב 4:
    # יוצרים טבלת החלפה ומפענחים את הטקסט.
    translation = str.maketrans(mapping)

    decoded = cipher.upper().translate(translation)

    return decoded, mapping, counts


# שלב 5:
# מריצים את השובר.
decoded, key, counts = frequency_breaker(cipher)

print("----- תדירות האותיות -----")

for letter, count in counts.most_common():
    print(f"{letter}: {count}")

print("\n----- מפתח ההחלפה שנמצא -----")

for encrypted, original in key.items():
    print(f"{encrypted} -> {original}")

print("\n----- הטקסט המפוענח -----")

print(decoded)
