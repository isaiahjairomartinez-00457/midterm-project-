def atbash_encrypt(text):
    result = ""
    for c in text.upper():
        if c.isalpha():
            result += chr(65 + (25 - (ord(c) - 65)))
        else:
            result += c
    return result

def caesar_encrypt(text, shift=3):
    result = ""
    for c in text:
        if c.isalpha():
            base = 65 if c.isupper() else 97
            result += chr((ord(c) - base + shift) % 26 + base)
        else:
            result += c
    return result

def vigenere_encrypt(text, key="ZODIAC"):
    result = ""
    key = key.upper()
    k = 0
    for c in text.upper():
        if c.isalpha():
            shift = ord(key[k % len(key)]) - 65
            result += chr((ord(c) - 65 + shift) % 26 + 65)
            k += 1
        else:
            result += c
    return result
