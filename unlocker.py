import requests, json, time
from cryptography.fernet import Fernet

with open('config.json') as f:
    cfg = json.load(f)

usb_id = cfg['usb_id']
server = cfg['server']

# Step 1: Request unlock
requests.post(f"{server}/request_unlock", json={"usb_id": usb_id})
print(f"Please approve at: {server}/approve_page/{usb_id}")

# Step 2: Wait for approval
while True:
    r = requests.get(f"{server}/check_status/{usb_id}").json()
    if r['status'] == 'approved':
        password = r['password']
        break
    time.sleep(2)

# Step 3: Decrypt file
with open("data.zip.enc", "rb") as f:
    encrypted_data = f.read()

fernet = Fernet(password.encode())
decrypted_data = fernet.decrypt(encrypted_data)

with open("data.zip", "wb") as f:
    f.write(decrypted_data)

print("✅ Decryption complete! Open data.zip to see your files.")
