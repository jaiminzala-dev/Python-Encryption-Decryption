# Python Encryption and Decryption

A simple Python command-line project that encrypts and decrypts text using
Fernet symmetric encryption from the `cryptography` package.

## Requirements

- Python 3
- `cryptography`

## Installation

Open a terminal in this project folder and run:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python encryption.py
```

Choose:
1. Encryption to encrypt plain text.
2. Decryption to decrypt text using the matching Fernet secret key.

## Important security notes

- Keep the secret key private. Anyone with the encrypted text and its key can decrypt it.
- This example generates a new key each time it starts. Save the key securely if you need to decrypt the ciphertext later.
- Do not commit real secret keys, passwords, or sensitive data to GitHub.
- `pip install cryptography` is a terminal command, not a line to put inside `encryption.py`.
