from modules.interview import conduct_interview

question = "What is the difference between a list and a tuple in Python?"

answer = """
A list is mutable, which means we can change its elements.
A tuple is immutable, which means we cannot change its elements.
"""

print("Evaluating your answer...")

feedback = conduct_interview(question, answer)

print("\nAI Interview Feedback:\n")
print(feedback)