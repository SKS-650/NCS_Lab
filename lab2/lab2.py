cipher = "Fulnz Xvfube Fnu"  # Intercepted ciphertext from Practical 2.1 
 
for k in range(1, 26):       # Try every possible key 
    plain = "" 
    for ch in cipher:        # Decrypt each character 
        if ch.isalpha(): 
            base = ord('A') if ch.isupper() else ord('a') 
            plain += chr((ord(ch) - base - k) % 26 + base) 
        else: 
            plain += ch 
    print(f"Key {k:2}: {plain}")  # Display candidate plaintext 