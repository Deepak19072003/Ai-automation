import os
import sys
import json
import time
from google import genai
from google.genai import types

# Initialize Client
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY environment variable not set.")
    sys.exit(1)

client = genai.Client(api_key=api_key)

def save_to_file(filename, data):
    """Simulates saving to a database or Google Sheet."""
    with open(filename, 'a') as f:
        f.write(json.dumps(data, indent=2) + "\n,\n")
    print(f"✔ Data saved to {filename}")

def analyze_email(sender: str, subject: str, body: str):
    """Classifies email and drafts reply if needed."""
    print(f"📧 Analyzing email from: {sender}...")
    
    schema = {
        "type": "object",
        "properties": {
            "category": {"type": "string", "enum": ["priority", "monitoring", "newsletter"]},
            "action_needed": {"type": "boolean"},
            "summary": {"type": "string"}
        },
        "required": ["category", "action_needed", "summary"]
    }

    prompt = f"Classify this email. Sender: {sender}, Subject: {subject}, Body: {body}"

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json", response_schema=schema)
        )
        data = json.loads(response.text)
        
        # Logic: If priority, draft a reply
        if data["category"] == "priority" and data["action_needed"]:
            data["draft_reply"] = _generate_draft(sender, subject, body, data["summary"])
        
        # Simulate saving to Notion/Database
        save_to_file("email_logs.json", data)
        return data

    except Exception as e:
        print(f"[Error] Email analysis failed: {e}")
        return None

def _generate_draft(recipient, subject, body, summary):
    """Internal helper to draft a professional response."""
    prompt = f"Draft a professional reply. Context: {summary}. Original Msg: {body}"
    try:
        res = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
        return res.text
    except Exception as e:
        return f"[Error]: {e}"

def generate_social_content(topic_or_url: str):
    """Generates social media copy using Search."""
    print(f"🌐 Generating content for: {topic_or_url}...")
    is_url = topic_or_url.startswith(('http://', 'https://'))
    task = f"Analyze URL: {topic_or_url}" if is_url else f"Research topic: {topic_or_url}"

    prompt = f"{task}. Create LinkedIn, Facebook, and Instagram copy."

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(tools=[{"google_search": {}}])
        )
        
        result = {
            "source": topic_or_url,
            "generated_content": response.text,
            "timestamp": time.time()
        }
        
        # Simulate saving to Google Sheets
        save_to_file("social_media_posts.json", result)
        return response.text

    except Exception as e:
        print(f"[Error] Content generation failed: {e}")
        return None

if __name__ == "__main__":
    # 1. Test Email Agent
    sample_email = {
        "sender": "client@bigcorp.com",
        "subject": "Urgent: API 500 Error",
        "body": "Your service is down. Please fix immediately."
    }
    result = analyze_email(**sample_email)
    print("Email Analysis Result:", result.get("category"))

    print("-" * 30)

    # 2. Test Content Agent
    generate_social_content("The future of AI Agents in 2025")