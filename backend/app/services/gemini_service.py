import google.generativeai as genai
import json
import re
from app.core.config import settings

# Initialize the Gemini API with your Secure Settings
genai.configure(api_key=settings.GEMINI_API_KEY)

class AIService:
    def __init__(self):
        # Using Gemini 1.5 Flash for high-speed, cost-effective AI operations
        self.model = genai.GenerativeModel('gemini-1.5-flash-latest')

    def _clean_json_response(self, text):
        """
        Extracts and parses JSON content from the AI response.
        Handles cases where the model wraps JSON in markdown blocks.
        """
        try:
            # Look for the first '[' or '{' and the last ']' or '}'
            json_match = re.search(r'(\{.*\}|\[.*\])', text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            return json.loads(text)
        except Exception as e:
            print(f"CRITICAL: JSON Parsing Error: {e} | Raw Text: {text[:100]}...")
            return {"error": "Failed to parse AI response", "raw_output": text[:200]}

    async def generate_career_twin(self, resume_text, user_goals):
        """
        Analyzes raw resume text to create the core 'Career Twin' JSON profile.
        """
        prompt = f"""
        Act as a Senior Career Architect. Analyze this resume: {resume_text}
        User Goals: {user_goals}
        
        Return a JSON object with:
        1. readiness_score: int (0-100)
        2. skills_radar: dict of 5 core skills with values (0-10)
        3. skill_gaps: list of 3 specific missing technical skills
        4. growth_roadmap: list of 4 high-level strategic steps
        5. ai_persona_insight: 2 sentence summary of professional identity
        """
        response = await self.model.generate_content_async(prompt)
        return self._clean_json_response(response.text)

    async def generate_strategic_roadmap(self, skill_gaps, goal):
        """
        Generates the 3-phase (Learn, Practice, Apply) actionable growth loop.
        """
        prompt = f"""
        User Goal: {goal}
        Current Skill Gaps: {skill_gaps}
        
        Create a 3-step high-impact roadmap. 
        Format strictly as a JSON list of objects: 
        [
          {{"phase": "Learn", "task": "string", "impact": "High", "resource": "Eclearnix Course"}},
          {{"phase": "Practice", "task": "string", "impact": "Medium", "resource": "Hackathon"}},
          {{"phase": "Apply", "task": "string", "impact": "Career-Defining", "resource": "Internship"}}
        ]
        """
        response = await self.model.generate_content_async(prompt)
        return self._clean_json_response(response.text)

    async def get_team_recommendations(self, user_profile, candidates):
        """
        Advanced matchmaking: Identifies the top 3 partners who fill the user's skill gaps.
        """
        prompt = f"""
        User: {user_profile}
        Potential Teammates: {candidates}
        
        Act as an AI Team Architect. Identify the top 3 partners who have high 
        synergy with the user. Focus on technical complementarity (filling gaps).
        
        Return JSON list:
        [
          {{"name": "str", "role": "str", "synergy": int, "match_reason": "str", "skills": []}}
        ]
        """
        response = await self.model.generate_content_async(prompt)
        return self._clean_json_response(response.text)

    async def match_team(self, user_profile, available_members):
        """
        Simple compatibility check for specific user pairs or small groups.
        """
        prompt = f"""
        User Profile: {user_profile}
        Potential Teammates: {available_members}
        
        Analyze compatibility for a hackathon team. 
        Return a JSON list of the top 2 matches with 'name', 'match_percentage', and 'reason'.
        """
        response = await self.model.generate_content_async(prompt)
        return self._clean_json_response(response.text)

# Export a single instance to ensure connection reuse and performance
ai_service = AIService()