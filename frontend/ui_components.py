"""
UI Components for SkillNavigator Streamlit frontend.
"""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, Any, List
import pandas as pd

def render_header():
    """Render the application header."""
    st.set_page_config(
        page_title="SkillNavigator - AI Career Path Explorer",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🚀 SkillNavigator")
    st.markdown("### AI-Powered Career Path Explorer & Learning Assistant")
    st.markdown("---")

def render_sidebar():
    """Render the sidebar with navigation and settings."""
    with st.sidebar:
        st.header("🎯 Navigation")
        
        page = st.selectbox(
            "Choose a page:",
            ["🏠 Home", "💼 Career Analysis", "📚 Learning Path", "📊 Market Trends", "💬 Chat Assistant", "📈 Progress Tracker"]
        )
        
        st.markdown("---")
        st.header("⚙️ Settings")
        
        # Model selection
        model = st.selectbox(
            "AI Model:",
            ["llama3-8b-8192", "gemma-7b-it", "mixtral-8x7b-32768"],
            index=0
        )
        
        # Analysis depth
        analysis_depth = st.slider(
            "Analysis Depth:",
            min_value=1,
            max_value=5,
            value=3,
            help="Higher values provide more detailed analysis but take longer"
        )
        
        st.markdown("---")
        st.header("📊 Session Info")
        
        if "session_id" in st.session_state:
            st.info(f"Session: {st.session_state.session_id[:8]}...")
        else:
            st.warning("No active session")
        
        return page, model, analysis_depth

def render_user_input_form():
    """Render the user input form for skills, interests, and goals."""
    st.header("🎯 Tell Us About Yourself")
    
    with st.form("user_profile"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Your Skills")
            skills = st.text_area(
                "Describe your current skills (technical, soft skills, experience):",
                placeholder="e.g., Python programming, project management, 3 years of experience in web development...",
                height=150
            )
            
            experience_level = st.selectbox(
                "Experience Level:",
                ["Beginner", "Intermediate", "Advanced", "Expert"]
            )
        
        with col2:
            st.subheader("Your Interests")
            interests = st.text_area(
                "What interests you? (industries, technologies, work styles):",
                placeholder="e.g., artificial intelligence, remote work, startup culture, data science...",
                height=150
            )
            
            preferred_location = st.selectbox(
                "Preferred Work Location:",
                ["Remote", "Hybrid", "On-site", "Flexible"]
            )
        
        st.subheader("Your Goals")
        goals = st.text_area(
            "What are your career goals? (short-term and long-term):",
            placeholder="e.g., Transition to data science role within 6 months, become a tech lead in 2 years...",
            height=100
        )
        
        timeline = st.slider(
            "Timeline for achieving goals (months):",
            min_value=3,
            max_value=60,
            value=12
        )
        
        submitted = st.form_submit_button("🚀 Start Analysis", type="primary")
        
        if submitted:
            return {
                "skills": skills,
                "interests": interests,
                "goals": goals,
                "experience_level": experience_level,
                "preferred_location": preferred_location,
                "timeline": timeline
            }
    
    return None

def render_career_analysis(results: Dict[str, Any]):
    """Render career analysis results."""
    st.header("💼 Career Analysis Results")
    
    if "error" in results:
        st.error(f"Analysis Error: {results['error']}")
        return
    
    # User Profile Summary
    with st.expander("👤 Your Profile Summary", expanded=True):
        profile = results.get("user_profile", {})
        skills = profile.get("skills", {})
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Experience Level", skills.get("experience_level", "Unknown"))
        
        with col2:
            st.metric("Primary Domain", skills.get("primary_domain", "General"))
        
        with col3:
            tech_skills = skills.get("technical_skills", [])
            st.metric("Technical Skills", len(tech_skills))
        
        # Skills breakdown
        if tech_skills:
            st.subheader("🔧 Your Technical Skills")
            for skill in tech_skills:
                st.write(f"• {skill}")
    
    # Career Analysis
    if "career_analysis" in results:
        st.subheader("🎯 Career Path Recommendations")
        st.markdown(results["career_analysis"])
    
    # Recommendations
    if "recommendations" in results:
        with st.expander("📋 Actionable Recommendations", expanded=True):
            recommendations = results["recommendations"]
            if isinstance(recommendations, dict):
                st.markdown(recommendations.get("recommendations", "No recommendations available."))
            else:
                st.markdown(recommendations)

def render_learning_roadmap(results: Dict[str, Any]):
    """Render learning roadmap visualization."""
    st.header("📚 Learning Roadmap")
    
    if "learning_resources" in results:
        resources = results["learning_resources"]
        
        if resources:
            st.subheader("🎓 Recommended Learning Resources")
            
            for i, resource_group in enumerate(resources):
                if isinstance(resource_group, dict) and "web_resources" in resource_group:
                    web_resources = resource_group["web_resources"]
                    
                    if web_resources:
                        st.write(f"**Resources for: {resource_group.get('skill', 'Unknown Skill')}**")
                        
                        for resource in web_resources:
                            with st.container():
                                col1, col2 = st.columns([3, 1])
                                
                                with col1:
                                    st.write(f"**{resource.get('title', 'Unknown Title')}**")
                                    st.write(f"Platform: {resource.get('platform', 'Unknown')}")
                                    if resource.get('free'):
                                        st.success("🆓 Free Resource")
                                
                                with col2:
                                    if resource.get('url'):
                                        st.link_button("🔗 Visit", resource['url'])
                        
                        st.markdown("---")

def render_market_trends(results: Dict[str, Any]):
    """Render market trends analysis."""
    st.header("📊 Market Trends Analysis")
    
    if "career_analysis" in results:
        st.markdown(results["career_analysis"])
    
    # Create sample market data visualization
    st.subheader("📈 Sample Market Trends")
    
    # Sample data for visualization
    job_titles = ["Data Scientist", "Software Engineer", "Product Manager", "UX Designer", "DevOps Engineer"]
    demand_scores = [85, 92, 78, 82, 88]
    salary_ranges = [80000, 95000, 85000, 75000, 90000]
    
    # Demand vs Salary scatter plot
    fig = px.scatter(
        x=salary_ranges,
        y=demand_scores,
        text=job_titles,
        title="Job Demand vs Salary Range",
        labels={"x": "Average Salary ($)", "y": "Demand Score (%)"}
    )
    
    fig.update_traces(textposition="top center")
    st.plotly_chart(fig, use_container_width=True)

def render_chat_interface():
    """Render the chat interface."""
    st.header("💬 Chat with SkillNavigator")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me about career paths, learning resources, or market trends..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Display assistant response
        with st.chat_message("assistant"):
            response = f"I understand you're asking about: {prompt}. This is a placeholder response. In the full implementation, this would connect to the CrewAI agents for a comprehensive answer."
            st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})

