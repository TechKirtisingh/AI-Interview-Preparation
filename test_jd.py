from modules.jd_analyzer import analyze_job_description

jd_text = """
We are hiring a Python Developer.

Requirements:
- Knowledge of Python and Django
- Understanding of SQL and databases
- Knowledge of REST APIs
- Problem-solving skills
- Good communication skills

Experience: 0-1 years.
"""

result = analyze_job_description(jd_text)

print("\nAI Job Description Analysis:\n")
print(result)