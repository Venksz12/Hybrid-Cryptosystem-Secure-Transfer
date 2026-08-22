# 🔐 Hybrid Cryptosystem for Secure File Transfer

> **A secure web-based file transfer system that combines AES-256 symmetric encryption with RSA-2048 asymmetric cryptography to protect files and securely manage encryption keys.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)](https://flask.palletsprojects.com/)
[![Cryptography](https://img.shields.io/badge/Cryptography-AES--256%20%2B%20RSA--2048-red)](https://pycryptodome.readthedocs.io/)
[![License](https://img.shields.io/badge/License-Educational-lightgrey)](#license)
[![Security](https://img.shields.io/badge/Security-Hybrid%20Encryption-success)](#security-architecture)

---

## 📌 Overview

**Hybrid Cryptosystem Secure Transfer** is a Python-based web application designed to demonstrate secure file transfer using a **hybrid cryptographic architecture**.

The system combines the strengths of two different types of cryptography:

* **AES-256** provides fast encryption for the actual file data.
* **RSA-2048** securely protects the randomly generated AES session key.
* **RSA-OAEP** is used for secure asymmetric encryption of the AES key.
* **AES-EAX** provides authenticated encryption of the file contents.
* **SHA-256 and SHA-512** provide cryptographic file hashes.
* **HMAC-SHA256** provides an additional message-authentication mechanism.
* A Flask-based web interface provides authentication, file upload, encryption, and secure file retrieval.

The project demonstrates how modern systems can combine **symmetric and asymmetric cryptography** to achieve both performance and secure key management.

---

## ✨ Key Features

### 🔒 Hybrid Encryption

The application uses a two-layer encryption architecture:

```text
File Data
   │
   ▼
AES-256
   │
   ▼
Encrypted File
```

The AES key is then protected using the recipient's RSA public key:

```text
AES-256 Session Key
        │
        ▼
   RSA-2048/OAEP
        │
        ▼
Encrypted AES Key
```

This avoids using computationally expensive RSA encryption directly on large files.

---

### 🛡️ Authenticated Encryption

The file is encrypted using **AES-EAX**, which produces:

* Ciphertext
* Authentication tag
* Nonce

During decryption, the authentication tag is verified before the original file is returned.

If the encrypted data has been modified, authentication fails and the original data cannot be successfully recovered.

---

### 🔑 RSA Key Management

The application automatically generates a **2048-bit RSA key pair** when the required private key is not present.

The generated keys are stored as:

```text
keys/
├── private.pem
└── public.pem
```

The public key is used to encrypt the AES session key, while the private key is required to decrypt it.

---

### 👤 User Authentication

The application includes a basic registration and login system.

User credentials are stored in a local JSON database:

```text
users.json
```

Passwords are stored as SHA-256 hashes rather than plaintext passwords.

---

### 📁 File Encryption & Decryption

Users can:

1. Register an account.
2. Log in.
3. Upload a file.
4. Encrypt the file using the hybrid cryptosystem.
5. Generate integrity information.
6. Retrieve the decrypted file through the application.

---

### 🔍 Integrity Verification

The application calculates multiple integrity values for uploaded files:

```text
SHA-256
SHA-512
HMAC-SHA256
```

These values provide additional mechanisms for verifying whether data has been altered.

---

## 🏗️ System Architecture

The system follows a layered security architecture.

```text
                    ┌──────────────────────┐
                    │      Web Browser     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      Flask App       │
                    │      app.py          │
                    └──────────┬───────────┘
                               │
                 ┌─────────────┴─────────────┐
                 │                           │
                 ▼                           ▼
        ┌─────────────────┐        ┌─────────────────┐
        │ Authentication  │        │ Cryptographic   │
        │    auth.py      │        │   crypto_utils  │
        └────────┬────────┘        └────────┬────────┘
                 │                          │
                 ▼                          ▼
          ┌─────────────┐          ┌──────────────────┐
          │ users.json  │          │ Hybrid Crypto    │
          └─────────────┘          └────────┬─────────┘
                                            │
                           ┌────────────────┴────────────────┐
                           │                                 │
                           ▼                                 ▼
                    ┌─────────────┐                  ┌─────────────┐
                    │   AES-256   │                  │  RSA-2048   │
                    │    EAX      │                  │    OAEP     │
                    └──────┬──────┘                  └──────┬──────┘
                           │                                 │
                           ▼                                 ▼
                    Encrypted File                   Encrypted AES Key
```

---

## 🔄 Encryption Workflow

When a user uploads a file, the application performs the following operations:

### Step 1 — Generate AES Session Key

A cryptographically random **256-bit AES key** is generated for the file.

```text
AES Key = 32 random bytes
```

### Step 2 — Encrypt the File

The file contents are encrypted using AES in **EAX mode**.

The encryption produces:

```text
Ciphertext
Nonce
Authentication Tag
```

### Step 3 — Protect the AES Key

The AES session key is encrypted using the application's RSA public key with **RSA-OAEP**.

```text
Encrypted AES Key =
    RSA-OAEP(Public Key, AES Session Key)
```

### Step 4 — Calculate Integrity Values

The original file is processed to generate:

```text
SHA-256
SHA-512
HMAC-SHA256
```

### Step 5 — Store Encrypted Components

The encrypted components are temporarily stored by the application:

```text
temp_storage/
├── ciphertext.bin
├── tag.bin
├── nonce.bin
└── enc_key.bin
```

---

## 🔓 Decryption Workflow

When the user requests the file:

### Step 1 — Load Encrypted Components

The application retrieves:

```text
Ciphertext
Authentication Tag
Nonce
Encrypted AES Key
```

### Step 2 — Recover the AES Key

The RSA private key decrypts the encrypted AES key:

```text
RSA-OAEP(Private Key, Encrypted AES Key)
        │
        ▼
     AES Key
```

### Step 3 — Decrypt the File

The recovered AES key and nonce are used to decrypt the ciphertext.

### Step 4 — Verify Authentication

AES-EAX verifies the authentication tag.

If verification succeeds:

```text
Encrypted File
      │
      ▼
 AES-256-EAX
      │
      ▼
 Original File
```

If verification fails, the ciphertext has been altered or is invalid.

---

## 🧩 Project Structure

```text
Hybrid-Cryptosystem-Secure-Transfer/
│
├── app.py                    # Flask application and routes
├── auth.py                   # User registration and authentication
├── crypto_utils.py           # Encryption, decryption and hashing functions
├── requirements.txt          # Python dependencies
│
├── keys/
│   ├── private.pem           # RSA private key
│   └── public.pem            # RSA public key
│
├── templates/
│   ├── login.html            # Login interface
│   ├── register.html         # Registration interface
│   ├── dashboard.html        # User dashboard
│   └── result.html           # Encryption/integrity result page
│
├── temp_storage/
│   ├── ciphertext.bin        # Encrypted file data
│   ├── tag.bin               # AES authentication tag
│   ├── nonce.bin             # AES nonce
│   └── enc_key.bin           # RSA-encrypted AES key
│
├── NIS_FINAL_REPORT.pdf      # Project documentation/report
├── .gitignore
└── README.md
```

The repository currently contains the Flask application, authentication module, cryptographic utilities, RSA key directory, templates, requirements file, and project report.

---

## ⚙️ Technologies Used

| Technology       | Purpose                            |
| ---------------- | ---------------------------------- |
| **Python**       | Core programming language          |
| **Flask**        | Web application framework          |
| **PyCryptodome** | Cryptographic implementation       |
| **AES-256**      | File/data encryption               |
| **AES-EAX**      | Authenticated symmetric encryption |
| **RSA-2048**     | Asymmetric key protection          |
| **RSA-OAEP**     | Secure AES key encryption          |
| **SHA-256**      | Cryptographic hashing              |
| **SHA-512**      | Extended file integrity hashing    |
| **HMAC-SHA256**  | Message authentication             |
| **JSON**         | Local user data storage            |
| **HTML/CSS**     | Web interface                      |

The cryptographic implementation imports AES, RSA, OAEP, SHA-256, random-byte generation, and HMAC functionality from PyCryptodome.

---

## 💻 Installation

### Prerequisites

Make sure the following are installed:

* Python **3.8 or newer**
* `pip`
* Git

Check your Python installation:

```bash
python --version
```

or:

```bash
python3 --version
```

---

### 1. Clone the Repository

```bash
git clone https://github.com/Venksz12/Hybrid-Cryptosystem-Secure-Transfer.git
```

Move into the project directory:

```bash
cd Hybrid-Cryptosystem-Secure-Transfer
```

---

### 2. Create a Virtual Environment

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install Dependencies

Install the required packages:

```bash
pip install -r requirements.txt
```

If the dependency file is empty or has not yet been populated, install the project's core dependencies manually:

```bash
pip install flask pycryptodome
```

> **Recommendation:** Pin the exact dependency versions in `requirements.txt` before deploying this project to production.

---

## ▶️ Running the Application

Start the Flask application:

```bash
python app.py
```

The application will start the Flask development server.

Open the address shown in your terminal, typically:

```text
http://127.0.0.1:5000
```

---

## 🧪 How to Use

### 1. Register

Open the application and create a user account.

```text
Register
   │
   ├── Username
   └── Password
```

The password is converted into a SHA-256 hash before being stored.

---

### 2. Login

Use the registered credentials to access the dashboard.

```text
Username + Password
        │
        ▼
Authentication
        │
        ▼
Dashboard
```

---

### 3. Upload a File

Select the file you want to protect and upload it through the dashboard.

---

### 4. Encrypt

The application:

1. Generates a random AES-256 key.
2. Encrypts the file using AES-EAX.
3. Generates an authentication tag and nonce.
4. Encrypts the AES key using RSA-OAEP.
5. Calculates SHA-256, SHA-512 and HMAC values.
6. Stores the encrypted components temporarily.

---

### 5. Retrieve the Decrypted File

The application uses the RSA private key to recover the AES key and then decrypts the original file.

The resulting file is returned as a download.

---

## 🔐 Cryptographic Design

The core design can be summarized as:

```text
                    HYBRID CRYPTOSYSTEM

                         File
                          │
                          ▼
                  ┌───────────────┐
                  │   AES-256     │
                  │    EAX        │
                  └───────┬───────┘
                          │
                 ┌────────┴────────┐
                 │                 │
                 ▼                 ▼
            Ciphertext           Tag
                 │
                 │
           AES Session Key
                 │
                 ▼
          ┌───────────────┐
          │    RSA-2048   │
          │     OAEP      │
          └───────┬───────┘
                  │
                  ▼
          Encrypted AES Key
```

This design is efficient because AES handles the bulk data while RSA is used only for the relatively small session key.

---

## 🛡️ Security Properties

### Confidentiality

The uploaded file is encrypted using AES-256 before the encrypted payload is stored.

### Key Protection

The AES session key is never stored as plaintext in the encrypted package. It is protected using RSA-OAEP.

### Integrity

AES-EAX authentication tags allow the application to detect modifications to encrypted data.

### File Verification

SHA-256 and SHA-512 hashes provide cryptographic fingerprints for the original data.

### Authentication

The application provides username/password authentication before allowing access to the dashboard and file operations.

---

## ⚠️ Security Considerations

This project is primarily intended as an **educational demonstration of hybrid cryptography and secure file-transfer concepts**.

It should **not be considered production-ready security software without further hardening**.

Important improvements for production deployment include:

* Replace the hard-coded Flask session secret with a securely generated environment variable.
* Never commit private RSA keys to source control.
* Use a proper password-hashing algorithm such as **Argon2id, scrypt, or bcrypt** instead of plain SHA-256.
* Replace the hard-coded HMAC secret with a securely managed secret.
* Implement per-user/per-transfer HMAC keys where required.
* Add CSRF protection.
* Add secure session-cookie configuration.
* Run behind HTTPS/TLS.
* Validate uploaded filenames and file types.
* Add file-size limits.
* Avoid shared temporary storage between users.
* Implement secure cleanup of temporary encrypted files.
* Add authorization checks around file ownership.
* Disable Flask debug mode in production.
* Use a production WSGI server.
* Store user data in a proper database for multi-user deployments.
* Protect private keys using an appropriate key-management mechanism.

For example, the current Flask application contains a hard-coded session secret and starts with `debug=True`, so these settings should be changed before any real-world deployment.

The current authentication implementation also stores SHA-256 password hashes directly, which is suitable for demonstrating hashing but is not an appropriate password-storage strategy for a production authentication system.

---

## 📊 Security Model

```text
Threat                         Protection
────────────────────────────────────────────────────────
Unauthorized file reading     AES-256 encryption
AES key exposure              RSA-2048/OAEP protection
Ciphertext modification       AES-EAX authentication tag
File fingerprinting            SHA-256 / SHA-512
Message authentication        HMAC-SHA256
Unauthorized dashboard access Session-based authentication
```

---

## 🎯 Project Objectives

The project demonstrates the following cybersecurity concepts:

* Symmetric cryptography
* Asymmetric cryptography
* Hybrid encryption
* Secure key management
* Authenticated encryption
* Cryptographic hashing
* Message authentication
* Password hashing
* Web-based authentication
* Secure file handling
* Confidentiality and integrity

---

## 📚 Why Hybrid Encryption?

Using only symmetric encryption creates a key-distribution problem:

```text
Sender ─────── Secret Key ───────► Receiver
```

The secret key must somehow be transferred securely.

Using only RSA is inefficient for encrypting large files.

A hybrid system solves both problems:

```text
              Large File
                  │
                  ▼
              AES-256
                  │
                  ▼
           Encrypted File

              AES Key
                  │
                  ▼
            RSA-2048
                  │
                  ▼
        Encrypted AES Key
```

Therefore:

> **AES provides efficient bulk encryption, while RSA provides secure asymmetric key protection.**

This is the fundamental design principle behind the project.

---

## 🔬 Example Data Flow

Suppose Alice wants to securely transfer a file to Bob.

```text
Alice
 │
 │ 1. Selects file
 ▼
Application
 │
 │ 2. Generates random AES-256 key
 ▼
AES Encryption
 │
 │ 3. Encrypts file
 ▼
Ciphertext + Nonce + Tag
 │
 │ 4. Encrypt AES key using RSA public key
 ▼
Encrypted AES Key
 │
 ├───────────────┐
 │               │
 ▼               ▼
Encrypted       Encrypted
File            AES Key
 │               │
 └───────┬───────┘
         │
         ▼
      Transfer
         │
         ▼
       Bob
         │
         │ 5. RSA private key decrypts AES key
         ▼
      AES Key
         │
         │ 6. AES decrypts + verifies ciphertext
         ▼
    Original File
```

---

## 🚀 Future Improvements

The project can be extended with several advanced security and usability features.

### Security

* [ ] Replace SHA-256 password hashing with Argon2id/bcrypt/scrypt.
* [ ] Implement secure secret management.
* [ ] Add HTTPS/TLS deployment.
* [ ] Add CSRF protection.
* [ ] Add secure session configuration.
* [ ] Implement per-user cryptographic keys.
* [ ] Implement secure key rotation.
* [ ] Add role-based access control.
* [ ] Add secure file deletion.

### File Transfer

* [ ] Support large-file streaming encryption.
* [ ] Add resumable uploads.
* [ ] Add encrypted file sharing between users.
* [ ] Add transfer expiration.
* [ ] Add download authorization.
* [ ] Add multi-user file isolation.

### Cryptography

* [ ] Add modern key-management workflows.
* [ ] Add digital signatures for sender authentication.
* [ ] Support configurable cryptographic parameters.
* [ ] Add cryptographic test vectors.
* [ ] Add automated security tests.

### Application

* [ ] Improve the UI/UX.
* [ ] Add upload progress indicators.
* [ ] Add file metadata management.
* [ ] Add transfer history.
* [ ] Add database-backed user management.
* [ ] Add Docker support.
* [ ] Add CI/CD security checks.

---

## 🧪 Testing Recommendations

Before considering the application production-ready, test at least the following scenarios:

### Encryption Tests

```text
✓ Encrypt a text file
✓ Encrypt an image
✓ Encrypt a PDF
✓ Encrypt a large file
✓ Encrypt an empty file
```

### Decryption Tests

```text
✓ Correct RSA private key
✓ Incorrect RSA private key
✓ Modified ciphertext
✓ Modified authentication tag
✓ Modified nonce
✓ Modified encrypted AES key
```

### Authentication Tests

```text
✓ Valid registration
✓ Duplicate registration
✓ Correct login
✓ Incorrect password
✓ Unknown username
✓ Unauthorized dashboard access
```

### Security Tests

```text
✓ Session security
✓ File ownership
✓ Path traversal protection
✓ Upload size restrictions
✓ Temporary-file cleanup
✓ Secret management
✓ Debug-mode disabled
```

---

## 📁 Important Generated Files

The application creates and uses several runtime files/directories.

### RSA Keys

```text
keys/
├── private.pem
└── public.pem
```

**Never expose or commit `private.pem`.**

### Temporary Encryption Data

```text
temp_storage/
├── ciphertext.bin
├── tag.bin
├── nonce.bin
└── enc_key.bin
```

These files should be treated as sensitive temporary data.

### User Database

```text
users.json
```

This file contains application authentication data and should be protected appropriately.

---

## 🧑‍💻 Development

Clone the repository:

```bash
git clone https://github.com/Venksz12/Hybrid-Cryptosystem-Secure-Transfer.git
cd Hybrid-Cryptosystem-Secure-Transfer
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

```bash
# Linux/macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

Install dependencies:

```bash
pip install flask pycryptodome
```

Run the application:

```bash
python app.py
```

---

## 🤝 Contributing

Contributions are welcome.

If you would like to improve the project:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add appropriate tests.
5. Update the documentation.
6. Commit your changes.
7. Open a pull request.

Example:

```bash
git checkout -b feature/security-improvements
git add .
git commit -m "Improve cryptographic security"
git push origin feature/security-improvements
```

---

## 🐛 Reporting Issues

If you discover a bug or security concern, please create an issue with:

* A clear description
* Steps to reproduce
* Expected behavior
* Actual behavior
* Relevant logs
* Python version
* Operating system

For security-sensitive vulnerabilities, avoid publicly exposing exploit details before responsible disclosure.

---

## 📖 References

* [Python Cryptography Documentation](https://docs.python.org/3/library/hashlib.html)
* [PyCryptodome Documentation](https://pycryptodome.readthedocs.io/)
* [Flask Documentation](https://flask.palletsprojects.com/)
* [RSA — RFC 8017](https://www.rfc-editor.org/rfc/rfc8017)
* [NIST Cryptographic Standards](https://www.nist.gov/)

---

## 📜 License

This project is intended for **educational and research purposes**.

If you intend to distribute or deploy the project, add an explicit open-source license such as MIT, Apache-2.0, or GPL-3.0 according to your intended usage.

---

## 👨‍💻 Author

**Venksz12**

GitHub Repository:

**https://github.com/Venksz12/Hybrid-Cryptosystem-Secure-Transfer**

---

## ⭐ Support the Project

If this project helped you understand:

* Hybrid cryptography
* AES encryption
* RSA key management
* Secure file transfer
* Authentication
* Cryptographic integrity

consider giving the repository a ⭐ on GitHub.

---

<div align="center">

### 🔐 Hybrid Cryptosystem Secure Transfer

**Encrypt securely. Protect keys. Verify integrity.**

Made with Python & cryptography.

</div>
