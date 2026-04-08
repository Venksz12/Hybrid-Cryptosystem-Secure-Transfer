import os
import hashlib
import hmac
from Crypto.Cipher import AES
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.Cipher import PKCS1_OAEP

KEY_FOLDER = "keys"

def generate_rsa_keys():
    """Generates 2048-bit RSA keys for asymmetric encryption[cite: 55]."""
    key = RSA.generate(2048)
    os.makedirs(KEY_FOLDER, exist_ok=True)
    with open(f"{KEY_FOLDER}/private.pem", "wb") as f:
        f.write(key.export_key())
    with open(f"{KEY_FOLDER}/public.pem", "wb") as f:
        f.write(key.publickey().export_key())

def encrypt_file(data):
    """Hybrid Encryption: AES for data, RSA for the key[cite: 41, 105]."""
    # AES-256 for data encryption
    aes_key = get_random_bytes(32)
    cipher = AES.new(aes_key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data)

    # RSA for secure key exchange
    public_key = RSA.import_key(open(f"{KEY_FOLDER}/public.pem").read())
    rsa_cipher = PKCS1_OAEP.new(public_key)
    encrypted_key = rsa_cipher.encrypt(aes_key)

    return ciphertext, tag, cipher.nonce, encrypted_key

def decrypt_file(ciphertext, tag, nonce, encrypted_key):
    """Receiver System: Decrypts the AES key, then the file[cite: 22, 25]."""
    # RSA Decryption: Recover the AES key
    private_key = RSA.import_key(open(f"{KEY_FOLDER}/private.pem").read())
    rsa_cipher = PKCS1_OAEP.new(private_key)
    aes_key = rsa_cipher.decrypt(encrypted_key)

    # AES Decryption: Recover original file data
    cipher = AES.new(aes_key, AES.MODE_EAX, nonce=nonce)
    return cipher.decrypt_and_verify(ciphertext, tag)

def sha256_hash(data):
    """Integrity verification using SHA-256[cite: 42, 69]."""
    return hashlib.sha256(data).hexdigest()

def sha512_hash(data):
    """Extended integrity verification using SHA-512[cite: 76]."""
    return hashlib.sha512(data).hexdigest()

def generate_hmac(key, data):
    """Message authentication using HMAC[cite: 42, 78]."""
    return hmac.new(key, data, hashlib.sha256).hexdigest()