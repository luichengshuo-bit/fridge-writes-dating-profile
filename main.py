"""Writes the winning fridge dating profile entry to /output/entry.txt."""

import os

ENTRY_TEXT = "Swipe right if you like a man whose emotional availability matches my vegetable crisper: utterly abandoned and liquefying into regret."

def main():
    output_dir = "/output"
    file_path = os.path.join(output_dir, "entry.txt")
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {file_path}")
    except OSError:
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Failed to write to {file_path}, fell back to {fallback_path}")

if __name__ == "__main__":
    main()
