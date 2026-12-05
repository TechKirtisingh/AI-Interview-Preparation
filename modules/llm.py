# Groq() connects our application to Groq.
#model selects the LLM.
#messages sends our prompt.
#temperature controls response creativity.
#return gives us the generated response.



from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

def generate_response(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
            "role": "user",
            "content": prompt
            }
        ],
        temperature=0.7
    )
    return response.choices[0].message.content


#Hamare project mein AI se kaam karwana hai, jaise resume understand karna aur questions generate karna. Iske liye humein LLM chahiye tha.
#Groq API hamare Python application aur LLM ke beech connection establish karti hai.