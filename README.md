

# RSA Digital Signature

A Python laboratory project implementing an RSA digital signature scheme using SHA-256.

The application supports RSA key pair generation, file signing with a private key, and digital signature verification with a public key.

## Technologies

- Python 3
- SHA-256 (`hashlib`)
- JSON
- Python Standard Library (`random`, `math`, `os`)

## Features

- RSA public and private key generation.
- Prime number generation and primality testing.
- Miller-free trial division primality test.
- Extended Euclidean Algorithm.
- Modular inverse calculation.
- SHA-256 message hashing.
- Digital signature creation using a private RSA key.
- Digital signature verification using a public RSA key.
- Saving and loading keys in JSON format.
- Saving digital signatures to text files.
- File integrity verification.
- Console-based menu for interacting with the application.

## Project Structure

```text
rsa-digital-signature/
├── primality.py
├── rsa_keys.py
├── signature_core.py
├── file_io.py
├── main.py
└── README.md
```

## Main Modules

### `primality.py`

Contains mathematical functions used in RSA key generation:

- `gcd()` — calculates the greatest common divisor.
- `extended_gcd()` — implements the Extended Euclidean Algorithm.
- `modinv()` — calculates the modular multiplicative inverse.
- `is_prime()` — checks whether a number is prime using trial division.
- `generate_prime()` — generates a probable prime candidate of the specified bit length.

### `rsa_keys.py`

Generates RSA public and private key pairs by calculating:

- Prime numbers `p` and `q`.
- RSA modulus `n = p × q`.
- Euler's totient function `φ(n)`.
- Public exponent `e`.
- Private exponent `d`.

### `signature_core.py`

Implements the digital signature operations:

- `hash_bytes()` — calculates the SHA-256 hash of the input data.
- `sign_data()` — creates a digital signature using the private RSA key.
- `verify_data()` — verifies a signature using the public RSA key.

### `file_io.py`

Handles file operations:

- Saving and loading RSA keys in JSON format.
- Reading files for signing.
- Saving digital signatures.
- Loading signatures and verifying them against the original file.

### `main.py`

Provides a console-based menu with three main operations:

1. Generate an RSA key pair.
2. Sign a file.
3. Verify a digital signature.

## Running the Project

1. Make sure Python 3 is installed.
2. Clone the repository:

   ```bash
   git clone https://github.com/ttsnnn/rsa-digital-signature.git
   ```

3. Navigate to the project directory:

   ```bash
   cd rsa-digital-signature
   ```

4. Run the application:

   ```bash
   python main.py
   ```

5. Select an operation from the menu and follow the instructions.

Generated keys are saved as JSON files. Digital signatures are saved as text files containing integer values.

## Academic Context

Developed as part of a university laboratory assignment to practice RSA cryptography, SHA-256 hashing, digital signature generation, modular arithmetic, and file integrity verification.

**Note:** This is an educational implementation of textbook RSA signatures. It does not implement RSA-PSS or other secure signature padding schemes and should not be used for real-world security purposes.

