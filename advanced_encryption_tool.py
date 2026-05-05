import base64
import os

# Generate simple key
def generate_key():
    key = base64.urlsafe_b64encode(os.urandom(32))
    with open("key.key", "wb") as f:
        f.write(key)
    print("Key generated and saved as key.key")

# Load key
def load_key():
    return open("key.key", "rb").read()

# Encrypt file
def encrypt_file():
    filename = input("Enter file name to encrypt: ")
    key = load_key()

    with open(filename, "rb") as f:
        data = f.read()

    encrypted = base64.urlsafe_b64encode(data + key)

    with open(filename + ".enc", "wb") as f:
        f.write(encrypted)

    print("File encrypted successfully!")

# Decrypt file
def decrypt_file():
    filename = input("Enter file name to decrypt: ")
    key = load_key()

    with open(filename, "rb") as f:
        data = f.read()

    decrypted = base64.urlsafe_b64decode(data)

    original_data = decrypted[:-len(key)]

    with open("decrypted_" + filename.replace(".enc", ""), "wb") as f:
        f.write(original_data)

    print("File decrypted successfully!")

# Menu
def main():
    while True:
        print("\n--- Encryption Tool ---")
        print("1. Generate Key")
        print("2. Encrypt File")
        print("3. Decrypt File")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            generate_key()
        elif choice == "2":
            encrypt_file()
        elif choice == "3":
            decrypt_file()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()