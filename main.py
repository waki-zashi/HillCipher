from hill_core import (encrypt_hill, decrypt_hill,
                       encrypt_recurrent_hill, decrypt_recurrent_hill,
                       generate_key_matrix, is_invertable_matrix)

Matrix = list[list[int]]
Vector = list[int]


def print_matrix(matrix) -> None:
    for row in matrix:
        print(row)


def input_matrix(name) -> Matrix:
    print(f"Enter matrix {name} 3x3")
    matrix = []

    for i in range(3):
        row = list(map(int, input(f"String {i + 1}: ").split()))

        if len(row) != 3:
            raise ValueError("Must be 3 nums")

        matrix.append(row)

    if not is_invertable_matrix(matrix):
        raise ValueError("Matrix is not invertable")

    return matrix


def get_key_matrix(name="K") -> Matrix:
    choice = input(f"Enter matrix {name} manually or generate? (1 - manually, 2 - generate): ")

    if choice == "1":
        return input_matrix(name)

    if choice == "2":
        matrix = generate_key_matrix()
        print(f"Matrix {name} generated:")
        print_matrix(matrix)

        return matrix

    raise ValueError("Incorrect input")


def hill_encrypt_mode() -> None:
    text = input("Enter open text: ")
    key = get_key_matrix("K")
    result = encrypt_hill(text, key)

    print("Сiphertext: ")
    print(result)


def hill_decrypt_mode() -> None:
    text = input("Enter ciphertext: ")
    key = get_key_matrix("K")
    result = decrypt_hill(text, key)

    print("Decrypted text: ")
    print(result)


def recurrent_encrypt_mode() -> None:
    text = input("Enter open text: ")

    k1 = get_key_matrix("K1")
    k2 = get_key_matrix("K2")

    result = encrypt_recurrent_hill(text, k1, k2)

    print("Ciphertext: ")
    print(result)


def recurrent_decrypt_mode() -> None:
    text = input("Enter ciphertext: ")

    k1 = get_key_matrix("K1")
    k2 = get_key_matrix("K2")

    result = decrypt_recurrent_hill(text, k1, k2)

    print("Decrypted text: ")
    print(result)


def demo_mode() -> None:
    text = "ПРИВЕТМИР"

    key = [[6, 24, 1],
        [13, 16, 10],
        [20, 17, 15]]

    k1 = [[6, 24, 1],
        [13, 16, 10],
        [20, 17, 15]]

    k2 = [[5, 2, 1],
        [1, 7, 3],
        [2, 4, 19]]

    print("Open text: ")
    print(text)

    print("Key K for Hill cipher: ")
    print_matrix(key)

    hill_ciphertext = encrypt_hill(text, key)
    hill_decrypted = decrypt_hill(hill_ciphertext, key)

    print("\nHill cipher:")
    print("Ciphertext:", hill_ciphertext)
    print("Decrypted text:", hill_decrypted)

    print("\nKey K1 for recurrent Hill cipher:")
    print_matrix(k1)
    print("\nKey K2 for recurrent Hill cipher:")
    print_matrix(k2)

    recurrent_ciphertext = encrypt_recurrent_hill(text, k1, k2)
    recurrent_decrypted = decrypt_recurrent_hill(recurrent_ciphertext, k1, k2)

    print("\nRecurrent Hill cipher:")
    print("Ciphertext:", recurrent_ciphertext)
    print("Decrypted text:", recurrent_decrypted)


def main():
    while True:
        print()
        print("1. Hill cipher: encrypt")
        print("2. Hill cipher: decrypt")
        print("3. Recurrent Hill cipher: encrypt")
        print("4. Recurrent Hill cipher: decrypt")
        print("5. Demo for report")
        print("6. Exit")

        choice = input("Enter mode: ")

        try:
            if choice == "1":
                hill_encrypt_mode()
            elif choice == "2":
                hill_decrypt_mode()
            elif choice == "3":
                recurrent_encrypt_mode()
            elif choice == "4":
                recurrent_decrypt_mode()
            elif choice == "5":
                demo_mode()
            elif choice == "6":
                break
            else:
                print("Incorrect mode")
        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()

