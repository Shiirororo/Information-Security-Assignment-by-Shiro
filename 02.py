import math

MOD = 256


def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise ValueError("Không tồn tại nghịch đảo modular")


def affine_encrypt(a, b, plaintext):
    if math.gcd(a, MOD) != 1:
        raise ValueError("a phải nguyên tố cùng nhau với 256")

    plaintext_bytes = plaintext.encode("latin-1")
    cipher_bytes = bytearray()

    for p in plaintext_bytes:
        c = (a * p + b) % MOD
        cipher_bytes.append(c)

    return bytes(cipher_bytes)


def affine_decrypt(a, b, ciphertext):
    if math.gcd(a, MOD) != 1:
        raise ValueError("a phải nguyên tố cùng nhau với 256")

    a_inv = mod_inverse(a, MOD)

    plain_bytes = bytearray()

    for c in ciphertext:
        p = (a_inv * (c - b)) % MOD
        plain_bytes.append(p)

    return bytes(plain_bytes).decode("latin-1")


def main():
    a = int(input("Nhập a: "))
    b = int(input("Nhập b: "))
    plaintext = input("Nhập bản rõ: ")

    cipher = affine_encrypt(a, b, plaintext)

    print("Bản mã (bytes):", cipher)
    print("Bản mã (hex):", cipher.hex())

    decoded = affine_decrypt(a, b, cipher)
    print("Giải mã:", decoded)


if __name__ == "__main__":
    main()