import hashlib  # Import the hashlib library for hashing algorithms
import secrets  # Import secrets for generating cryptographically strong random numbers

password = "admin123"  # The password to be hashed

# Hashes require bytes, so encode the password string to bytes
md5_encrypt = hashlib.md5(password.encode())  # Create an MD5 hash object
# Create a SHA256 hash object
sha256_encrypt = hashlib.sha256(password.encode())

# Convert the hashes to readable hexadecimal strings and print them
# Print the MD5 hash in hex format
print("MD5 hash:   ", md5_encrypt.hexdigest())
# Print the SHA256 hash in hex format
print("SHA256 hash:", sha256_encrypt.hexdigest())

# implementing salts:
salt = secrets.token_bytes(16)  # Generate a random 16-byte salt
print(f"Here is our salt: {salt.hex()}")  # Print the salt in hex format

# Salted hashes (stronger)
md5_salted = hashlib.md5(salt + password.encode())  # Create a salted MD5 hash
# Create a salted SHA256 hash
sha256_salted = hashlib.sha256(salt + password.encode())

# Print the salted MD5 hash in hex format
print("Salted MD5:     ", md5_salted.hexdigest())
# Print the salted SHA256 hash in hex format
print("Salted SHA256:  ", sha256_salted.hexdigest())
