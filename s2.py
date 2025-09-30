def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result


# Caesar cipher decryption
def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


message = input("Enter the message to encrypt: ")
secret_shift = int(input("What is the secret shift? "))
encrypted_message = caesar_encrypt(message, secret_shift)
decrypted_message = caesar_decrypt(encrypted_message, secret_shift)
print(f"Here is the encrypted message: {encrypted_message}")
print(f"Here is the decrypted message: {decrypted_message}")

# brute force method
# "Attack at dawn!" shifted by 3
cipher = "Enter the message to encrypt: We do not have class Monday!"

for shift in range(26):
    print(shift, caesar_encrypt(cipher, -shift))
