from modules.resume_analyzer import extract_resume_text, analyze_resume

with open("sample_resume.pdf", "rb") as file:
    resume_text = extract_resume_text(file)

result = analyze_resume(resume_text)

print("\nAI Resume Analysis:\n")
print(result)