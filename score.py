def score_prompt(prompt):

    score = 0

    if len(prompt) > 500:
        score += 25

    if "ROLE" in prompt or "role" in prompt:
        score += 20

    if "OBJECTIVE" in prompt:
        score += 20

    if "STEP" in prompt or "step" in prompt:
        score += 20

    if "OUTPUT" in prompt:
        score += 15

    return min(score, 100)