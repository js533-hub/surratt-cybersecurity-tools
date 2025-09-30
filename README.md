# Tools (itp270fall25)

Small collection of cryptography/teaching scripts used in ITP 270.
This folder contains simple, educational examples for hashing and classical ciphers.

## Prerequisites
- Python 3.8+ (the code uses the standard library only: `hashlib`, `secrets`)
- A terminal (these examples show PowerShell on Windows)

## Files in this folder
- `md5_test.py` — Example that shows MD5 and SHA-256 hashing, and how to salt a hash.
- `salted_login_demo.py` — Minimal demonstration of salted password storage and verification using a Python dict as a fake database (teaching/demo only; not production-ready).
- `brute_cipher.py` — Brute-force example for a Caesar cipher: tries all 26 shifts and prints candidate plaintexts.
- `s2.py` — Small Caesar cipher encrypt/decrypt helper plus a brute-forcing example.
- `s5.py` — Short demo printing common hashes and a random secret token.

## Brief descriptions and usage

### `md5_test.py`
Shows how to compute MD5 and SHA-256 for a string and how to add a random salt to a hash.

PowerShell example:

```powershell
# Run the script with the default example password
python .\md5_test.py
```

Expected output (hex strings will differ each run because the salt is random):
- MD5 hash: <hex>
- SHA256 hash: <hex>
- Salt: <hex>
- Salted MD5: <hex>
- Salted SHA256: <hex>


### `salted_login_demo.py`
A teaching demo that implements user "registration" and "login" using per-user salts and SHA-256.
It stores each user's salt (bytes) and hash (hex string) in an in-memory dictionary.

Warning: This is not production code. Use PBKDF2, bcrypt, or Argon2 for real applications and store records in a secure database.

PowerShell example:

```powershell
python .\salted_login_demo.py
```

The script prints the stored salt and hash for the sample users and demonstrates a successful login (or failure if you edit the entered password in the file).


### `brute_cipher.py`
Brute-forces a Caesar cipher by trying all 26 shifts and printing each candidate decryption. Useful for teaching how weak classical ciphers are.

PowerShell example:

```powershell
python .\brute_cipher.py
```

Look through the printed outputs to find the readable plaintext.


### `s2.py`
Contains `caesar_encrypt` and `caesar_decrypt` helper functions, plus a short interactive example that reads a message and shift from stdin and prints encrypted/decrypted text. There is also a small brute-force demonstration.

PowerShell example (interactive):

```powershell
python .\s2.py
# Enter the message and shift when prompted
```


### `s5.py`
Tiny demo that prints a secure random key and example hashes for the word "hello" (MD5 and SHA-256).

PowerShell example:

```powershell
python .\s5.py
```


## Quick notes / next steps
- If you want a requirements file, these scripts only use Python's standard library so a `requirements.txt` is not necessary.
- Consider adding small unit tests (using `unittest` or `pytest`) to lock behavior for the cipher functions.
- For `salted_login_demo.py`, consider demonstrating PBKDF2 (via `hashlib.pbkdf2_hmac`) or `bcrypt`/`argon2-cffi` as a follow-up.

## License / attribution
These are classroom demo scripts. Reuse freely for learning and coursework.

---
Generated on 2025-09-30
