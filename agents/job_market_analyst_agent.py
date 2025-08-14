"""
Job Market Analyst Agent for SkillNavigator.
"""
from crewai import Agent
from typing import Dict, Any, List
from utils.llm_client import llm_client
from config.settings import settings

class JobMarketAnalystAgent:
    """Job Market Analyst Agent that provides market insights and job opportunities."""
    
    def __init__(self):
        """Initialize the Job Market Analyst Agent."""
        self.agent = Agent(
            role="Job Market Analyst",
            goal="Analyze job market trends, identify opportunities, and provide insights on salary expectations and job requirements",
            backstory="""You are a senior job market analyst with extensive experience in labor market 
            research and career trend analysis. You have access to comprehensive job market data and 
            can provide insights on emerging opportunities, salary trends, and skill requirements 
            across various industries and roles.""",
            verbose=True,
            allow_delegation=False,
            llm=llm_client,
            tools=[]
        )
    
    def analyze_job_market_trends(
        self, 
        job_title: str, 
        location: str = "remote"
    ) -> Dict[str, Any]:
        """
        Analyze job market trends for a specific role.
        
        Args:
            job_title: Job title to analyze
            location: Location preference (remote/onsite/specific city)
            
        Returns:
            Job market analysis
        """
        prompt = f"""
        As a Job Market Analyst, provide comprehensive market analysis for:
        Job Title: {job_title}
        Location: {location}
        
        Please provide:
        1. Market Demand: Current demand for this role
        2. Salary Trends: Average salaries and ranges
        3. Growth Projections: Expected growth in next 2-3 years
        4. Required Skills: Most in-demand skills
        5. Industry Distribution: Which industries hire this role
        6. Remote Work: Remote work opportunities
        7. Entry Requirements: How to break into this role
        8. Career Progression: Typical career path
        
        Provide data-driven insights and actionable recommendations.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "market_analysis": response,
            "job_title": job_title,
            "location": location
        }
    
    def identify_emerging_opportunities(
        self, 
        skills: List[str], 
        industry: str = "technology"
    ) -> Dict[str, Any]:
        """
        Identify emerging job opportunities based on skills.
        
        Args:
            skills: User's skills
            industry: Target industry
            
        Returns:
            Emerging opportunities analysis
        """
        prompt = f"""
        As a Job Market Analyst, identify emerging opportunities for someone with:
        Skills: {', '.join(skills)}
        Target Industry: {industry}
        
        Please identify:
        1. Emerging Roles: New job titles and positions
        2. Skill Combinations: How to combine existing skills
        3. Industry Trends: Growing sectors and companies
        4. Remote Opportunities: Location-independent roles
        5. Freelance/Gig Work: Contract and project opportunities
        6. Entrepreneurship: Business opportunities
        7. Side Hustles: Part-time income opportunities
        8. Future-Proof Roles: Jobs likely to grow in demand
        
        Focus on opportunities that leverage existing skills.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "emerging_opportunities": response,
            "skills": skills,
            "industry": industry
        }
    
    def analyze_salary_expectations(
        self, 
        role: str, 
        experience_years: int, 
        location: str = "remote"
    ) -> Dict[str, Any]:
        """
        Analyze salary expectations for a role.
        
        Args:
            role: Job role
            experience_years: Years of experience
            location: Location preference
            
        Returns:
            Salary analysis and expectations
        """
        prompt = f"""
        As a Job Market Analyst, provide salary analysis for:
        Role: {role}
        Experience: {experience_years} years
        Location: {location}
        
        Please provide:
        1. Salary Ranges: Entry, mid, senior level salaries
        2. Location Impact: How location affects salary
        3. Experience Premium: Salary growth with experience
        4. Industry Variations: Salary differences by industry
        5. Benefits: Additional compensation (equity, bonuses)
        6. Negotiation Tips: How to negotiate better offers
        7. Market Rate: Current fair market value
        8. Future Projections: Expected salary growth
        
        Provide realistic, data-driven salary expectations.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "salary_analysis": response,
            "role": role,
            "experience_years": experience_years,
            "location": location
        }
    
    def assess_skill_demand(
        self, 
        skills: List[str], 
        timeframe: str = "12 months"
    ) -> Dict[str, Any]:
        """
        Assess demand for specific skills.
        
        Args:
            skills: Skills to assess
            timeframe: Timeframe for analysis
            
        Returns:
            Skill demand analysis
        """
        prompt = f"""
        As a Job Market Analyst, assess demand for these skills over {timeframe}:
        Skills: {', '.join(skills)}
        
        Please analyze:
        1. Current Demand: How sought-after each skill is
        2. Growth Trend: Increasing or decreasing demand
        3. Industry Applications: Which industries need these skills
        4. Skill Combinations: Most valuable skill combinations
        5. Certification Value: Worth of related certifications
        6. Learning Priority: Which skills to focus on first
        7. Market Saturation: Competition level for each skill
        8. Future Outlook: Long-term demand projections
        
        Provide actionable insights for skill development priorities.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "skill_demand_analysis": response,
            "skills": skills,
            "timeframe": timeframe
        }
    
    def identify_job_opportunities(
        self, 
        profile: Dict[str, Any], 
        preferences: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Identify specific job opportunities based on profile and preferences.
        
        Args:
            profile: User's professional profile
            preferences: Job preferences (location, salary, etc.)
            
        Returns:
            Job opportunities analysis
        """
        prompt = f"""
        As a Job Market Analyst, identify job opportunities for:
        Profile: {profile}
        Preferences: {preferences}
        
        Please identify:
        1. Suitable Roles: Job titles that match the profile
        2. Target Companies: Companies likely to hire this profile
        3. Application Strategy: Best approach for job search
        4. Skill Gaps: Skills needed for target roles
        5. Networking Opportunities: Professional connections to make
        6. Application Timeline: When to apply for best results
        7. Interview Preparation: Common interview topics
        8. Salary Negotiation: Expected salary ranges and strategies
        
        Provide specific, actionable job search guidance.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "job_opportunities": response,
            "profile": profile,
            "preferences": preferences
        }
    
    def analyze_industry_trends(
        self, 
        industry: str, 
        timeframe: str = "24 months"
    ) -> Dict[str, Any]:
        """
        Analyze trends in a specific industry.
        
        Args:
            industry: Industry to analyze
            timeframe: Analysis timeframe
            
        Returns:
            Industry trends analysis
        """
        prompt = f"""
        As a Job Market Analyst, analyze trends in the {industry} industry over {timeframe}:
        
        Please provide:
        1. Industry Growth: Overall industry growth/decline
        2. Key Trends: Major developments and changes
        3. Emerging Technologies: New technologies impacting the industry
        4. Job Market Impact: How trends affect job opportunities
        5. Skill Evolution: How required skills are changing
        6. Company Landscape: Major players and startups
        7. Geographic Distribution: Where opportunities are located
        8. Future Outlook: Predictions for the next 2-3 years
        
        Focus on implications for career planning and skill development.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "industry_trends": response,
            "industry": industry,
            "timeframe": timeframe
        }
