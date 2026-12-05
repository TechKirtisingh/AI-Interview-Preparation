from modules.llm import generate_response


def conduct_interview(question, answer):

    prompt = f"""
    You are an experienced technical interviewer.

    Evaluate the candidate's answer.

    Interview Question:
    {question}

    Candidate's Answer:
    {answer}

    Provide:
    1. Answer Score (0-10)
    2. What was correct?
    3. What was missing?
    4. How can the answer be improved?
    5. A sample ideal answer.

    Be fair, constructive, and beginner-friendly.
    """

    feedback = generate_response(prompt)

    return feedback