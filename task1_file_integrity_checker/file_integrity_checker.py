import hashlib
import os
import json

HASH_FILE = "hashes.json"


def calculate_hash(file_path):
    """Calculate SHA-256 hash of a file"""
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while True:
            data = f.read(4096)
            if not data:
                break
            sha256.update(data)

    return sha256.hexdigest()


def load_hashes():
    """Load stored hashes from file"""
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, "r") as f:
            return json.load(f)
    return {}


def save_hashes(hashes):
    """Save hashes to file"""
    with open(HASH_FILE, "w") as f:
        json.dump(hashes, f, indent=4)


def check_file_integrity(file_path):
    hashes = load_hashes()
    current_hash = calculate_hash(file_path)

    if file_path not in hashes:
        hashes[file_path] = current_hash
        save_hashes(hashes)
        print("✅ Hash stored. File is now under monitoring.")
    else:
        if hashes[file_path] == current_hash:
            print("🟢 File integrity intact. No changes detected.")
        else:
            print("🔴 WARNING! File has been modified.")
            print(f"Old Hash: {hashes[file_path]}")
            print(f"New Hash: {current_hash}")


if __name__ == "__main__":
    file_path = input("Enter file path to check: ")

    if os.path.exists(file_path):
        check_file_integrity(file_path)
    else:
        print("❌ File not found.")
