import hashlib
import os

# Function to calculate hash value of file
def calculate_hash(file_path):
    hash_algo = hashlib.sha256()
    
    with open(file_path, 'rb') as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            hash_algo.update(chunk)
    
    return hash_algo.hexdigest()


# Take file path from user
file_path = input("Enter file path: ")

# Check if file exists
if not os.path.exists(file_path):
    print("File not found!")
    exit()

# Calculate original hash
original_hash = calculate_hash(file_path)
print("\nOriginal Hash:", original_hash)

input("\nModify the file if you want, then press Enter to continue...")

# Calculate new hash
new_hash = calculate_hash(file_path)
print("New Hash:", new_hash)

# Compare hashes
if original_hash == new_hash:
    print("\nFile Integrity Verified - No changes detected.")
else:
    print("\nWarning! File has been modified!")