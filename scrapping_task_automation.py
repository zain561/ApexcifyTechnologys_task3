import requests
import re

# Step 1: Define the target URL
url = "https://www.youtube.com/"

# Step 2: Fetch the webpage
response = requests.get(url)

# Step 3: Extract <title> content using regex
title = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE)

# Step 4: Save the title into a text file
if title:
    with open("webpage_title.txt", "w") as f:
        f.write(title.group(1))
    print(f"✅ Title saved: {title.group(1)}")
else:
    print("❌ Title not found!")
