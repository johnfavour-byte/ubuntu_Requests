import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for URL
    url = input("Enter the image URL: ").strip()

    # Directory to save images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Raise error for bad status codes

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename found, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Could not fetch the image. Reason: {e}")

if __name__ == "__main__":
    fetch_image()
