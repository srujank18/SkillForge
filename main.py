"""
SkillNavigator - Main Application
AI-Powered Career Path Explorer using CrewAI and Groq API
"""
import streamlit as st
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

# Import application components
from frontend.ui_components import (
    render_header, render_sidebar, render_user_input_form,
    render_career_analysis, render_learning_roadmap, render_market_trends,
    render_chat_interface, render_progress_tracker, render_footer
)
from agents.skillnavigator_crew import skillnavigator_crew
from database.models import db_manager
from config.settings import settings

def main():
    """Main application function."""
    # Render header
    render_header()
    
    # Render sidebar and get navigation
    page, model, analysis_depth = render_sidebar()
    
    # Initialize session state
    if "analysis_results" not in st.session_state:
        st.session_state.analysis_results = None
    
    if "session_id" not in st.session_state:
        st.session_state.session_id = None
    
    # Page routing
    if page == "🏠 Home":
        render_home_page()
    elif page == "💼 Career Analysis":
        render_career_analysis_page()
    elif page == "📚 Learning Path":
        render_learning_path_page()
    elif page == "📊 Market Trends":
        render_market_trends_page()
    elif page == "💬 Chat Assistant":
        render_chat_page()
    elif page == "📈 Progress Tracker":
        render_progress_page()
    
    # Render footer
    render_footer()

def render_home_page():
    """Render the home page with user input form."""
    st.header("🎯 Welcome to SkillNavigator")
    
    st.markdown("""
    **SkillNavigator** is your AI-powered career companion that helps you:
    
    - 🎯 **Discover Career Paths**: Get personalized career recommendations based on your skills and interests
    - 📚 **Create Learning Roadmaps**: Step-by-step learning plans with curated resources
    - 📊 **Analyze Market Trends**: Understand job market demands and salary expectations
    - 💬 **Get Expert Guidance**: Chat with AI agents for personalized advice
    - 📈 **Track Progress**: Monitor your learning journey and career development
    
    ### How it works:
    1. **Tell us about yourself** - Share your skills, interests, and goals
    2. **Get AI analysis** - Our multi-agent system analyzes your profile
    3. **Receive recommendations** - Get personalized career and learning suggestions
    4. **Start your journey** - Follow the roadmap and track your progress
    """)
    
    # User input form
    user_data = render_user_input_form()
    
    if user_data:
        # Validate input
        if not user_data["skills"] or not user_data["interests"] or not user_data["goals"]:
            st.error("Please fill in all required fields (skills, interests, and goals).")
            return
        
        # Show loading state
        with st.spinner("🤖 AI agents are analyzing your profile..."):
            try:
                # Create comprehensive analysis
                results = skillnavigator_crew.create_comprehensive_analysis(
                    skills=user_data["skills"],
                    interests=user_data["interests"],
                    goals=user_data["goals"]
                )
                
                # Store results in session state
                st.session_state.analysis_results = results
                st.session_state.session_id = results.get("session_id")
                
                # Show success message
                st.success("✅ Analysis complete! Check the other tabs to explore your results.")
                
                # Display quick summary
                if "user_profile" in results:
                    profile = results["user_profile"]
                    skills = profile.get("skills", {})
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Experience Level", skills.get("experience_level", "Unknown"))
                    with col2:
                        st.metric("Primary Domain", skills.get("primary_domain", "General"))
                    with col3:
                        tech_skills = skills.get("technical_skills", [])
                        st.metric("Technical Skills", len(tech_skills))
                
            except Exception as e:
                st.error(f"❌ Analysis failed: {str(e)}")
                st.info("Please check your Groq API key and try again.")

def render_career_analysis_page():
    """Render the career analysis page."""
    if st.session_state.analysis_results:
        render_career_analysis(st.session_state.analysis_results)
    else:
        st.info("👈 Please start with the Home page to get your career analysis.")

def render_learning_path_page():
    """Render the learning path page."""
    if st.session_state.analysis_results:
        render_learning_roadmap(st.session_state.analysis_results)
    else:
        st.info("👈 Please start with the Home page to get your learning roadmap.")

def render_market_trends_page():
    """Render the market trends page."""
    if st.session_state.analysis_results:
        render_market_trends(st.session_state.analysis_results)
    else:
        st.info("👈 Please start with the Home page to get market trends analysis.")

def render_chat_page():
    """Render the chat interface page."""
    render_chat_interface()

def render_progress_page():
    """Render the progress tracking page."""
    render_progress_tracker()

def check_environment():
    """Check if the environment is properly configured."""
    if not settings.GROQ_API_KEY:
        st.error("""
        ❌ **Groq API Key Not Found**
        
        Please set up your environment:
        
        1. Copy `env_example.txt` to `.env`
        2. Add your Groq API key to the `.env` file:
           ```
           GROQ_API_KEY=your_groq_api_key_here
           GROQ_MODEL=llama3-8b-8192
           ```
        3. Get your API key from [Groq Console](https://console.groq.com/)
        
        The application will not work without a valid API key.
        """)
        st.stop()

if __name__ == "__main__":
    # Check environment before starting
    check_environment()
    
    # Run the main application
    main()
