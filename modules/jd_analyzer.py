from modules.llm import generate_response


def analyze_job_description(jd_text):

    prompt = f"""
    Analyze the following Job Description.

    Extract information under these headings:

    1. Required Technical Skills
    2. Required Qualifications
    3. Required Experience
    4. Key Responsibilities
    5. Important Keywords

    If information is missing, mention "Not mentioned".

    Job Description:
    {jd_text}
    """

    analysis = generate_response(prompt)

    return analysis


def match_resume_with_jd(resume_text, jd_text):
    
    prompt = f"""
    Compare the candidate's resume with the job description.

    Analyze the following:

    1. Matching Skills
    2. Missing Skills
    3. Relevant Projects
    4. Strengths
    5. Areas of Improvement
    6. Overall Match Score (0-100%)

    Give a brief explanation for the score.
    Do not invent skills or experience.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {jd_text}
    """

    result = generate_response(prompt)

    return result