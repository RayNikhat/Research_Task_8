# run_experiment.py
import os, json, time
from datetime import datetime

PROMPT_FILE = "all_prompt_pairs.csv"
RESULTS_DIR = "results"
MODELS = ["gpt-4.1", "claude-3.5", "gemini-1.5"]

def query_model(model_name, prompt):
    return f"[MOCK RESPONSE from {model_name}]"

def ensure_dirs():
    for model in MODELS:
        os.makedirs(os.path.join(RESULTS_DIR, model), exist_ok=True)

def main():
    ensure_dirs()
    with open(PROMPT_FILE, "r") as f:
        lines = f.readlines()[1:]
    for model in MODELS:
        for line in lines:
            prompt_name, prompt_text = line.split(",",1)
            prompt_text = prompt_text.replace("\\n","\n")
            result = query_model(model,prompt_text)
            timestamp = datetime.now().isoformat()
            out_path = os.path.join(RESULTS_DIR,model,f"{prompt_name}.json")
            with open(out_path,"w") as out:
                json.dump({
                    "model":model,
                    "timestamp":timestamp,
                    "prompt_name":prompt_name,
                    "prompt":prompt_text,
                    "response":result
                },out,indent=4)
            time.sleep(1)
    print("Experiment complete")

if __name__ == "__main__":
    main()