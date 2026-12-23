from cryptography.fernet import Fernet

# Generate Secret Key
key = Fernet.generate_key()
cipher = Fernet(key)

print("================================")
print("     ENCRYPTION & DECRYPTION")
print("================================")

print("\n1. Encryption (Plain Text to Encrypted Text)")
print("2. Decryption (Encrypted Text to Plain Text)")

choice = input("\nEnter your choice (1 or 2): ")

if choice == "1":

    # Plain Text Input
    plain_text = input("\nEnter your plain text: ")

    # Encryption
    encrypted = cipher.encrypt(plain_text.encode())

    print("\nEncrypted Text:", encrypted.decode())
    print("\nSecret Key:", key.decode())

elif choice == "2":

    # Secret Key Input
    secret_key = input("\nEnter your Secret Key: ")

    # Encrypted Text Input
    encrypted_text = input("\nEnter your Encrypted Text: ")

    try:
        # Decryption
        decrypt_cipher = Fernet(secret_key.encode())
        decrypted = decrypt_cipher.decrypt(encrypted_text.encode())

        print("\nOriginal Plain Text:", decrypted.decode())

    except Exception:
        print("\nError: Invalid Secret Key or Encrypted Text!")

else:
    print("\nInvalid Choice!")

print("\n================================")
