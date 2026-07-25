Markdown


# 🔐 Hybrid Cryptosystem for Secure File & Data Transfer

A lightweight, high-performance hybrid cryptographic system combining asymmetric (RSA/ECC) key distribution with symmetric (AES-GCM/AES-CBC) payload encryption to enable secure end-to-end data transfer over untrusted networks.

---

## 📌 Overview

Traditional asymmetric encryption (like RSA) is computationally expensive for large payloads, while symmetric encryption (like AES) requires a secure channel to exchange secret keys. 

This hybrid cryptosystem solves both problems by:
1. Generating a fast, unique **symmetric session key** for bulk data encryption.
2. Encrypting the session key using **asymmetric public-key cryptography**.
3. Bundling the encrypted payload, encrypted session key, and authentication tags for secure transmission.

---

## 🚀 Key Features

* **Hybrid Encryption Scheme:** Combines the speed of symmetric encryption with the key management security of public-key cryptography.
* **Authenticated Encryption (AEAD):** Ensures data confidentiality, integrity, and authenticity (e.g., via AES-GCM or HMAC verification).
* **Digital Signatures:** Verifies sender identity and prevents tampering in transit.
* **Key Pair Management:** Automated key generation, export, and import tools for public/private key pairs.
* **Cross-Platform CLI/Module:** Ready to be used as a standalone script or imported into existing workflows.

---

## 🛠️ Architecture & Workflow

[ Sender Side ]
┌─────────────┐       Symmetric Key       ┌───────────────────┐
│ Plaintext   ├──────────────────────────►│ Symmetric Engine  │──► Ciphertext
└─────────────┘                           │    (AES-GCM)      │
└─────────┬─────────┘
┌─────────────┐                                     │
│ Session Key ├──────────────────────┐              │
└─────────────┘                      ▼              │
┌───────────────────┐   │
│ Asymmetric Engine │   │
Receiver's Public Key ─────►│    (RSA / ECC)    │───┴──► Encrypted Package
└───────────────────┘       (Payload + Encrypted Key + Tag)

[ Receiver Side ]
┌───────────────────┐
Receiver's Private Key ────►│ Asymmetric Engine │───► Decrypted Session Key
└─────────┬─────────┘             │
│                       │
┌───────────────────┐                 ▼                       ▼
│ Encrypted Package ├─────────────────────────────────►┌───────────────────┐
└───────────────────┘                                   │ Symmetric Engine  │──► Plaintext
└───────────────────┘


---

## 📦 Prerequisites & Installation

### Requirements
* **Python** >= 3.8
* Standard cryptography libraries (e.g., `cryptography` or `pycryptodome`)

### Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Venksz12/Hybrid-Cryptosystem-Secure-Transfer.git](https://github.com/Venksz12/Hybrid-Cryptosystem-Secure-Transfer.git)
   cd Hybrid-Cryptosystem-Secure-Transfer
Create and activate a virtual environment (optional but recommended):

Bash


python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install required packages:

Bash


pip install -r requirements.txt
(If requirements.txt is not present, install cryptography: pip install cryptography)

💻 Usage
1. Generate Key Pairs
Generate recipient RSA/ECC public and private keys:

Bash


python generate_keys.py
2. Encrypt Data / File
Encrypt a file or text payload using the recipient's public key:
