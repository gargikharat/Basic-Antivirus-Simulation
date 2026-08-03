import os
import hashlib
import shutil

# Get the directory where this Python file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Project folders
folder_path = os.path.join(BASE_DIR, "source_files")
signature_file = os.path.join(BASE_DIR, "signatures", "malware_hashes.txt")
quarantine_folder = os.path.join(BASE_DIR, "quarantine")

# Read all known malware hashes
with open(signature_file, "r") as signatures:
    known_hashes = signatures.read().splitlines()

# Get all files from source_files folder
files = os.listdir(folder_path)

# Scan each file
for file_name in files:

    full_path = os.path.join(folder_path, file_name)

    with open(full_path, "rb") as file:

        file_data = file.read()

        file_hash = hashlib.sha256(file_data).hexdigest()

        print("\nScanning:", file_name)
        print("Hash:", file_hash)

        if file_hash in known_hashes:
            print("WARNING: Malware Detected!")
            shutil.move(full_path, quarantine_folder)
            print(file_name, "moved to quarantine.")

        else:
            print("File is Safe.")