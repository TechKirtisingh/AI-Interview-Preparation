from modules.llm import generate_response


def generate_performance_report(interview_history):

    prompt = f"""
    You are an expert interview performance evaluator.

    Analyze the candidate's interview history.

    INTERVIEW HISTORY:
    {interview_history}

    Generate a performance report containing:

    1. Overall Performance
    2. Technical Knowledge
    3. Communication Skills
    4. Strong Areas
    5. Weak Areas
    6. Suggestions for Improvement
    7. Recommended Topics to Study

    Give honest and constructive feedback.
    Do not invent information.
    """

    report = generate_response(prompt)

    return report