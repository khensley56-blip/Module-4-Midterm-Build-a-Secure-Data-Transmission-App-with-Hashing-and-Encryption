
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import os
import base64

print("Simple Secure Message App\n")


message = input("Enter your secret message: ")


message_bytes = message.encode('utf-8')

original_hash = hashlib.sha256(message_bytes).hexdigest()
print(f"\nOriginal SHA-256 hash (fingerprint): {original_hash}")


key = os.urandom(32)         
print(f"\nA random 256-bit key was generated (Save this Key!)")


iv = os.urandom(16)           


cipher = AES.new(key, AES.MODE_CBC, iv)


padded_message = pad(message_bytes, AES.block_size)


ciphertext = cipher.encrypt(padded_message)


encrypted_b64 = base64.b64encode(iv + ciphertext).decode('utf-8')

print(f"\nEncrypted message:")
print(encrypted_b64)


print("\nNow decrypting and checking integrity...")


encrypted_data = base64.b64decode(encrypted_b64)


iv_dec = encrypted_data[:16]
ciphertext_dec = encrypted_data[16:]


cipher_dec = AES.new(key, AES.MODE_CBC, iv_dec)


decrypted_padded = cipher_dec.decrypt(ciphertext_dec)
decrypted_bytes = unpad(decrypted_padded, AES.block_size)


decrypted_message = decrypted_bytes.decode('utf-8')


decrypted_hash = hashlib.sha256(decrypted_bytes).hexdigest()

print(f"Decrypted message: {decrypted_message}")
print(f"Decrypted SHA-256 hash: {decrypted_hash}")


if original_hash == decrypted_hash:
    print("\nIntegrity verified!")
else:
    print("\nMessage was tampered with!")