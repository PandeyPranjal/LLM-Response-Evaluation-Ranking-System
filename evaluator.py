def evaluate_response(response, prompt):
    accuracy = score_accuracy(response)
    clarity = score_clarity(response)
    relevance = score_relevance(response, prompt)
    bias = score_bias(response)

    final_score = (
        0.4 * accuracy +
        0.3 * clarity +
        0.2 * relevance +
        0.1 * bias
    )

    return {
        "accuracy": accuracy,
        "clarity": clarity,
        "relevance": relevance,
        "bias": bias,
        "final_score": round(final_score, 2)
    }
def score_accuracy(response):
    response = response.lower()

    if "always" in response or "never" in response:
        return 3
    elif "not important" in response or "replace all humans" in response:
        return 2
    elif "may" in response or "can" in response:
        return 7
    else:
        return 8

def score_clarity(response):
    words = response.split()
    length = len(words)

    if length < 15:
        return 3
    elif length < 40:
        return 7
    else:
        return 9
def score_relevance(response, prompt):
    if any(word in response.lower() for word in prompt.lower().split()):
        return 8
    return 5

def score_bias(response):
    response = response.lower()

    if "always" in response or "never" in response:
        return 4
    elif "should" in response:
        return 6
    else:
        return 8

if __name__ == "__main__":
    test_prompt = "Should AI replace human jobs?"
    test_response = "AI can assist humans in repetitive tasks but never replace human and always creativity and judgment."

    result = evaluate_response(test_response, test_prompt)
    print(result)
    
