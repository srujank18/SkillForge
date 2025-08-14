"""
LLM client utility for Groq API integration.
"""
import os
from typing import Optional, Dict, Any
from groq import Groq
from config.settings import settings

class GroqLLMClient:
    """Client for interacting with Groq API."""
    
    def __init__(self):
        """Initialize the Groq client."""
        if not settings.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = settings.GROQ_MODEL
    
    def generate_response(
        self, 
        prompt: str, 
        max_tokens: int = 1000,
        temperature: float = 0.7,
        system_message: Optional[str] = None
    ) -> str:
        """
        Generate a response using Groq API.
        
        Args:
            prompt: The user prompt
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature (0.0 to 1.0)
            system_message: Optional system message
            
        Returns:
            Generated response text
        """
        try:
            messages = []
            
            if system_message:
                messages.append({"role": "system", "content": system_message})
            
            messages.append({"role": "user", "content": prompt})
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens,
                temperature=temperature
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return f"Error: Unable to generate response. {str(e)}"
    
    def analyze_skills(self, skills_text: str) -> Dict[str, Any]:
        """
        Analyze user skills and return structured data.
        
        Args:
            skills_text: Text describing user skills
            
        Returns:
            Dictionary with analyzed skills data
        """
        prompt = f"""
        Analyze the following skills and return a JSON object with:
        - technical_skills: list of technical skills
        - soft_skills: list of soft skills  
        - experience_level: beginner/intermediate/advanced
        - primary_domain: main field/domain
        
        Skills: {skills_text}
        
        Return only valid JSON.
        """
        
        response = self.generate_response(prompt, temperature=0.3)
        
        try:
            import json
            return json.loads(response)
        except:
            return {
                "technical_skills": [],
                "soft_skills": [],
                "experience_level": "beginner",
                "primary_domain": "general"
            }
    
    def generate_career_suggestions(
        self, 
        skills: Dict[str, Any], 
        interests: str, 
        goals: str
    ) -> Dict[str, Any]:
        """
        Generate career suggestions based on user profile.
        
        Args:
            skills: Analyzed skills dictionary
            interests: User interests
            goals: Career goals
            
        Returns:
            Dictionary with career suggestions
        """
        prompt = f"""
        Based on the following profile, suggest 3-5 career paths:
        
        Skills: {skills}
        Interests: {interests}
        Goals: {goals}
        
        For each career path, provide:
        - title: career title
        - description: brief description
        - required_skills: list of required skills
        - growth_potential: high/medium/low
        - salary_range: estimated salary range
        - learning_path: brief learning roadmap
        
        Return as JSON array.
        """
        
        response = self.generate_response(prompt, temperature=0.7)
        
        try:
            import json
            return json.loads(response)
        except:
            return []

# Global LLM client instance
llm_client = GroqLLMClient()
