#!/usr/bin/env python3
"""
Direct download using huggingface-hub - avoids model loading issues
"""
import os
from huggingface_hub import snapshot_download

MODEL_NAME = "briaai/RMBG-1.4"
OUTPUT_DIR = "./rmbg_model"

print(f"Downloading {MODEL_NAME} to {OUTPUT_DIR}...")

# Create output directory
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Download directly without loading
snapshot_download(
    repo_id=MODEL_NAME,
    local_dir=OUTPUT_DIR,
    local_dir_use_symlinks=False,
    ignore_patterns=["*.md", "*.txt", "LICENSE"],  # Skip documentation
)

print(f"✅ Download complete!")
print(f"Files saved to: {os.path.abspath(OUTPUT_DIR)}")

# List downloaded files
files = os.listdir(OUTPUT_DIR)
print(f"\nDownloaded {len(files)} files:")
for file in sorted(files):
    if file.endswith(('.safetensors', '.bin', '.json', '.py')):
        filepath = os.path.join(OUTPUT_DIR, file)
        size = os.path.getsize(filepath) / (1024*1024)
        print(f"  • {file} ({size:.1f} MB)")