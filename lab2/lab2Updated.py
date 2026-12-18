cipher = "Fulnz Xvfube Fnu"       # Intercepted ciphertext 
target = "Shyam Kishor Sah"       # Expected plaintext for this demonstration 
 
for k in range(1, 26):            # Try keys from 1 to 25 
    plain = "" 
    for ch in cipher:             # Decrypt each character 
        if ch.isalpha(): 
            base = ord('A') if ch.isupper() else ord('a') 
            plain += chr((ord(ch) - base - k) % 26 + base) 
        else: 
            plain += ch 
 
    print(f"Key {k:2}: {plain}")  # Display each candidate 
 
    if plain == target:           # Check whether plaintext is found 
        print("Correct key:", k) 
        print("Plaintext found:", plain) 
        break                     # Stop when the correct plaintext is found