from flask import Flask, render_template, request, redirect, url_for, session, send_file
import crypto_utils
import auth
import os
import io

app = Flask(__name__)
app.secret_key = "super_secret_session_key"

# Define directories
os.makedirs("keys", exist_ok=True)
os.makedirs("temp_storage", exist_ok=True)

if not os.path.exists("keys/private.pem"):
    crypto_utils.generate_rsa_keys()

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        if auth.register(request.form["username"], request.form["password"]):
            return "Registration Successful! <a href='/'>Login here</a>"
        return "User already exists!"
    return render_template("register.html")

@app.route("/login", methods=["POST"])
def login():
    if auth.authenticate(request.form["username"], request.form["password"]):
        session['user'] = request.form["username"]
        return redirect(url_for('dashboard'))
    return "Invalid Credentials. <a href='/'>Try again</a>"

@app.route("/dashboard")
def dashboard():
    if 'user' not in session:
        return redirect(url_for('home'))
    return render_template("dashboard.html")

@app.route("/encrypt", methods=["POST"])
def encrypt():
    if 'user' not in session:
        return redirect(url_for('home'))
        
    file = request.files["file"]
    filename = file.filename
    data = file.read()
    
    # Hybrid Encryption: AES + RSA
    ciphertext, tag, nonce, enc_key = crypto_utils.encrypt_file(data)
    
    # Save to disk to prevent ERR_RESPONSE_HEADERS_TOO_BIG
    with open("temp_storage/ciphertext.bin", "wb") as f: f.write(ciphertext)
    with open("temp_storage/tag.bin", "wb") as f: f.write(tag)
    with open("temp_storage/nonce.bin", "wb") as f: f.write(nonce)
    with open("temp_storage/enc_key.bin", "wb") as f: f.write(enc_key)
    
    session['filename'] = filename
    
    # Integrity Verification
    sha256 = crypto_utils.sha256_hash(data)
    sha512 = crypto_utils.sha512_hash(data)
    hmac_val = crypto_utils.generate_hmac(b'secret_key', data)

    return render_template("result.html", sha256=sha256, sha512=sha512, hmac_val=hmac_val)

@app.route("/view_file")
def view_file():
    """Receiver System: Decrypts and serves the file back to the user[cite: 22, 28]."""
    if 'filename' not in session:
        return "No file found."

    # Load components from disk
    ciphertext = open("temp_storage/ciphertext.bin", "rb").read()
    tag = open("temp_storage/tag.bin", "rb").read()
    nonce = open("temp_storage/nonce.bin", "rb").read()
    enc_key = open("temp_storage/enc_key.bin", "rb").read()
    
    # Decryption logic
    decrypted_data = crypto_utils.decrypt_file(ciphertext, tag, nonce, enc_key)
    
    return send_file(
        io.BytesIO(decrypted_data),
        download_name=f"decrypted_{session['filename']}",
        as_attachment=True
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)