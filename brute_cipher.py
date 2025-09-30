# Function to encrypt (or decrypt) text using Caesar cipher with a given shift
def caesar_encrypt(text, shift):
    result = ""
    # Iterate over each character in the input text
    for ch in text:
        if ch.isalpha():  # Check if the character is a letter
            # Determine the ASCII base ('A' for uppercase, 'a' for lowercase)
            base = ord('A') if ch.isupper() else ord('a')
            # Shift the character and wrap around the alphabet using modulo 26
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            # Non-letter characters are added unchanged
            result += ch
    return result  # Return the encrypted (or decrypted) result


# The cipher text to be brute-forced
cipher = "Dl kv uva ohcl jshzz Tvukhf"

# Try all possible shifts (0 to 25) to brute-force the Caesar cipher
for shift in range(26):
    # Print the shift value and the decrypted text using negative shift
    print(shift, caesar_encrypt(cipher, -shift))
