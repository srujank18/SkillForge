"""
Career Advisor Agent for SkillNavigator.
"""
from crewai import Agent
from typing import Dict, Any, List
from utils.llm_client import llm_client
from config.settings import settings

class CareerAdvisorAgent:
    """Career Advisor Agent that provides career guidance and suggestions."""
    
    def __init__(self):
        """Initialize the Career Advisor Agent."""
        self.agent = Agent(
            role="Career Advisor",
            goal="Provide personalized career guidance and suggest optimal career paths based on user skills, interests, and goals",
            backstory="""You are an experienced career advisor with over 15 years of experience in 
            helping professionals navigate their career paths. You have deep knowledge of various 
            industries, emerging job markets, and skill requirements. You excel at analyzing 
            individual profiles and providing actionable career advice.""",
            verbose=True,
            allow_delegation=False,
            llm=llm_client,
            tools=[]
        )
    
    def analyze_career_profile(
        self, 
        skills: Dict[str, Any], 
        interests: str, 
        goals: str
    ) -> Dict[str, Any]:
        """
        Analyze user profile and provide career recommendations.
        
        Args:
            skills: User's skills analysis
            interests: User's interests
            goals: User's career goals
            
        Returns:
            Career analysis and recommendations
        """
        prompt = f"""
        As a Career Advisor, analyze the following user profile and provide comprehensive career guidance:
        
        User Skills: {skills}
        User Interests: {interests}
        User Goals: {goals}
        
        Please provide:
        1. Career Path Analysis: Identify 3-5 suitable career paths
        2. Skill Gap Analysis: What skills need development
        3. Market Demand: Current and future demand for suggested careers
        4. Salary Expectations: Realistic salary ranges
        5. Growth Potential: Career advancement opportunities
        6. Risk Assessment: Potential challenges and how to overcome them
        
        Format your response as a structured analysis with clear sections.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "analysis": response,
            "skills_analyzed": skills,
            "interests": interests,
            "goals": goals
        }
    
    def suggest_career_transitions(
        self, 
        current_role: str, 
        target_roles: List[str]
    ) -> Dict[str, Any]:
        """
        Suggest career transition strategies.
        
        Args:
            current_role: User's current role
            target_roles: Desired target roles
            
        Returns:
            Transition strategy recommendations
        """
        prompt = f"""
        As a Career Advisor, provide detailed transition strategies for moving from:
        Current Role: {current_role}
        Target Roles: {', '.join(target_roles)}
        
        For each target role, provide:
        1. Required Skills: What skills need to be developed
        2. Timeline: Realistic timeline for transition
        3. Steps: Specific actionable steps
        4. Resources: Recommended learning resources
        5. Networking: Industry connections to build
        6. Portfolio: Projects to showcase skills
        
        Provide practical, actionable advice.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "transition_strategies": response,
            "current_role": current_role,
            "target_roles": target_roles
        }
    
    def assess_market_trends(self, industry: str) -> Dict[str, Any]:
        """
        Assess market trends for a specific industry.
        
        Args:
            industry: Industry to analyze
            
        Returns:
            Market trend analysis
        """
        prompt = f"""
        As a Career Advisor, analyze current market trends for the {industry} industry:
        
        Please provide:
        1. Current Market State: Employment rates, demand
        2. Emerging Trends: New technologies, methodologies
        3. In-Demand Skills: Most sought-after skills
        4. Salary Trends: Current and projected salaries
        5. Job Growth: Expected growth in the next 3-5 years
        6. Remote Work: Remote work opportunities
        7. Entry Requirements: How to break into the industry
        
        Focus on actionable insights for career planning.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "market_analysis": response,
            "industry": industry,
            "analysis_date": "current"
        }
    
    def create_career_roadmap(
        self, 
        current_position: str, 
        target_position: str, 
        timeline_months: int = 24
    ) -> Dict[str, Any]:
        """
        Create a detailed career roadmap.
        
        Args:
            current_position: Current job title
            target_position: Target job title
            timeline_months: Timeline in months
            
        Returns:
            Detailed career roadmap
        """
        prompt = f"""
        As a Career Advisor, create a detailed career roadmap for transitioning from:
        Current Position: {current_position}
        Target Position: {target_position}
        Timeline: {timeline_months} months
        
        Create a month-by-month roadmap including:
        1. Skill Development: What to learn each month
        2. Projects: Hands-on projects to build
        3. Networking: Professional connections to make
        4. Certifications: Relevant certifications to pursue
        5. Job Search: When to start applying
        6. Milestones: Key achievements to track progress
        7. Resources: Specific learning resources for each phase
        
        Make it practical and achievable within the given timeline.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "roadmap": response,
            "current_position": current_position,
            "target_position": target_position,
            "timeline_months": timeline_months
        }
