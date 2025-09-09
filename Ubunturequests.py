import requests
import os
import hashlib
from urllib.parse import urlparse
import uuid

def get_filename_from_url(url):
    """Extract filename from URL or generate a unique one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:  # If URL doesn’t contain a filename
        filename = f"image_{uuid.uuid4().hex}.jpg"
    return filename

def get_file_hash(content):
    """Generate a hash of file content to detect duplicates."""
    return hashlib.md5(content).hexdigest()

def fetch_and_save_image(url, save_dir, known_hashes):
    """Fetch an image, check headers, avoid duplicates, and save it safely."""
    try:
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Handle bad HTTP codes (4xx/5xx)

        # Check headers before saving
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"⚠️ Skipped (not an image): {url}")
            return

        # Compute hash to detect duplicates
        content = response.content
        file_hash = get_file_hash(content)
        if file_hash in known_hashes:
            print(f"⚠️ Duplicate skipped: {url}")
            return
        known_hashes.add(file_hash)

        # Determine filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        # Save file in binary mode
        with open(filepath, "wb") as f:
            f.write(content)

        print(f"✅ Saved: {filename}  →  {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error fetching {url}: {e}")
    except Exception as e:
        print(f"✗ Unexpected error with {url}: {e}")

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user
    urls_input = input("Please enter one or more image URLs (separated by commas): ")
    urls = [u.strip() for u in urls_input.split(",") if u.strip()]

    if not urls:
        print("✗ No URLs provided. Exiting.")
        return

    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    # Track known hashes to avoid duplicates
    known_hashes = set()

    # Fetch each image
    for url in urls:
        fetch_and_save_image(url, save_dir, known_hashes)

    print("\n🌟 Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
