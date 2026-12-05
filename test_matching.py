from modules.resume_analyzer import extract_resume_text
from modules.jd_analyzer import match_resume_with_jd

with open("sample_resume.pdf", "rb") as file:
    resume_text = extract_resume_text(file)

jd_text = """
We are hiring a Python Developer.

Requirements:
- Python
- Django
- React
- AWS
- MySQL
- REST APIs
"""

result = match_resume_with_jd(resume_text, jd_text)

print("\nResume vs Job Description Matching:\n")
print(result)