def render_progress_tracker():
    """Render the progress tracking interface."""
    st.header("📈 Progress Tracker")
    
    # Sample progress data
    st.subheader("🎯 Learning Goals Progress")
    
    goals_data = {
        "Goal": ["Learn Python", "Complete Data Science Course", "Build Portfolio Project", "Network with Professionals"],
        "Progress": [75, 45, 30, 60],
        "Status": ["In Progress", "In Progress", "Not Started", "In Progress"]
    }
    
    df = pd.DataFrame(goals_data)
    
    # Progress bars
    for index, row in df.iterrows():
        st.write(f"**{row['Goal']}**")
        progress_bar = st.progress(row['Progress'] / 100)
        st.write(f"Status: {row['Status']} ({row['Progress']}%)")
        st.markdown("---")
    
    # Timeline visualization
    st.subheader("📅 Learning Timeline")
    
    # Sample timeline data
    timeline_data = {
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Milestone": ["Start Python", "Complete Basics", "Begin Projects", "Advanced Topics", "Portfolio", "Job Search"],
        "Completion": [100, 80, 60, 40, 20, 0]
    }
    
    timeline_df = pd.DataFrame(timeline_data)
    
    fig = px.line(
        timeline_df,
        x="Month",
        y="Completion",
        title="Learning Progress Timeline",
        markers=True
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_footer():
    """Render the application footer."""
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>🚀 SkillNavigator - AI-Powered Career Path Explorer</p>
            <p>Built with CrewAI, Groq API, and Streamlit</p>
        </div>
        """,
        unsafe_allow_html=True
    )
