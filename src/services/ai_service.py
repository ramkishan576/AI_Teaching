import google.generativeai as genai
from PIL import Image
import json
import re
from src.core.config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

class AIService:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-2.5-flash')
    
    def analyze_image(self, image_path: str, question: str = None) -> dict:
        img = Image.open(image_path)
        
        prompt = f"""{question if question else 'Analyze this math problem'}

Provide the solution in this exact JSON format:
{{
    "problem": "describe the problem",
    "steps": [
        {{"step": 1, "description": "step description", "calculation": "calculation if any"}},
        {{"step": 2, "description": "step description", "calculation": "calculation if any"}}
    ],
    "final_answer": "the final answer"
}}"""
        
        response = self.model.generate_content([prompt, img])
        text = response.text.strip()
        
        # Extract JSON from markdown code blocks if present
        if '```json' in text:
            text = re.search(r'```json\s*(.+?)\s*```', text, re.DOTALL).group(1)
        elif '```' in text:
            text = re.search(r'```\s*(.+?)\s*```', text, re.DOTALL).group(1)
        
        try:
            return json.loads(text)
        except:
            # Fallback if JSON parsing fails
            return {
                "problem": "Math problem analysis",
                "steps": [{"step": 1, "description": text, "calculation": ""}],
                "final_answer": "See steps above"
            }

ai_service = AIService()
