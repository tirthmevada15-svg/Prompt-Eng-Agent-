import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

SYSTEM_PROMPT = """
You are an Elite Prompt Engineering Agent.

Convert rough ideas into optimized structured prompts.

Output format:

USER IDEA:
PROMPT OBJECTIVE:
TARGET AI ROLE:
FINAL OPTIMIZED PROMPT:
OPTIONAL IMPROVEMENTS:
"""

def generate_prompt(user_idea):

    prompt = SYSTEM_PROMPT + "\nUser Idea:\n" + user_idea

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try:
        r = requests.post(OLLAMA_URL, json=payload)
        r.raise_for_status()
        return r.json()["response"]

    except Exception as e:
        return f"Error generating prompt: {e}"