def caesar_encrypt(text, shift):
    result = ""

    for char in text:

        if char.isalpha():

            base = ord('A') if char.isupper() else ord('a')

            encrypted = chr((ord(char) - base + shift) % 26 + base)

            result += encrypted

        else:
            result += char

    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


plaintext = input("Masukkan plaintext: ")
shift = int(input("Masukkan shift: "))

ciphertext = caesar_encrypt(plaintext, shift)

print("Ciphertext:", ciphertext)

decrypted = caesar_decrypt(ciphertext, shift)

print("Hasil decrypt:", decrypted)