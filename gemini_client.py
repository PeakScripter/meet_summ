import google.generativeai as genai
from typing import List, Dict, Any
import json
import asyncio
from config import Config

class GeminiClient:
    def __init__(self):
        if not Config.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-pro')
        
    async def summarize_meeting_transcript(self, transcript: str, speakers: List[str] = None) -> Dict[str, Any]:
        """
        Summarize meeting transcript using Gemini API
        """
        prompt = f"""
        Please analyze the following meeting transcript and provide:
        1. A comprehensive summary of the discussion
        2. Key decisions made
        3. Action items with assigned owners (if mentioned)
        4. Important topics discussed
        5. Next steps
        
        Meeting Transcript:
        {transcript}
        
        Please format your response as JSON with the following structure:
        {{
            "summary": "Brief overview of the meeting",
            "decisions": ["Decision 1", "Decision 2"],
            "action_items": [
                {{"task": "Task description", "owner": "Person name", "due_date": "Date if mentioned"}}
            ],
            "topics": ["Topic 1", "Topic 2"],
            "next_steps": ["Next step 1", "Next step 2"]
        }}
        """
        
        try:
            response = await asyncio.to_thread(self.model.generate_content, prompt)
            # Parse the JSON response
            content = response.text.strip()
            if content.startswith('```json'):
                content = content[7:-3]
            elif content.startswith('```'):
                content = content[3:-3]
            
            return json.loads(content)
        except Exception as e:
            print(f"Error in Gemini API call: {e}")
            return {
                "summary": "Error generating summary",
                "decisions": [],
                "action_items": [],
                "topics": [],
                "next_steps": []
            }
    
    async def extract_action_items(self, text: str) -> List[Dict[str, str]]:
        """
        Extract action items from text using Gemini API
        """
        prompt = f"""
        Extract action items from the following text. Look for:
        - Tasks that need to be completed
        - Who is responsible (if mentioned)
        - Due dates (if mentioned)
        - Priority level (if mentioned)
        
        Text: {text}
        
        Return as JSON array:
        [
            {{"task": "Task description", "owner": "Person name", "due_date": "Date", "priority": "High/Medium/Low"}}
        ]
        """
        
        try:
            response = await asyncio.to_thread(self.model.generate_content, prompt)
            content = response.text.strip()
            if content.startswith('```json'):
                content = content[7:-3]
            elif content.startswith('```'):
                content = content[3:-3]
            
            return json.loads(content)
        except Exception as e:
            print(f"Error extracting action items: {e}")
            return []
    
    async def real_time_summary(self, new_text: str, previous_summary: str = "") -> str:
        """
        Generate real-time summary updates
        """
        prompt = f"""
        Update the previous meeting summary with new information:
        
        Previous Summary: {previous_summary}
        
        New Discussion: {new_text}
        
        Provide an updated summary that incorporates the new information while maintaining context.
        """
        
        try:
            response = await asyncio.to_thread(self.model.generate_content, prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Error in real-time summary: {e}")
            return previous_summary
