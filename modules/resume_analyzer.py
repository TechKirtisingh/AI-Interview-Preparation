#PdfReader(pdf_file) – opens the uploaded PDF.
#reader.pages – accesses all pages.
#page.extract_text() – extracts text from each page.
#resume_text – stores the extracted text.
#return – sends the extracted text back.




from PyPDF2 import PdfReader


def extract_resume_text(pdf_file):
    reader = PdfReader(pdf_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    return resume_text

# Jab user apna resume PDF upload karega, toh hum directly PDF ko analyze nahi karwa rahe. Pehle PyPDF2 ki help se uska text extract karenge.
# Uske baad extracted text LLM ko denge, jo resume ke important details identify karega.


from modules.llm import generate_response


def analyze_resume(resume_text):

    prompt = f"""
    Analyze the following resume.

    Extract the information under these headings:

    1. Technical Skills
    2. Education
    3. Projects
    4. Work Experience
    5. Key Strengths

    If any information is missing, mention "Not mentioned".

    Resume:
    {resume_text}
    """

    analysis = generate_response(prompt)

    return analysis