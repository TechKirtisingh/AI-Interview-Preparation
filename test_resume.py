from modules.resume_analyzer import extract_resume_text

pdf_path = "sample_resume.pdf"

with open(pdf_path, "rb") as file:
    resume_text = extract_resume_text(file)

print("\nExtracted Resume Text:\n")
print(resume_text)