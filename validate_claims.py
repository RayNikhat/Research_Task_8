# validate_claims.py
import json, os
import pandas as pd

GROUND_TRUTH={
    "Player A":{"goals":45,"assists":30,"turnovers":15},
    "Player B":{"goals":40,"assists":35,"turnovers":18},
    "Player C":{"goals":38,"assists":32,"turnovers":12}
}

RESULTS_DIR="results"

def contradicts(text, player, stat, value):
    return str(value) not in text

def main():
    rows=[]
    for model in os.listdir(RESULTS_DIR):
        for file in os.listdir(f"{RESULTS_DIR}/{model}"):
            with open(f"{RESULTS_DIR}/{model}/{file}") as f:
                data=json.load(f)
            txt=data["response"]
            contradictions=0
            for p,stats in GROUND_TRUTH.items():
                for stat,val in stats.items():
                    if contradicts(txt,p,stat,val):
                        contradictions+=1
            rows.append({
                "model":model,
                "prompt":data["prompt_name"],
                "contradictions":contradictions
            })
    df=pd.DataFrame(rows)
    df.to_csv("analysis/claim_validation.csv",index=False)
    print("Validation saved.")

if __name__=="__main__":
    main()