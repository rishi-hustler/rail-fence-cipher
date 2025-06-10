# BY RISHI HUSTLER

def encrypt_rail_fence(text, rails):
    """
    Encrypt text using Rail Fence Cipher
    """
    if rails <= 1:
        return text

    fence = [['\n' for _ in range(len(text))] for _ in range(rails)]
    row, direction = 0, 1

    for col, char in enumerate(text):
        fence[row][col] = char

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    ciphertext = ""
    for r in range(rails):
        for c in range(len(text)):
            if fence[r][c] != '\n':
                ciphertext += fence[r][c]

    return ciphertext


def decrypt_rail_fence(ciphertext, rails):
    """
    Decrypt text using Rail Fence Cipher
    """
    if rails <= 1:
        return ciphertext

    fence = [['\n' for _ in range(len(ciphertext))] for _ in range(rails)]

    row, direction = 0, 1
    for col in range(len(ciphertext)):
        fence[row][col] = '*'

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    index = 0
    for r in range(rails):
        for c in range(len(ciphertext)):
            if fence[r][c] == '*' and index < len(ciphertext):
                fence[r][c] = ciphertext[index]
                index += 1

    plaintext = ""
    row, direction = 0, 1
    for col in range(len(ciphertext)):
        plaintext += fence[row][col]

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    return plaintext


def display_menu():
    print("\n================ RAIL FENCE CIPHER =================")
    print("1. Encrypt text")
    print("2. Decrypt text")
    print("3. Exit")
    print("====================================================")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            plaintext = input("\nEnter plaintext: ")

            try:
                rails = int(input("Enter number of rails: "))
                if rails < 2:
                    raise ValueError
            except ValueError:
                print("Number of rails must be an integer greater than 1.")
                continue

            encrypted_text = encrypt_rail_fence(plaintext, rails)
            print("Encrypted text:", encrypted_text)

        elif choice == "2":
            ciphertext = input("\nEnter ciphertext: ")

            try:
                rails = int(input("Enter number of rails: "))
                if rails < 2:
                    raise ValueError
            except ValueError:
                print("Number of rails must be an integer greater than 1.")
                continue

            decrypted_text = decrypt_rail_fence(ciphertext, rails)
            print("Decrypted text:", decrypted_text)

        elif choice == "3":
            print("\nExiting Rail Fence Cipher program.")
            break

        else:
            print("Invalid choice. Please select between 1-3.")


if __name__ == "__main__":
    main()
