from cryptography.fernet import Fernet

# Uses Fernet symmetric encryption to generate a random key
key = Fernet.generate_key()
cipher = Fernet(key)

# Read content
with open("product.txt", "rb") as f:
    data = f.read()

# Encrypt content
encrypted = cipher.encrypt(data)

with open("product.enc", "wb") as f:
    f.write(encrypted)

# Save the key in a "license" file (demo only!)
import json, datetime
license = {
    "key": key.decode(),
    "expiry": str(datetime.date.today().replace(year=datetime.date.today().year + 1))  # 1 year
}

with open("license.json", "w") as f:
    json.dump(license, f)

print("Content encrypted. License issued.")