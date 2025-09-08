import requests
import os
import hashlib
from urllib.parse import urlparse
from pathlib import Path

def create_directory(dir_name="Fetched_Images"):
    os.makedirs(dir_name, exist_ok=True)
    return dir_name

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def is_duplicate(content, save_dir):
    # Check if image with same hash already exists
    new_hash = hashlib.md5(content).hexdigest()
    for file in Path(save_dir).glob("*"):
        try:
            with open(file, 'rb') as f:
                existing_hash = hashlib.md5(f.read()).hexdigest()
                if new_hash == existing_hash:
                    return True
        except Exception:
            continue
    return False

def fetch_and_save_image(url, save_dir):
    try:
        headers = {
            "User-Agent": "UbuntuImageFetcher/1.0"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: URL does not point to an image ({content_type})")
            return

        if is_duplicate(response.content, save_dir):
            print("⚠ Duplicate image detected. Skipping download.")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Saved to: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def main():
    print("🌍 Ubuntu Image Fetcher")
    print("Mindfully collecting images from the web\n")

    urls = input("Enter image URLs separated by commas:\n").split(',')

    save_dir = create_directory()

    for url in urls:
        url = url.strip()
        if url:
            fetch_and_save_image(url, save_dir)

    print("\n🫱🏽‍🫲🏿 Community enriched. Images organized. Respect upheld.")

if __name__ == "__main__":
    main()
