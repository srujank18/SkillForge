"""
Configuration settings for SkillNavigator application.
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    """Application settings and configuration."""
    
    # Groq API Configuration
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = os.getenv("GROQ_MODEL", "llama3-8b-8192")
    
    # Database Configuration
    DATABASE_URL = "sqlite:///skillnavigator.db"
    
    # Application Configuration
    APP_NAME = "SkillNavigator"
    APP_VERSION = "1.0.0"
    
    # Agent Configuration
    MAX_AGENT_ITERATIONS = 3
    AGENT_TIMEOUT = 300  # seconds
    
    # Web Scraping Configuration
    REQUEST_TIMEOUT = 10
    MAX_RESULTS_PER_SEARCH = 5
    
    # Learning Resource Sources
    LEARNING_PLATFORMS = [
        "coursera.org",
        "edx.org", 
        "khanacademy.org",
        "freecodecamp.org",
        "w3schools.com",
        "geeksforgeeks.org",
        "tutorialspoint.com"
    ]

# Global settings instance
settings = Settings()
