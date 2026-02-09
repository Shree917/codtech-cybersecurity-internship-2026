from cryptography.fernet import Fernet
import base64
import hashlib
import os

def generate_key(password):
    key = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key)

def encrypt_file(filename, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        original = file.read()

    encrypted = fernet.encrypt(original)

    with open(filename, "wb") as encrypted_file:
        encrypted_file.write(encrypted)

    print("🔒 File encrypted successfully.")

def decrypt_file(filename, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        encrypted = file.read()

    try:
        decrypted = fernet.decrypt(encrypted)
        with open(filename, "wb") as decrypted_file:
            decrypted_file.write(decrypted)
        print("🔓 File decrypted successfully.")
    except:
        print("❌ Wrong password or corrupted file.")

def main():
    print("=== AES-256 File Encryption Tool ===")
    print("1. Encrypt File")
    print("2. Decrypt File")

    choice = input("Choose an option (1/2): ")

    filename = input("Enter file name: ")
    password = input("Enter password: ")

    if not os.path.exists(filename):
        print("❌ File not found.")
        return

    if choice == "1":
        encrypt_file(filename, password)
    elif choice == "2":
        decrypt_file(filename, password)
    else:
        print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
