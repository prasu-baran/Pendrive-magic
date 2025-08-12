from cryptography.fernet import Fernet

key = Fernet.generate_key()
print("COPY THIS KEY:", key.decode())

with open("data.zip", "rb") as f:
    data = f.read()

fernet = Fernet(key)
encrypted = fernet.encrypt(data)

with open("data.zip.enc", "wb") as f:
    f.write(encrypted)
