import os


def binary_encryption(text, filename, key="secret_key"):
    """
    Encrypts a string using a simple XOR cipher and writes the
    resulting bytes to a binary file.
    """
    print(f"Encrypting and writing to '{filename}'...")

    # Convert the key and text to bytes.
    key_bytes = key.encode("utf-8")
    text_bytes = text.encode("utf-8")

    # Perform a simple XOR encryption on each byte.
    encrypted_bytes = bytes(
        [text_bytes[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(text_bytes))]
    )

    print(f"Encrypted Data:")
    print(encrypted_bytes)

    # Writing to file
    with open(filename, "wb") as file:
        file.write(encrypted_bytes)

    print(f"Successfully wrote encrypted data to '{filename}'.")


def binary_decryption(filename, key="secret_key"):
    """
    Reads encrypted bytes from a binary file, decrypts them using a
    simple XOR cipher, and returns the original string.
    """
    print(f"Reading and decrypting '{filename}' file...")

    # Reading file
    with open(filename, "rb") as file:
        encrypted_bytes = file.read()

    # Decrypt the bytes using the same XOR cipher.
    key_bytes = key.encode("utf-8")
    decrypted_bytes = bytes(
        [
            encrypted_bytes[i] ^ key_bytes[i % len(key_bytes)]
            for i in range(len(encrypted_bytes))
        ]
    )

    # Decode the decrypted bytes back into a string.
    decrypted_text = decrypted_bytes.decode("utf-8")

    print("Successfully decrypted data!")

    return decrypted_text


if __name__ == "__main__":
    file_name = "message.txt"
    binary_file_name = "encrypted_message.bin"

    if not os.path.exists(file_name):
        print(f"'{file_name}' not found. Please enter a message.")
        user_input = input("Enter your message: ")

        with open(file_name, "w") as f:
            f.write(user_input)
        print(f"Created '{file_name}' with your message.")

    with open(file_name, "r") as f:
        secret_message = f.read()

    binary_encryption(secret_message, binary_file_name)

    decrypted_message = binary_decryption(binary_file_name)

    print("--- Verification ---")
    print(f"Original String:")
    print(secret_message)
    print(f"Decrypted String:")
    print(decrypted_message)
