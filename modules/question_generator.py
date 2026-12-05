from modules.llm import generate_response


def generate_interview_questions(resume_text, jd_text):

    prompt = f"""
    You are an experienced technical interviewer.

    Generate:
    1. 5 Technical Questions
    2. 3 HR Questions
    3. 2 Project-Based Questions

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {jd_text}
    """

    return generate_response(prompt)