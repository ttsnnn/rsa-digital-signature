import json
import os

from signature_core import sign_data, verify_data


def save_key_to_file(key: dict, filepath: str):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(key, f, ensure_ascii=False, indent=4)
    print(f"Ключ збережено у файл: {filepath}")


def load_key_from_file(filepath: str) -> dict:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Файл не знайдено: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        key = json.load(f)
    return key


def sign_file(message_filepath: str, private_key_filepath: str, signature_filepath: str):
    with open(message_filepath, "rb") as f:
        data = f.read()

    private_key = load_key_from_file(private_key_filepath)
    signature = sign_data(data, private_key)

    with open(signature_filepath, "w", encoding="utf-8") as f:
        f.write(str(signature))

    print(f"Файл '{message_filepath}' підписано.")
    print(f"Підпис збережено у файл: {signature_filepath}")


def verify_file(message_filepath: str, public_key_filepath: str, signature_filepath: str):
    if not os.path.exists(message_filepath):
        print(f"Файл повідомлення не знайдено: {message_filepath}")
        return

    if not os.path.exists(signature_filepath):
        print(f"Файл підпису не знайдено: {signature_filepath}")
        return

    with open(message_filepath, "rb") as f:
        data = f.read()

    public_key = load_key_from_file(public_key_filepath)

    with open(signature_filepath, "r", encoding="utf-8") as f:
        signature_str = f.read().strip()
    try:
        signature = int(signature_str)
    except ValueError:
        print("Файл підпису містить некоректні дані.")
        return

    is_valid = verify_data(data, signature, public_key)

    print("\n===== РЕЗУЛЬТАТ ПЕРЕВІРКИ ПІДПИСУ =====")
    if is_valid:
        print("ПІДПИС ВІРНИЙ. Файл не було змінено.")
    else:
        print("ПІДПИС НЕВІРНИЙ! Можливо, файл було змінено або використано інший ключ.")
