import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# def analyze_resume(text):
#     prompt = f"""
#     Analyze resume and provide:
#     1. Summary
#     2. Strengths
#     3. Weaknesses
#     4. Resume Score (out of 100)
#     Resume:
#     {text}
#     """

def analyze_resume(text):
    prompt = f"""
    Analyze this resume and provide:

    1. Professional Summary
    2. Key Strengths
    3. Weaknesses
    4. Resume Score (out of 100)
    5. Suggested Technologies to Learn
    6. Best Matching Job Roles

    Resume:
    {text}
    """
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content