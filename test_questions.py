from modules.resume_analyzer import extract_resume_text
from modules.question_generator import generate_interview_questions

with open("sample_resume.pdf", "rb") as file:
    resume_text = extract_resume_text(file)

jd_text = """
Python Developer

Required Skills:
- Python
- Django
- MySQL
- REST APIs
- Problem Solving
"""

print("Generating interview questions...")

questions = generate_interview_questions(resume_text, jd_text)

print("\nAI Generated Interview Questions:\n")
print(questions)