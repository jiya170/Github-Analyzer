import google.generativeai as genai
import os

#  API key set karo
genai.configure(api_key=os.getenv("AIzaSyDfEuYvSAHx0lXTTHQjalqlyDWulIRkFF0"))

model = genai.GenerativeModel("gemini-3-flash-preview")


#  AI analysis function
def analyze_profile(df, lang_data, stats):
    
    prompt = f"""
You are a senior software engineer and career mentor.

Analyze this GitHub profile:

 Stats:
- Total Repos: {stats['total_repos']}
- Total Stars: {stats['total_stars']}
- Avg Stars: {stats['avg_stars']}

 Languages Used:
{lang_data.to_string()}

 Repositories:
{df.to_string()}

Give:
1. Strengths
2. Weaknesses
3. Skills missing
4. Career suggestions
5. Project improvement tips
6. Score out of 100
"""

    response = model.generate_content(prompt)
    return response.text