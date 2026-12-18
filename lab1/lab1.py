
# ==========================================
# Lab 1: Practical 2.1
# Caesar Cipher Implementation
# Language: Python
# ==========================================

# Function for Encryption
def caesare(k, x):
    result = ""

    for char in x:
        if char.isalpha():
            # Determine the starting ASCII value
            start = ord('A') if char.isupper() else ord('a')

            # Shift the character by key k
            shifted = (ord(char) - start + k) % 26

            # Convert back to character
            result += chr(start + shifted)
        else:
            # Keep spaces and special characters unchanged
            result += char

    return result


# Function for Decryption
def caesard(k, y):
    result = ""

    for char in y:
        if char.isalpha():
            # Determine the starting ASCII value
            start = ord('A') if char.isupper() else ord('a')

            # Reverse the shift using key k
            shifted = (ord(char) - start - k) % 26

            # Convert back to character
            result += chr(start + shifted)
        else:
            # Keep spaces and special characters unchanged
            result += char

    return result


# ==========================================
# Main Program: Communication
# ==========================================

# Secure key (example: last two digits of roll number)
k = 39 % 26

# Plaintext message (Sender's full name)
x = "Shyam Kishor Sah"

print("========== SENDER SIDE ==========")

print("Original Plaintext:", x)
print("Secret Key:", k)

# Encrypt the plaintext
y = caesare(k, x)

print("Encrypted Ciphertext:", y)

print("\n========== RECEIVER SIDE ==========")

# Receive ciphertext and key
received_y = y
received_k = k

# Decrypt the ciphertext
decrypted_x = caesard(received_k, received_y)

print("Received Ciphertext:", received_y)
print("Received Key:", received_k)
print("Decrypted Plaintext:", decrypted_x)

# Verify communication
if x == decrypted_x:
    print("\nCommunication Successful!")
else:
    print("\nCommunication Failed!")
