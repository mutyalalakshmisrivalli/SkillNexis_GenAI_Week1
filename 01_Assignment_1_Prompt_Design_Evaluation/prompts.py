# SkillNexis - Assignment 1
# Question 2: Prompt Design

summarization_prompt = """
Act as a professional text summarization assistant.
Summarize the given text.
Include only important information.
Maintain the original meaning.
Avoid adding unsupported information.
"""

extraction_prompt = """
Act as an information extraction assistant.
Extract names, dates, locations and organizations.
Do not invent missing information.
Write Not Found if information is unavailable.
"""

classification_prompt = """
Act as a text classification assistant.
Classify the customer review as Positive,
Negative or Neutral.
Provide a short reason.
"""

question_answering_prompt = """
Act as a reliable question-answering assistant.
Answer using only the provided reference text.
Do not invent information.
If the answer is unavailable, write Not Found.
"""

print("ASSIGNMENT 1 - PROMPT COLLECTION")
print("=" * 40)

print("\n1. Summarization")
print(summarization_prompt)

print("\n2. Information Extraction")
print(extraction_prompt)

print("\n3. Classification")
print(classification_prompt)

print("\n4. Question Answering")
print(question_answering_prompt)