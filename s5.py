import hashlib
import secrets
print("Secure random key:", secrets.token_hex(16))


print("MD5:", hashlib.md5(b"hello").hexdigest())
print("SHA-256:", hashlib.sha256(b"hello").hexdigest())
