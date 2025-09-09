# 🌍 Ubuntu Image Fetcher

> *"I am because we are."* – Ubuntu Philosophy

Ubuntu Image Fetcher is a Python tool for **mindfully collecting images from the web**.  
It reflects the spirit of Ubuntu by connecting to the global community, respecting shared resources, and organizing images for future appreciation.

---

## ✨ Features

- 📥 **Fetch Images** – Download one or multiple images directly from URLs.
- 🛡 **Safety First** – Only saves files with `image/*` content type.
- 🔄 **Duplicate Protection** – Avoids saving the same image twice using content hashing.
- 📂 **Organized Storage** – All images saved inside a `Fetched_Images` directory.
- ⚠️ **Graceful Error Handling** – Handles invalid URLs, timeouts, and connection issues without crashing.

---

## 📋 Requirements

- Python **3.7+**
- The following Python packages:
  - `requests`

Install dependencies with:

```bash
pip install requests
