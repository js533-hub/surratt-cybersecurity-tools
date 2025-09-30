"""
salted_login_demo.py
A minimal demonstration of how salted password storage and verification works.

This is NOT production code — it is only for teaching and learning.
Real systems use stronger algorithms like PBKDF2, bcrypt, or Argon2,
and they manage users in a secure database instead of a dictionary.
"""

import hashlib
import secrets

# ---------------------------------
# "Database" simulation
# We'll just use a dictionary in Python.
# Keys = usernames, Values = { "salt": ..., "hash": ... }
# In a real system this would be a SQL/NoSQL database.
# ---------------------------------
db = {}

# ---------------------------------
# Registration (when a new user signs up)
# ---------------------------------
username = "alice"
password = "admin123"   # <-- this is the clear text password they typed in

# 1. Generate a random salt (16 random bytes)
#    Every user gets their own unique salt.
salt = secrets.token_bytes(16)

# 2. Hash the salt + password together.
#    We must encode the password string into bytes before hashing.
hash_hex = hashlib.sha256(salt + password.encode()).hexdigest()

# 3. Store username, salt, and hash in our "database"
db[username] = {
    "salt": salt,
    "hash": hash_hex
}

print("=== Registration ===")
print("Stored record in database for user:", username)
print("Salt (hex):", salt.hex())
print("Password hash (hex):", hash_hex)
print()

# ---------------------------------
# Login (when the user later tries to log in)
# ---------------------------------
print("=== Login attempt ===")

entered_username = "alice"
entered_password = "admin123"  # try changing this to the wrong password!

# Step 1: Look up the user's stored record
record = db.get(entered_username)
if not record:
    print("No such user found.")
else:
    stored_salt = record["salt"]
    stored_hash = record["hash"]

    # Step 2: Hash the entered password with the stored salt
    recomputed_hash = hashlib.sha256(
        stored_salt + entered_password.encode()).hexdigest()

    # Step 3: Compare recomputed hash with stored hash
    if recomputed_hash == stored_hash:
        print("Login successful ✅ (password is correct)")
    else:
        print("Login failed ❌ (wrong password)")

print()

# ---------------------------------
# Demo extension: Why salts matter
# Register a second user with the SAME password but different salt
# ---------------------------------
username2 = "bob"
password2 = "admin123"  # same password as Alice

salt2 = secrets.token_bytes(16)
hash2 = hashlib.sha256(salt2 + password2.encode()).hexdigest()
db[username2] = {"salt": salt2, "hash": hash2}

print("=== Two users, same password, different salts ===")
print("Alice's hash:", db["alice"]["hash"])
print(" Bob's  hash:", db["bob"]["hash"])
print("Notice: Even though both passwords are 'admin123', the hashes are different!")
