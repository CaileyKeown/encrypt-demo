# encrypt_demo.py


def caesar_encrypt(message, shift):
    encrypted = ""
    for char in message:
        if char.isalpha():
            # Keep uppercase and lowercase letters working correctly
            start = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - start + shift) % 26 + start)
        else:
            encrypted += char
    return encrypted


def caesar_decrypt(message, shift):
    return caesar_encrypt(message, -shift)


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def mod_inverse(e, phi):
    # Simple way to find d such that (d * e) % phi == 1
    for d in range(1, phi):
        if (d * e) % phi == 1:
            return d
    return None


def rsa_encrypt(message, public_key):
    e, n = public_key
    encrypted_numbers = [pow(ord(char), e, n) for char in message]
    return encrypted_numbers


def rsa_decrypt(encrypted_numbers, private_key):
    d, n = private_key
    decrypted_message = "".join(chr(pow(num, d, n)) for num in encrypted_numbers)
    return decrypted_message


def main():
    print("=== ENCRYPT / DECRYPT DEMO ===\n")


    print("1. Symmetric Encryption Demo (Caesar Cipher)")
    symmetric_message = "Secret Message"
    shift_key = 3

    symmetric_encrypted = caesar_encrypt(symmetric_message, shift_key)
    symmetric_decrypted = caesar_decrypt(symmetric_encrypted, shift_key)

    print(f"Key used: shift = {shift_key}")
    print(f"Input: {symmetric_message}")
    print(f"Encrypted output: {symmetric_encrypted}")
    print(f"Decrypted output: {symmetric_decrypted}\n")

  



    print("2. Asymmetric Encryption Demo (Simple RSA)")

    p = 17
    q = 11
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 7
    if gcd(e, phi) != 1:
        print("Error: e must be coprime with phi.")
        return

    d = mod_inverse(e, phi)
    if d is None:
        print("Error: could not find modular inverse.")
        return

    public_key = (e, n)
    private_key = (d, n)

    asymmetric_message = "Hi"
    asymmetric_encrypted = rsa_encrypt(asymmetric_message, public_key)
    asymmetric_decrypted = rsa_decrypt(asymmetric_encrypted, private_key)

    print(f"Public key used: {public_key}")
    print(f"Private key used: {private_key}")
    print(f"Input: {asymmetric_message}")
    print(f"Encrypted output: {asymmetric_encrypted}")
    print(f"Decrypted output: {asymmetric_decrypted}")

    print("\nDemo complete.")


if __name__ == "__main__":
    main()