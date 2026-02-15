import google.generativeai as genai
import os

# Set your Gemini API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def analyze_resume(resume_text, user_query="Extract all resume details"):
    
    system_prompt = """
You are an expert HR assistant and resume parser.

Extract:
- Full Name
- Email
- Phone Number
- Skills
- Work Experience
- Education
- Certifications
- Projects
- Summary

Return the response in a clear, structured format.
Do not assume missing information.
If something is missing, write 'Not mentioned'.
"""

    full_prompt = f"{system_prompt}\n\nResume:\n{resume_text}\n\nUser Request:\n{user_query}"

    response = model.generate_content(full_prompt)
    return response.text


# Example input (replace with UI later)
resume_text = input("Paste Resume Text:\n")
user_query = input("Optional Query:\n")

result = analyze_resume(resume_text, user_query)
print("\n\n===== Resume Analysis =====\n")
print(result)
