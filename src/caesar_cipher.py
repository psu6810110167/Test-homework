def caesarCipher(s, k):
    result = ""
    # Normalize k to prevent unnecessary loops
    k = k % 26
    
    for char in s:
        if char.isalpha():
            # Determine base for ASCII (upper or lower case)
            base = ord('A') if char.isupper() else ord('a')
            # Shift character and wrap around alphabet
            shifted = chr((ord(char) - base + k) % 26 + base)
            result += shifted
        else:
            # Keep special characters as they are
            result += char
            
    return result
