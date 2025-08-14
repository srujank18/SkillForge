"""
Learning Path Agent for SkillNavigator.
"""
from crewai import Agent
from typing import Dict, Any, List
from utils.llm_client import llm_client
from tools.web_scraper import web_scraper
from config.settings import settings

class LearningPathAgent:
    """Learning Path Agent that creates personalized learning roadmaps."""
    
    def __init__(self):
        """Initialize the Learning Path Agent."""
        self.agent = Agent(
            role="Learning Path Specialist",
            goal="Create personalized, step-by-step learning roadmaps and curate relevant educational resources",
            backstory="""You are a learning path specialist with expertise in curriculum design and 
            educational technology. You have helped thousands of learners achieve their career goals 
            through structured learning paths. You understand different learning styles and can 
            recommend the most effective resources and methodologies for skill development.""",
            verbose=True,
            allow_delegation=False,
            llm=llm_client,
            tools=[]
        )
    
    def create_learning_roadmap(
        self, 
        target_skills: List[str], 
        current_level: str, 
        timeline_weeks: int = 12
    ) -> Dict[str, Any]:
        """
        Create a personalized learning roadmap.
        
        Args:
            target_skills: Skills to learn
            current_level: Current skill level (beginner/intermediate/advanced)
            timeline_weeks: Timeline in weeks
            
        Returns:
            Detailed learning roadmap
        """
        prompt = f"""
        As a Learning Path Specialist, create a comprehensive learning roadmap for:
        Target Skills: {', '.join(target_skills)}
        Current Level: {current_level}
        Timeline: {timeline_weeks} weeks
        
        Create a week-by-week learning plan including:
        1. Weekly Goals: What to achieve each week
        2. Learning Resources: Specific courses, tutorials, books
        3. Practice Projects: Hands-on exercises and projects
        4. Assessment: How to measure progress
        5. Prerequisites: What to know before starting
        6. Time Commitment: Hours per week needed
        7. Milestones: Key achievements to track
        
        Make it practical, achievable, and tailored to the current skill level.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "roadmap": response,
            "target_skills": target_skills,
            "current_level": current_level,
            "timeline_weeks": timeline_weeks
        }
    
    def curate_learning_resources(
        self, 
        skill: str, 
        level: str = "beginner"
    ) -> Dict[str, Any]:
        """
        Curate learning resources for a specific skill.
        
        Args:
            skill: Skill to find resources for
            level: Skill level (beginner/intermediate/advanced)
            
        Returns:
            Curated learning resources
        """
        # Get web-scraped resources
        web_resources = web_scraper.search_learning_resources(skill, level)
        
        prompt = f"""
        As a Learning Path Specialist, curate the best learning resources for:
        Skill: {skill}
        Level: {level}
        
        Available resources: {web_resources}
        
        Please organize and recommend:
        1. Best Starting Points: Where to begin learning
        2. Core Fundamentals: Essential concepts to master
        3. Advanced Topics: Next steps after basics
        4. Practice Resources: Hands-on exercises
        5. Reference Materials: Documentation and guides
        6. Community Resources: Forums, groups, mentors
        
        Prioritize free resources and provide clear learning progression.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "curated_resources": response,
            "web_resources": web_resources,
            "skill": skill,
            "level": level
        }
    
    def assess_learning_progress(
        self, 
        completed_topics: List[str], 
        target_skills: List[str]
    ) -> Dict[str, Any]:
        """
        Assess learning progress and suggest next steps.
        
        Args:
            completed_topics: Topics already learned
            target_skills: Skills to achieve
            
        Returns:
            Progress assessment and recommendations
        """
        prompt = f"""
        As a Learning Path Specialist, assess learning progress:
        
        Completed Topics: {', '.join(completed_topics)}
        Target Skills: {', '.join(target_skills)}
        
        Please provide:
        1. Progress Assessment: How much has been learned
        2. Knowledge Gaps: What still needs to be covered
        3. Next Steps: Recommended topics to tackle next
        4. Reinforcement: Areas that need more practice
        5. Advanced Topics: Ready for more challenging material?
        6. Timeline Adjustment: Should timeline be modified?
        7. Alternative Paths: Different approaches if stuck
        
        Provide specific, actionable recommendations.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "progress_assessment": response,
            "completed_topics": completed_topics,
            "target_skills": target_skills
        }
    
    def create_study_plan(
        self, 
        available_hours: int, 
        learning_goals: List[str], 
        preferred_style: str = "mixed"
    ) -> Dict[str, Any]:
        """
        Create a personalized study plan.
        
        Args:
            available_hours: Hours available per week
            learning_goals: What to learn
            preferred_style: Learning style preference
            
        Returns:
            Personalized study plan
        """
        prompt = f"""
        As a Learning Path Specialist, create a personalized study plan:
        
        Available Hours: {available_hours} hours per week
        Learning Goals: {', '.join(learning_goals)}
        Preferred Style: {preferred_style}
        
        Create a detailed weekly schedule including:
        1. Time Allocation: How to distribute hours
        2. Learning Activities: Specific tasks for each session
        3. Break Schedule: Rest periods and review sessions
        4. Progress Tracking: How to measure weekly progress
        5. Flexibility: How to adjust if behind schedule
        6. Motivation: Tips to stay on track
        7. Resources: What to have ready for each session
        
        Make it realistic and sustainable for the available time.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "study_plan": response,
            "available_hours": available_hours,
            "learning_goals": learning_goals,
            "preferred_style": preferred_style
        }
    
    def recommend_learning_methods(
        self, 
        skill_type: str, 
        learning_style: str
    ) -> Dict[str, Any]:
        """
        Recommend learning methods based on skill type and learning style.
        
        Args:
            skill_type: Type of skill (technical/soft/creative)
            learning_style: Preferred learning style
            
        Returns:
            Recommended learning methods
        """
        prompt = f"""
        As a Learning Path Specialist, recommend learning methods for:
        Skill Type: {skill_type}
        Learning Style: {learning_style}
        
        Provide recommendations for:
        1. Best Learning Formats: Videos, books, courses, etc.
        2. Practice Methods: How to apply what's learned
        3. Assessment Tools: How to test knowledge
        4. Community Learning: Group study options
        5. Mentorship: Finding guidance and feedback
        6. Technology Tools: Apps and platforms to use
        7. Time Management: Optimal study schedules
        
        Tailor recommendations to the specific skill type and learning style.
        """
        
        response = self.agent.execute(prompt)
        
        return {
            "learning_methods": response,
            "skill_type": skill_type,
            "learning_style": learning_style
        }
