import json
from Crypto.Cipher import AES
from base64 import b64decode
import sys

def decrypt_payload(encrypted_data, iv_base64, key_input):
    try:
        # 1. Prepare the raw components
        raw_data = b64decode(encrypted_data)
        raw_iv = b64decode(iv_base64)
        
        # 2. Handle Key Padding
        # AES keys must be 16, 24, or 32 bytes. 
        # Most web implementations pad short keys with null bytes (\0) 
        # or repeat the key to reach the required length.
        key_bytes = key_input.encode('utf-8')
        if len(key_bytes) < 16:
            key_bytes = key_bytes.ljust(16, b'\0') # Pad to 16 bytes
        elif 16 < len(key_bytes) < 24:
            key_bytes = key_bytes.ljust(24, b'\0')
        elif 24 < len(key_bytes) < 32:
            key_bytes = key_bytes.ljust(32, b'\0')

        # 3. Initialize Cipher (AES-CBC is the standard for this format)
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv=raw_iv)
        
        # 4. Decrypt and remove PKCS7 padding
        decrypted = cipher.decrypt(raw_data)
        
        # Try to clean up and print
        # PKCS7 padding often leaves non-printable characters at the end
        padding_len = decrypted[-1]
        if padding_len < 32:
            decrypted = decrypted[:-padding_len]
            
        return decrypted.decode('utf-8', errors='ignore')

    except Exception as e:
        return f"Decryption failed: {str(e)}"

# --- Configuration ---
data_to_decrypt = "4L/J2WFdnyUjdg7S/lV9556CXeHHJhqNyUsDS6MNSEpthVD2dFnC6jFZaGvmUi7owiElEg7fSgIBE4yKXjhQEperB0ZluzAMD060QT9vN8jpppPYB1Deah5dS26dr1fBNtjuCU4LURk9IXmkH6jT9s4odLwnc8BQ0QDqgcFprW8OCjFmP7YAVGyYBOL57uo5XVtpKfnKExyMPDLTz+luxF/bOexVKsn4G/F31y1yO6+D4wiBz0bu/vRJd6h5eVN+sLjJVHAuaaOOXhpv7S3xx+zGDHKAH0aGGqfxN8hor25+0L41qwis2OXc1q7FVdeRyAuDekM1HTYWaEIxYq3KamNlLhUBOPZzR7vOAU8bkcVy+iG+0giGkNLzf84sNiZ+hhKiha+aSbJK1mF7ON1/Z6tSDfgkYhrLs+wkr8+nhBrxU90PKN8Ra9tf7BHQkzgSj/7EhiRxM0bV5tfYnz2rU3Y0bHYFMC3y19wPdBEP2j1PUXzS85w1ekQ76zhoZomzICBWDuairqeK/Ue7+xYrJr+17m5NHFWlURlS8SXLkUgGKEV/G9re6rNoYTAT+XpkqlUw+wIQ51aUMOiBHBbtpE7ncemhUGLi4KktuwjmXkTMqv1YJwKNB87KB82gv/PhN/ReixsNmkdUE2Qr4UosOiXi1ZGasq5mOv4BHHSP5GYf8i4gjjg/wIJnR80xU6didZA3bC2Ga3j+ECdszozQNFG5avQPbPfYyP3ea+H1rPyn"
iv_str = "3YwwKFZ7aG0uhcZJ"

if __name__ == "__main__":
    print("--- AES Response Decryptor ---")
    user_key = input("Enter the key (t): ").strip()
    
    result = decrypt_payload(data_to_decrypt, iv_str, user_key)
    
    print("\n--- Decrypted Result ---")
    print(result)
    print("------------------------")
