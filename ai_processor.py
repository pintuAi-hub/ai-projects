import os
from google import genai
from datetime import datetime

def summarize_and_predict(articles):
    """
    Takes a list of article dictionaries and uses Google Gemini to generate
    a summary and future predictions based on the news.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_google_gemini_api_key_here":
        raise ValueError("GEMINI_API_KEY environment variable is missing or invalid.")
        
    client = genai.Client(api_key=api_key)
    print(f"[{datetime.now()}] Engaging AI (Gemini) to process {len(articles)} articles...")
    
    news_text = "Here are the latest AI news articles:\n\n"
    for idx, art in enumerate(articles, 1):
        news_text += f"{idx}. {art['title']} (Published: {art['published']})\n"
        
    prompt = f"""
    The following are the latest news headlines in Artificial Intelligence:
    
    {news_text}
    
    Your task is to:
    1. Summarize the key points of these news articles as a concise, easy-to-read bulleted list.
    2. Based exclusively on these articles, describe what you predict the future impact or trend will be in the AI space.
    
    Format your response completely in valid HTML so it can be directly sent via email. 
    Do not wrap your response in markdown code blocks like ```html. Just return raw HTML.
    Use modern, clean typography and structure, for example: <h2> tags for headings, <p> tags for paragraphs, and <ul><li> for bullet points.
    Make it look professional.
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
    )
    
    print(f"[{datetime.now()}] AI generation complete.")
    return response.text
