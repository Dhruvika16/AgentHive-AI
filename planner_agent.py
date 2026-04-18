import google.generativeai as genai
import os
import json
import re

def generate_tasks(goal):
    try:
        # Use the latest stable model to avoid 404
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        model = genai.GenerativeModel("gemini-1.5-flash")

        prompt = f"""
        Return ONLY a JSON array. No markdown, no backticks.
        Create a 7-day plan for: {goal}.
        Format: [{"day": "Day 1", "task": "...", "priority": "High", "tip": "..."}]
        """

        response = model.generate_content(prompt)
        text = response.text.strip()

        # Clean markdown if present
        if text.startswith("```"):
            text = re.sub(r'^```json\s*|```$', '', text, flags=re.MULTILINE).strip()

        return json.loads(text)

    except Exception as e:
        print(f"AI Error: {e}")
        # FALLBACK: Ensures your prototype always shows a roadmap
        return [
            {"day": "Day 1", "task": f"Research basics of {goal}", "priority": "High", "tip": "Start with documentation."},
            {"day": "Day 2", "task": "Setup your development environment", "priority": "Medium", "tip": "Install all dependencies."},
            {"day": "Day 3", "task": "Create a basic MVP", "priority": "High", "tip": "Focus on core features."}
        ]