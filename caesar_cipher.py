# caesar_cipher.py
# Author: Pati Akshith
# SkillCraft Technology - Internship Task 1

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


# Main program
print("=== Caesar Cipher Encryption/Decryption ===")
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

encrypted_text = encrypt(message, shift)
decrypted_text = decrypt(encrypted_text, shift)

print(f"\nEncrypted Text: {encrypted_text}")
print(f"Decrypted Text: {decrypted_text}")
