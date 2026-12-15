

from pathlib import Path

CIPHER_FILE = Path(__file__).with_name("ciphertext.txt")
cipher_text = CIPHER_FILE.read_text(encoding="utf-8")
substitution = {
    "A": "", "B": "", "C": "", "D": "", "E": "",
    "F": "", "G": "", "H": "", "I": "", "J": "",
    "K": "", "L": "", "M": "", "N": "", "O": "",
    "P": "", "Q": "", "R": "", "S": "", "T": "",
    "U": "", "V": "", "W": "", "X": "", "Y": "",
    "Z": ""
}

def decode_manual(text, key):
    result = []
    for char in text:
        upper = char.upper()
        replacement = key.get(upper, "")
        if replacement:  # Replace only letters you have filled in
            result.append(replacement.lower() if char.islower()
                          else replacement.upper())
        else:
            result.append(char)
    return "".join(result)

if __name__ == "__main__":
    print("Fill in the plaintext letters on the right side of the dictionary.")
    print("Empty entries are left unchanged; no automatic solving is performed.")
    print(decode_manual(cipher_text, substitution))
