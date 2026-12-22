from rsa_keys import generate_keys
from file_io import save_key_to_file, sign_file, verify_file


def main_menu():
    while True:
        print("1. Згенерувати пару ключів та зберегти у файли")
        print("2. Підписати файл")
        print("3. Перевірити підпис файлу")
        print("4. Вихід")

        choice = input("Оберіть пункт меню (1-4): ").strip()

        if choice == "1":
            try:
                bits_str = input("Введіть розмір простих p та q в бітах (рекомендовано 16 або 32): ").strip()
                bits = int(bits_str) if bits_str else 16
            except ValueError:
                print("Некоректне значення. Використовую 16 біт.")
                bits = 16

            public_key, private_key = generate_keys(bits=bits)

            pub_path = input("Файл для збереження відкритого ключа (наприклад public_key.json): ").strip()
            if not pub_path:
                pub_path = "public_key.json"

            priv_path = input("Файл для збереження закритого ключа (наприклад private_key.json): ").strip()
            if not priv_path:
                priv_path = "private_key.json"

            save_key_to_file(public_key, pub_path)
            save_key_to_file(private_key, priv_path)

        elif choice == "2":
            msg_path = input("Шлях до файлу з повідомленням (наприклад message.txt): ").strip()
            if not msg_path:
                print("Шлях до файлу не вказано.")
                continue

            priv_path = input("Шлях до файлу ЗАКРИТОГО ключа (наприклад private_key.json): ").strip()
            if not priv_path:
                priv_path = "private_key.json"

            sig_path = input("Файл для збереження підпису (наприклад signature.txt): ").strip()
            if not sig_path:
                sig_path = "signature.txt"

            try:
                sign_file(msg_path, priv_path, sig_path)
            except Exception as e:
                print(f"Помилка при підписуванні: {e}")

        elif choice == "3":
            msg_path = input("Шлях до файлу з повідомленням (наприклад message.txt): ").strip()
            if not msg_path:
                print("Шлях до файлу не вказано.")
                continue

            pub_path = input("Шлях до файлу ВІДКРИТОГО ключа (наприклад public_key.json): ").strip()
            if not pub_path:
                pub_path = "public_key.json"

            sig_path = input("Шлях до файлу з підписом (наприклад signature.txt): ").strip()
            if not sig_path:
                sig_path = "signature.txt"

            try:
                verify_file(msg_path, pub_path, sig_path)
            except Exception as e:
                print(f"Помилка при перевірці підпису: {e}")

        elif choice == "4":
            print("Вихід з програми.")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main_menu()
