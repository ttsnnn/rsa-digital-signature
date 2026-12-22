from primality import generate_prime, gcd, modinv


def generate_keys(bits: int = 16):
    print(f"Генерація ключів RSA з простими {bits}-бітними числами p та q...")
    p = generate_prime(bits)
    q = generate_prime(bits)
    while q == p:
        q = generate_prime(bits)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537
    if gcd(e, phi) != 1:
        e = 3
        while gcd(e, phi) != 1:
            e += 2

    d = modinv(e, phi)

    public_key = {"n": n, "e": e}
    private_key = {"n": n, "d": d}

    print("[OK] Ключі згенеровано.")
    print(f"p = {p}")
    print(f"q = {q}")
    print(f"n = {n}")
    print(f"phi(n) = {phi}")
    print(f"e = {e}")
    print(f"d = {d}")

    return public_key, private_key
