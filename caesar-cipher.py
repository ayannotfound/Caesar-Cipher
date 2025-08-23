def encrypt(text, shift):
    result = []

    for character in text:
        if character.isalpha():
            base = ord('a') if character.islower() else ord('A')
            shifted = chr((ord(character) - base + shift) % 26 + base)
            result.append(shifted)
        else:
            result.append(character)

    return ''.join(result)

def decrypt(text, shift):
    return encrypt(text, -shift)

def main():
    choice = input("Type 'e' to encrypt or 'd' to decrypt: ").strip().lower()
    text = input("Enter text: ")
    shift = int(input("Enter shift key (0-25): "))

    if choice == 'e':
        result = encrypt(text, shift)
        print("Encrypted text:", result)
    elif choice == 'd':
        result = decrypt(text, shift)
        print("Decrypted text:", result)
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()