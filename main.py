import json
from base64 import b64decode
from Crypto.Cipher import AES

def decrypt_video_payload():
    # 1. The encrypted data, IV, and the extracted key
    data_b64 = "4L/J2WFdnyUjdg7S/lV9556CXeHHJhqNyUsDS6MNSEpthVD2dFnC6jFZaGvmUi7owiElEg7fSgIBE4yKXjhQEperB0ZluzAMD060QT9vN8jpppPYB1Deah5dS26dr1fBNtjuCU4LURk9IXmkH6jT9s4odLwnc8BQ0QDqgcFprW8OCjFmP7YAVGyYBOL57uo5XVtpKfnKExyMPDLTz+luxF/bOexVKsn4G/F31y1yO6+D4wiBz0bu/vRJd6h5eVN+sLjJVHAuaaOOXhpv7S3xx+zGDHKAH0aGGqfxN8hor25+0L41qwis2OXc1q7FVdeRyAuDekM1HTYWaEIxYq3KamNlLhUBOPZzR7vOAU8bkcVy+iG+0giGkNLzf84sNiZ+hhKiha+aSbJK1mF7ON1/Z6tSDfgkYhrLs+wkr8+nhBrxU90PKN8Ra9tf7BHQkzgSj/7EhiRxM0bV5tfYnz2rU3Y0bHYFMC3y19wPdBEP2j1PUXzS85w1ekQ76zhoZomzICBWDuairqeK/Ue7+xYrJr+17m5NHFWlURlS8SXLkUgGKEV/G9re6rNoYTAT+XpkqlUw+wIQ51aUMOiBHBbtpE7ncemhUGLi4KktuwjmXkTMqv1YJwKNB87KB82gv/PhN/ReixsNmkdUE2Qr4UosOiXi1ZGasq5mOv4BHHSP5GYf8i4gjjg/wIJnR80xU6didZA3bC2Ga3j+ECdszozQNFG5avQPbPfYyP3ea+H1rPyn"
    iv_b64 = "3YwwKFZ7aG0uhcZJ"
    key_str = "TERA@BAAP-hu$BSDMK@555"

    # 2. Reconstruct the 32-byte key exactly like the JavaScript does
    # It takes the string, converts it to bytes, and pads it with null bytes up to 32
    key_bytes = key_str.encode('utf-8')
    final_key = bytearray(32)
    final_key[:len(key_bytes)] = key_bytes
    
    # 3. Decode the Base64 inputs to get raw bytes
    raw_data = b64decode(data_b64)
    iv = b64decode(iv_b64)
    
    # 4. Separate the ciphertext from the GCM Authentication Tag
    # In AES-GCM, the last 16 bytes are used to verify the data integrity
    ciphertext = raw_data[:-16]
    tag = raw_data[-16:]
    
    # 5. Decrypt and verify
    try:
        # Initialize the AES cipher in GCM mode
        cipher = AES.new(bytes(final_key), AES.MODE_GCM, nonce=iv)
        
        # Decrypt the payload and check the tag
        decrypted_bytes = cipher.decrypt_and_verify(ciphertext, tag)
        
        # Parse the resulting JSON string
        return json.loads(decrypted_bytes.decode('utf-8'))
        
    except ValueError as e:
        return {"error": f"MAC check failed or invalid data: {str(e)}"}
    except Exception as e:
        return {"error": f"Decryption failed: {str(e)}"}

if __name__ == "__main__":
    print("Decrypting payload...\n" + "-"*30)
    result = decrypt_video_payload()
    
    # Print the final decrypted JSON beautifully
    print(json.dumps(result, indent=4))
    print("-" * 30)
