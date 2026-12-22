import hashlib


def hash_bytes(data: bytes) -> int:
    h = hashlib.sha256(data).digest()
    return int.from_bytes(h, byteorder="big")


def sign_data(data: bytes, private_key: dict) -> int:
    n = private_key["n"]
    d = private_key["d"]
    h = hash_bytes(data)
    h_mod = h % n
    signature = pow(h_mod, d, n)
    return signature


def verify_data(data: bytes, signature: int, public_key: dict) -> bool:
    n = public_key["n"]
    e = public_key["e"]
    h = hash_bytes(data)
    h_mod = h % n
    v = pow(signature, e, n)
    return v == h_mod
