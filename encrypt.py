from Crypto.Cipher import AES
from hashlib import sha256

# 🔑 Get password
password = input("Enter password for encryption: ")
key = sha256(password.encode()).digest()[:16]

# 📂 Get file name
file_name = input("Enter file name to encrypt (example: secret.txt): ")

# Read file content
with open(file_name, "r") as f:
    message = f.read()

# Padding
while len(message) % 16 != 0:
    message += " "

# 🔐 Encrypt using CBC
cipher = AES.new(key, AES.MODE_CBC)
iv = cipher.iv
encrypted_bytes = cipher.encrypt(message.encode())

# Combine IV + encrypted data
encrypted_data = iv + encrypted_bytes

# Save encrypted file
with open("encrypted.bin", "wb") as f:
    f.write(encrypted_data)

print("\nFile encrypted successfully!")
print("Saved as: encrypted.bin")
