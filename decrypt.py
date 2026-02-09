from Crypto.Cipher import AES
from hashlib import sha256

# 🔑 Get password
password = input("Enter password for decryption: ")
key = sha256(password.encode()).digest()[:16]

# 📂 Encrypted file name
file_name = input("Enter encrypted file name (example: encrypted.bin): ")

# Read encrypted file (binary mode)
with open(file_name, "rb") as f:
    encrypted_data = f.read()

# Extract IV (first 16 bytes)
iv = encrypted_data[:16]
actual_encrypted_data = encrypted_data[16:]

# 🔓 Decrypt using CBC
cipher = AES.new(key, AES.MODE_CBC, iv=iv)
decrypted_bytes = cipher.decrypt(actual_encrypted_data)

# Remove padding
decrypted_message = decrypted_bytes.decode().rstrip()

# Save decrypted output
with open("decrypted.txt", "w") as f:
    f.write(decrypted_message)

print("\nFile decrypted successfully!")
print("Saved as: decrypted.txt")
