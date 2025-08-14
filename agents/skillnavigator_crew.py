"""
SkillNavigator Crew - Main orchestrator for multi-agent collaboration.
"""
from crewai import Crew, Task
from typing import Dict, Any, List
import uuid
from datetime import datetime

from agents.career_advisor_agent import CareerAdvisorAgent
from agents.learning_path_agent import LearningPathAgent
from agents.job_market_analyst_agent import JobMarketAnalystAgent
from utils.llm_client import llm_client
from database.models import db_manager
from config.settings import settings

class SkillNavigatorCrew:
    """Main crew orchestrator for SkillNavigator multi-agent system."""
    
    def __init__(self):
        """Initialize the SkillNavigator crew with all agents."""
        self.career_advisor = CareerAdvisorAgent()
        self.learning_path_agent = LearningPathAgent()
        self.job_market_analyst = JobMarketAnalystAgent()
        
    def create_comprehensive_analysis(
        self, 
        skills: str, 
        interests: str, 
        goals: str,
        session_id: str = None
    ) -> Dict[str, Any]:
        """
        Create a comprehensive career and learning analysis.
        
        Args:
            skills: User's skills description
            interests: User's interests
            goals: User's career goals
            session_id: Optional session ID for persistence
            
        Returns:
            Comprehensive analysis results
        """
        if not session_id:
            session_id = str(uuid.uuid4())
        
        # Save user session
        db_manager.create_session(session_id, skills, interests, goals)
        
        # Analyze skills using LLM
        skills_analysis = llm_client.analyze_skills(skills)
        
        # Create tasks for each agent
        career_analysis_task = Task(
            description=f"""
            Analyze the user's career profile and provide comprehensive guidance:
            
            Skills: {skills_analysis}
            Interests: {interests}
            Goals: {goals}
            
            Provide detailed career path suggestions, skill gap analysis, and actionable advice.
            """,
            agent=self.career_advisor.agent,
            expected_output="Comprehensive career analysis with multiple career path suggestions"
        )
        
        learning_roadmap_task = Task(
            description=f"""
            Create a personalized learning roadmap based on the career analysis:
            
            Target Skills: {skills_analysis.get('technical_skills', [])}
            Current Level: {skills_analysis.get('experience_level', 'beginner')}
            Career Goals: {goals}
            
            Design a step-by-step learning plan with resources and timelines.
            """,
            agent=self.learning_path_agent.agent,
            expected_output="Detailed learning roadmap with resources and timeline"
        )
        
        market_analysis_task = Task(
            description=f"""
            Analyze job market trends and opportunities for the suggested career paths:
            
            Skills: {skills_analysis.get('technical_skills', [])}
            Interests: {interests}
            Goals: {goals}
            
            Provide market insights, salary expectations, and emerging opportunities.
            """,
            agent=self.job_market_analyst.agent,
            expected_output="Job market analysis with trends and opportunities"
        )
        
        # Create and run the crew
        crew = Crew(
            agents=[
                self.career_advisor.agent,
                self.learning_path_agent.agent,
                self.job_market_analyst.agent
            ],
            tasks=[
                career_analysis_task,
                learning_roadmap_task,
                market_analysis_task
            ],
            verbose=True,
            max_iterations=settings.MAX_AGENT_ITERATIONS
        )
        
        try:
            result = crew.kickoff()
            
            # Process and structure the results
            analysis_result = {
                "session_id": session_id,
                "timestamp": datetime.now().isoformat(),
                "user_profile": {
                    "skills": skills_analysis,
                    "interests": interests,
                    "goals": goals
                },
                "career_analysis": result,
                "learning_resources": self._get_learning_resources(skills_analysis),
                "recommendations": self._generate_recommendations(result, skills_analysis)
            }
            
            # Save results to database
            self._save_analysis_results(session_id, analysis_result)
            
            return analysis_result
            
        except Exception as e:
            print(f"Error in crew execution: {e}")
            return {
                "session_id": session_id,
                "error": str(e),
                "user_profile": {
                    "skills": skills_analysis,
                    "interests": interests,
                    "goals": goals
                }
            }
    
    def get_career_suggestions(
        self, 
        skills: str, 
        interests: str, 
        goals: str
    ) -> Dict[str, Any]:
        """
        Get career suggestions using the career advisor agent.
        
        Args:
            skills: User's skills
            interests: User's interests
            goals: User's goals
            
        Returns:
            Career suggestions
        """
        skills_analysis = llm_client.analyze_skills(skills)
        
        return self.career_advisor.analyze_career_profile(
            skills_analysis, interests, goals
        )
    
    def create_learning_plan(
        self, 
        target_skills: List[str], 
        current_level: str = "beginner"
    ) -> Dict[str, Any]:
        """
        Create a learning plan using the learning path agent.
        
        Args:
            target_skills: Skills to learn
            current_level: Current skill level
            
        Returns:
            Learning plan
        """
        return self.learning_path_agent.create_learning_roadmap(
            target_skills, current_level
        )
    
    def analyze_market_trends(
        self, 
        job_title: str, 
        location: str = "remote"
    ) -> Dict[str, Any]:
        """
        Analyze market trends using the job market analyst agent.
        
        Args:
            job_title: Job title to analyze
            location: Location preference
            
        Returns:
            Market analysis
        """
        return self.job_market_analyst.analyze_job_market_trends(job_title, location)
    
    def get_learning_resources(
        self, 
        skill: str, 
        level: str = "beginner"
    ) -> Dict[str, Any]:
        """
        Get learning resources for a specific skill.
        
        Args:
            skill: Skill to find resources for
            level: Skill level
            
        Returns:
            Learning resources
        """
        return self.learning_path_agent.curate_learning_resources(skill, level)
    
    def _get_learning_resources(self, skills_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get learning resources for user's skills."""
        resources = []
        technical_skills = skills_analysis.get('technical_skills', [])
        
        for skill in technical_skills[:3]:  # Limit to top 3 skills
            try:
                skill_resources = self.learning_path_agent.curate_learning_resources(
                    skill, skills_analysis.get('experience_level', 'beginner')
                )
                resources.append(skill_resources)
            except Exception as e:
                print(f"Error getting resources for {skill}: {e}")
        
        return resources
    
    def _generate_recommendations(
        self, 
        analysis_result: str, 
        skills_analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate actionable recommendations from analysis."""
        prompt = f"""
        Based on the following analysis, provide 5-7 specific, actionable recommendations:
        
        Analysis: {analysis_result}
        User Skills: {skills_analysis}
        
        Provide recommendations in these categories:
        1. Immediate Actions (next 30 days)
        2. Short-term Goals (3-6 months)
        3. Long-term Strategy (6-12 months)
        4. Skill Development Priorities
        5. Networking Opportunities
        6. Resource Recommendations
        7. Timeline Adjustments
        
        Make each recommendation specific and actionable.
        """
        
        try:
            recommendations = llm_client.generate_response(prompt, temperature=0.7)
            return {"recommendations": recommendations}
        except Exception as e:
            print(f"Error generating recommendations: {e}")
            return {"recommendations": "Unable to generate recommendations at this time."}
    
    def _save_analysis_results(self, session_id: str, results: Dict[str, Any]) -> bool:
        """Save analysis results to database."""
        try:
            # Save career recommendations
            if "career_analysis" in results:
                db_manager.save_career_recommendations(
                    session_id, [results["career_analysis"]]
                )
            
            # Save learning resources
            if "learning_resources" in results:
                db_manager.save_learning_resources(
                    session_id, results["learning_resources"]
                )
            
            return True
        except Exception as e:
            print(f"Error saving analysis results: {e}")
            return False
    
    def get_session_analysis(self, session_id: str) -> Dict[str, Any]:
        """
        Retrieve analysis results for a session.
        
        Args:
            session_id: Session ID to retrieve
            
        Returns:
            Session analysis results
        """
        session = db_manager.get_session(session_id)
        if not session:
            return {"error": "Session not found"}
        
        career_recommendations = db_manager.get_career_recommendations(session_id)
        learning_resources = db_manager.get_learning_resources(session_id)
        chat_history = db_manager.get_chat_history(session_id)
        
        return {
            "session": session,
            "career_recommendations": career_recommendations,
            "learning_resources": learning_resources,
            "chat_history": chat_history
        }

# Global crew instance
skillnavigator_crew = SkillNavigatorCrew()
