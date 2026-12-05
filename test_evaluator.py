from modules.evaluator import generate_performance_report

interview_history = """
Question: What is a Python list?

Answer: A list is a mutable collection in Python.

Feedback: Correct answer, but more examples could improve it.

Score: 7/10


Question: What is SQL?

Answer: SQL is used to manage databases.

Feedback: Correct but needs more explanation.

Score: 6/10
"""

report = generate_performance_report(interview_history)

print("\nAI Interview Performance Report:\n")
print(report)