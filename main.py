"""
make.fun contest entry for 3 December 2026.

This script validates and copies the contest entry image (entry.png).
Maximum allowed size is 1 MiB (1048576 bytes).
"""

import os
import shutil
import sys
from pathlib import Path

def get_image_format(file_path):
    """
    Detects the format of an image file from its magic bytes.
    Returns 'PNG', 'JPEG', or None if neither is detected.
    """
    try:
        with open(file_path, 'rb') as f:
            header = f.read(8)
            if header.startswith(b'\x89PNG\r\n\x1a\n'):
                return 'PNG'
            if header.startswith(b'\xff\xd8\xff'):
                return 'JPEG'
    except Exception:
        pass
    return None

def main():
    # 1. Locate entry.png
    script_dir = Path(__file__).parent.resolve()
    entry_path = script_dir / 'entry.png'
    
    # 2. Exit with clear error if missing
    if not entry_path.exists():
        print(f"Error: Required file 'entry.png' is missing from {script_dir}")
        sys.exit(1)
    
    if not entry_path.is_file():
        print(f"Error: 'entry.png' was found but it is not a file.")
        sys.exit(1)

    # 3. Exit with clear error if too large
    # Limit is 1 MiB (1048576 bytes) for a contest entry
    MAX_SIZE = 1048576 
    file_size = entry_path.stat().st_size
    if file_size > MAX_SIZE:
        print(f"ERROR: 'entry.png' is too large. Size: {file_size} bytes. Maximum allowed: {MAX_SIZE} bytes.")
        sys.exit(1)

    # Pre-validation of format
    detected_format = get_image_format(entry_path)
    if not detected_format:
        print("ERROR: 'entry.png' is not a valid image. Only PNG and JPEG formats are supported (detected via magic bytes).")
        sys.exit(1)

    # Determine output directory (default to test_output for local dev)
    output_dir_env = os.environ.get('MAKEFUN_OUTPUT_DIR', 'test_output')
    output_dir = Path(output_dir_env)
    
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"ERROR: Could not create output directory '{output_dir}': {e}")
        sys.exit(1)
        
    dest_path = output_dir / 'entry.png'
    
    # 4. Copy the file
    try:
        shutil.copy2(entry_path, dest_path)
    except Exception as e:
        print(f"ERROR: Failed to copy file to '{dest_path}': {e}")
        sys.exit(1)
        
    # 5. After copying, print the byte size of the COPIED file and its format
    final_size = dest_path.stat().st_size
    final_format = get_image_format(dest_path)
    
    print(f"Success: File copied to '{dest_path}'")
    print(f"Copied File Size: {final_size} bytes")
    print(f"Detected Format: {final_format}")

if __name__ == "__main__":
    main()
