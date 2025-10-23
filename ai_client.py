import os
import openai

openai.api_key = os.getenv('OPENAI_API_KEY')

ANALYSIS_PROMPT = """    You are an analyst that extracts customer insights.
Input: a list of customer feedback texts ("feedbacks").
Output: JSON with keys:
  - top_likes: [{text: str, count: int}]
  - top_improvements: [{text: str, count: int}]
  - sentiment_summary: {positive: int, neutral: int, negative: int}
  - examples: {positive: [..], negative: [..]}
Return only valid JSON.

Constraints:
- Return top N likes and top N improvements as groups.
- Provide counts and short label text.
"""

def analyze_feedback_texts(feedback_texts, top_n=3):
    if not feedback_texts:
        return {"error": "no feedback provided"}

    joined = "\n---\n".join(feedback_texts)
    system = {"role": "system", "content": "You are a data scientist that extracts concise JSON insights from customer feedback."}
    user = {"role": "user", "content": ANALYSIS_PROMPT + "\n\nFeedbacks:\n" + joined + f"\n\nReturn top_n={top_n}"}

    resp = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[system, user],
        max_tokens=800,
        temperature=0.0,
    )

    text = resp['choices'][0]['message']['content']
    import json, re
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            return json.loads(m.group(0))
        except Exception:
            return {"raw": text}
    return {"raw": text}
