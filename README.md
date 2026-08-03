# Basic Antivirus Simulation

A Python-based antivirus simulation that demonstrates signature-based malware detection using SHA-256 cryptographic hashing.

## 📌 Project Overview

This project was developed as part of a Cybersecurity Internship to understand how a basic antivirus system can identify known malicious files using signature-based detection.

The program scans files, generates their SHA-256 hashes, compares them against known malware signatures, and identifies potentially malicious files. Detected files can then be moved to a quarantine folder.

## 🎯 Objectives

- Understand the fundamentals of signature-based malware detection.
- Generate SHA-256 hashes for files.
- Compare file hashes with known malware signatures.
- Scan multiple files from a directory.
- Identify files matching known malware signatures.
- Handle detected files using a quarantine mechanism.

## ⚙️ How It Works

The antivirus follows these steps:

1. Reads known malware hashes from the signature database.
2. Reads files from the directory being scanned.
3. Opens each file in binary mode.
4. Generates a SHA-256 hash for each file.
5. Compares the generated hash with the known malware signatures.
6. Identifies the file as potentially malicious if a matching signature is found.
7. Handles detected files through the quarantine mechanism.

### Detection Flow

```text
File
  ↓
Generate SHA-256 Hash
  ↓
Compare with Malware Signatures
  ↓
Hash Match?
  ↓              ↓
YES              NO
 ↓                ↓
Malicious        Safe
 ↓
Quarantine


## 🧰 Technologies Used

- Python 3
- `hashlib`
- `os`
- `shutil`
- SHA-256 Cryptographic Hashing
- Visual Studio Code

## 🔐 Key Concepts

### Cryptographic Hashing

A cryptographic hash acts like a digital fingerprint of a file. The project uses SHA-256 to generate a unique hash value based on the file contents.

### Signature-Based Detection

The generated SHA-256 hash is compared with known malware signatures stored in the signature database.

If the generated hash matches a known malware signature, the file is identified as potentially malicious.

### Quarantine Mechanism

Detected files are handled through the quarantine mechanism so that they can be separated from the normal files being scanned.

## 📁 Project Structure

```text
Basic-Antivirus-Simulation/
│
├── Source Code/
│   ├── antivirus.py
│   ├── signatures/
│   │   └── malware_hashes.txt
│   ├── source_files/
│   └── quarantine/
│
├── Screenshots/
├── Project Notes.txt
└── README.md

## ▶️ How to Run

### Prerequisites

- Python 3 installed
- Visual Studio Code or another Python-compatible IDE

### Steps

1. Clone this repository.
2. Open the project folder in VS Code.
3. Make sure the required folders and files are present.
4. Configure the file paths in `antivirus.py` according to your local project location.
5. Run the Python program:

```bash
python antivirus.py

## 🧪 Testing & Results

The project was tested using multiple sample files to verify the antivirus workflow.

Testing included:

- Generating SHA-256 hashes for sample files.
- Comparing generated hashes with known malware signatures.
- Testing multiple files from the scanning directory.
- Verifying detection when a file matched a known malware signature.
- Testing the quarantine mechanism for detected files.
- Observing how changes to file contents produce different SHA-256 hashes.

The testing demonstrated the basic workflow of signature-based malware detection and quarantine handling.

## ⚠️ Limitations

This project is an educational antivirus simulation and is not intended to replace commercial antivirus software.

The current implementation uses signature-based detection. Therefore, a file can be identified only when its hash matches a signature available in the malware hash database.

This approach may not detect:

- Previously unknown malware.
- Modified versions of known malware with different hashes.
- Malware that does not match the available signatures.

## 🚀 Future Scope

The project can be further improved by adding:

- Real-time file monitoring.
- A larger and regularly updated malware signature database.
- Behavioral malware detection.
- Integration with threat-intelligence sources.
- Background scanning.
- A graphical user interface.
- Advanced anomaly or machine-learning-based detection.

## 📸 Screenshots

### Antivirus Source Code

Add the screenshot showing the Python implementation here.

### Multi-File Scanning

Add the screenshot showing multiple files being scanned here.

### Malware Detection & Quarantine

Add the screenshot showing the detection and quarantine result here.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Python file handling.
- Cryptographic hashing using SHA-256.
- Signature-based malware detection.
- Working with directories and files.
- Multi-file scanning.
- File quarantine handling.
- Debugging and testing Python applications.
- Understanding the limitations of signature-based antivirus systems.

## 🔒 Disclaimer

This project was developed for educational and cybersecurity-learning purposes.

The malware signatures and sample files used for testing are intended only to demonstrate the detection workflow. This project should not be considered a production-grade antivirus solution.

## 👩‍💻 Author

**Gargi Kharat**

Diploma in Information Technology  
Cybersecurity Student

GitHub: `github.com/gargikharat`

LinkedIn: `linkedin.com/in/gargi-kharat`