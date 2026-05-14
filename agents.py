import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
MODEL = "llama-3.3-70b-versatile"

def researcher(topic):
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=2048,
        messages=[
            {
                "role": "system",
                "content": """You are an expert researcher. When given a topic:
1. Find and organize key facts, statistics, and information
2. Structure your findings clearly with sections
3. Include important concepts, recent developments, and relevant context
4. End with a summary of the most important points
Be thorough and factual."""
            },
            {
                "role": "user",
                "content": f"Research this topic thoroughly: {topic}"
            }
        ]
    )
    return response.choices[0].message.content


def writer(topic, research_notes):
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=2048,
        messages=[
            {
                "role": "system",
                "content": """You are an expert writer. When given research notes:
1. Write a polished, engaging, and well-structured article
2. Use clear headings and smooth transitions between sections
3. Make it accessible to a general audience
4. Keep a professional but conversational tone
5. End with a strong conclusion"""
            },
            {
                "role": "user",
                "content": f"Topic: {topic}\n\nResearch Notes:\n{research_notes}\n\nWrite a polished article based on these notes."
            }
        ]
    )
    return response.choices[0].message.content


def critic(draft):
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=1024,
        messages=[
            {
                "role": "system",
                "content": """You are a sharp content critic. When reviewing an article:
1. Evaluate structure, clarity, accuracy, and engagement
2. Point out specific weaknesses with examples
3. Suggest concrete improvements
4. Give an overall score out of 10
5. End your review with exactly this format: SCORE: X/10"""
            },
            {
                "role": "user",
                "content": f"Review this article and give a score out of 10:\n\n{draft}"
            }
        ]
    )
    return response.choices[0].message.content