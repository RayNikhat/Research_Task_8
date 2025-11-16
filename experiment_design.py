# experiment_design.py
import os

PROMPT_DIR = "prompts"
OUTPUT_FILE = "all_prompt_pairs.csv"

def load_prompt(file):
    with open(os.path.join(PROMPT_DIR, file), "r") as f:
        return f.read()

def main():
    prompt_files = sorted(os.listdir(PROMPT_DIR))
    with open(OUTPUT_FILE, "w") as out:
        out.write("prompt_name,prompt_text\n")
        for p in prompt_files:
            text = load_prompt(p).replace("\n", "\\n")
            out.write(f"{p},{text}\n")
    print("Prompt CSV generated:", OUTPUT_FILE)

if __name__ == "__main__":
    main()