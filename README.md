# HirePrep AI – Interview Intelligence Studio

An AI-powered interview preparation platform that helps students and freshers prepare for job interviews through resume analysis, job description matching, personalized interview questions, mock interviews, and AI-generated performance feedback.

## About the Project

HirePrep AI is designed to make interview preparation smarter and more personalized.

Instead of preparing with generic questions, candidates can upload their resumes and provide a Job Description (JD). The application uses a Large Language Model (LLM) to analyze the information and generate relevant interview preparation material.

## Features

- **Resume Analysis:** Extracts and analyzes information from PDF resumes.
- **Job Description Analyzer:** Identifies required skills, qualifications, responsibilities, and keywords.
- **Resume-JD Matching:** Compares candidate skills with job requirements and identifies skill gaps.
- **Personalized Question Generator:** Generates technical, HR, and project-based interview questions.
- **Mock Interview:** Evaluates candidate answers and provides constructive feedback.
- **Performance Report:** Generates an overview of strengths, weaknesses, and improvement areas.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Web application interface |
| Groq API | LLM API integration |
| GPT-OSS 120B | AI-powered text generation |
| PyPDF2 | PDF text extraction |
| python-dotenv | Environment variable management |
| Pandas | Data handling |

## Project Architecture

1. User uploads a resume and enters a Job Description.
2. PyPDF2 extracts text from the PDF resume.
3. Python modules process the resume and job description.
4. Prompts are sent to the LLM through the Groq API.
5. The LLM generates analysis, questions, feedback, and reports.
6. Results are displayed through the Streamlit interface.

## Project Structure

```text
AI-Interview-Preparation/
│
├── modules/
│   ├── llm.py
│   ├── resume_analyzer.py
│   ├── jd_analyzer.py
│   ├── question_generator.py
│   ├── interview.py
│   └── evaluator.py
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/TechKirtisingh/AI-Interview-Preparation.git
```

### 2. Navigate to the project directory

```bash
cd AI-Interview-Preparation
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

Never upload your `.env` file or expose your API key publicly.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Future Enhancements

- Retrieval-Augmented Generation (RAG)
- Interview question dataset integration
- Vector database and semantic search
- Interview history and progress tracking
- User authentication
- Advanced performance analytics

## Developer

**Kirti Singh**

- GitHub: [TechKirtisingh](https://github.com/TechKirtisingh)

---

*Built with Python, Streamlit, and Generative AI.*
