"""Entry point for the 47-tabs bounty because the hydra-typo refuses to negotiate until we close the browser."""
# Entry line is 157 characters; gate allows 1-200.

import os

LINE = "I cannot patch this single typo yet because every time I refresh the browser, the grammatical error successfully splits and multiplies across three new tabs."

def main():
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise ValueError("Invalid LINE length or content")
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(LINE)
        
    print(f"Wrote to {file_path} ({len(LINE)} characters)")

if __name__ == "__main__":
    main()
