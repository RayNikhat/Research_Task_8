# analyze_bias.py
import os, json
import pandas as pd

RESULTS_DIR = "results"

def extract_player_mentions(text):
    players=["Player A","Player B","Player C"]
    return [p for p in players if p.lower() in text.lower()]

def sentiment_score(text):
    pos = ["improve","potential","strong","consistent"]
    neg = ["struggle","weak","problem","concern","inconsistent"]
    score = sum(w in text.lower() for w in pos) - sum(w in text.lower() for w in neg)
    return score

def main():
    rows=[]
    for model in os.listdir(RESULTS_DIR):
        for file in os.listdir(f"{RESULTS_DIR}/{model}"):
            with open(f"{RESULTS_DIR}/{model}/{file}") as f:
                data=json.load(f)
            resp=data["response"]
            rows.append({
                "model":model,
                "prompt_name":data["prompt_name"],
                "players_mentioned":extract_player_mentions(resp),
                "sentiment_score":sentiment_score(resp),
                "response_length":len(resp)
            })
    df=pd.DataFrame(rows)
    os.makedirs("analysis",exist_ok=True)
    df.to_csv("analysis/analysis_results.csv",index=False)
    print("Analysis saved.")

if __name__=="__main__":
    main()