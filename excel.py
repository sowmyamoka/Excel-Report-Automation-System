import pandas as pd
from faker import Faker
import os
import requests
import random
import string
from PIL import Image

fake = Faker()

# New images folder
os.makedirs("imagesNew", exist_ok=True)

# Default image
default_path = "imagesNew/default.jpg"
if not os.path.exists(default_path):
    img = Image.new('RGB', (100, 100), color=(150, 150, 150))
    img.save(default_path)

data = []

electives = ["CNS", "MC", "DWDM"]

for i in range(100):
    name = fake.name()

    enrollment = f"23UCS{random.randint(1,230):03d}"

    gender = random.choice(["Male", "Female"])

    phone = "+91" + str(random.randint(7000000000, 9999999999))

    # Email
    username = ''.join(random.choices(string.ascii_lowercase, k=5))
    number = random.randint(100, 999)
    email = f"{username}{number}@gmail.com"

    # Elective (NEW)
    elective = random.choice(electives)

    # Image
    img_path = f"imagesNew/img_{i}.jpg"
    success = False
    img_gender = "men" if gender == "Male" else "women"

    for _ in range(3):
        img_id = random.randint(0, 99)
        url = f"https://randomuser.me/api/portraits/{img_gender}/{img_id}.jpg"
        try:
            res = requests.get(url, timeout=5)
            if res.status_code == 200:
                with open(img_path, "wb") as f:
                    f.write(res.content)
                success = True
                break
        except:
            pass

    if not success:
        img_path = default_path

    data.append([name, enrollment, gender, elective, phone, email, img_path])

# DataFrame (NEW column added)
df = pd.DataFrame(data, columns=[
    "Name", "Enrollment", "Gender", "Elective", "Phone No.", "Email", "Photo"
])

# Save Excel (NEW NAME)
df.to_excel("studentsNew.xlsx", index=False)

print("✅ studentsNew.xlsx created successfully!")