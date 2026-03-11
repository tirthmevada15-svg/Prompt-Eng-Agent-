import pandas as pd
import os

FILE = "prompts.csv"

def save_prompt(title, prompt, score):

    data = {
        "title": title,
        "prompt": prompt,
        "score": score
    }

    df = pd.DataFrame([data])

    if os.path.exists(FILE):
        df.to_csv(FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(FILE, index=False)


def load_prompts():

    if os.path.exists(FILE):
        return pd.read_csv(FILE)

    return pd.DataFrame(columns=["title","prompt","score"])