from modules.llm import generate_response

print("Connecting to Groq...")

prompt = """
Generate 3 Python interview questions
for a fresher with short answers.
"""

answer = generate_response(prompt)

print("\nAI Generated Interview Questions:\n")
print(answer)