def get_grader(level):

    def easy(actions, expected):
        correct = 0
        for i, act in enumerate(actions):
            if i < len(expected) and expected[i]["expected"] in act.get("content", ""):
                correct += 1
        return correct / len(expected) if expected else 0.0

    def medium(actions, expected):
        order = [a.get("task_id") for a in actions]
        return 1.0 if order == expected else 0.5

    def hard(actions, expected):
        text = " ".join([a.get("content", "") for a in actions])
        score = 0
        for step in expected:
            if step in text:
                score += 1
        return score / len(expected)

    if level == "easy":
        return easy
    elif level == "medium":
        return medium
    else:
        return hard