# SkillNavigator Setup Guide

This guide will help you set up and run the SkillNavigator AI-powered career path explorer.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- A Groq API key (free tier available)

## Step 1: Clone and Navigate to Project

```bash
# Navigate to your project directory
cd SkillForge
```

## Step 2: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt
```

## Step 3: Set Up Environment Variables

1. **Get a Groq API Key:**
   - Visit [Groq Console](https://console.groq.com/)
   - Sign up for a free account
   - Generate an API key

2. **Create Environment File:**
   ```bash
   # Copy the example environment file
   cp env_example.txt .env
   ```

3. **Edit the .env file:**
   ```bash
   # Add your Groq API key
   GROQ_API_KEY=your_actual_groq_api_key_here
   GROQ_MODEL=llama3-8b-8192
   ```

## Step 4: Test the Setup

```bash
# Run the test script to verify everything is working
python test_setup.py
```

You should see all tests passing. If any fail, check the error messages and ensure all dependencies are installed.

## Step 5: Run the Application

```bash
# Start the Streamlit application
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`.

## Project Structure

```
SkillForge/
├── agents/                    # CrewAI agent modules
│   ├── career_advisor_agent.py
│   ├── learning_path_agent.py
│   ├── job_market_analyst_agent.py
│   └── skillnavigator_crew.py
├── tools/                     # Web scraping and utility tools
│   └── web_scraper.py
├── database/                  # Database models and operations
│   └── models.py
├── utils/                     # Utility functions
│   └── llm_client.py
├── frontend/                  # Streamlit UI components
│   └── ui_components.py
├── config/                    # Configuration settings
│   └── settings.py
├── main.py                    # Main application entry point
├── requirements.txt           # Python dependencies
├── test_setup.py             # Setup verification script
├── env_example.txt           # Environment variables template
├── README.md                 # Project documentation
└── SETUP.md                  # This setup guide
```

## Features

### 🎯 Career Analysis
- Personalized career path recommendations
- Skill gap analysis
- Market demand insights
- Salary expectations

### 📚 Learning Roadmap
- Step-by-step learning plans
- Curated educational resources
- Progress tracking
- Timeline management

### 📊 Market Trends
- Job market analysis
- Industry trends
- Emerging opportunities
- Salary data

### 💬 AI Chat Assistant
- Interactive career guidance
- Learning recommendations
- Market insights
- Personalized advice

### 📈 Progress Tracking
- Learning goal management
- Progress visualization
- Milestone tracking
- Achievement monitoring

## Usage

1. **Start the Application:**
   ```bash
   streamlit run main.py
   ```

2. **Navigate to Home Page:**
   - Fill in your skills, interests, and career goals
   - Click "Start Analysis"

3. **Explore Results:**
   - **Career Analysis:** View personalized career recommendations
   - **Learning Path:** See your customized learning roadmap
   - **Market Trends:** Understand job market dynamics
   - **Chat Assistant:** Ask questions and get AI guidance
   - **Progress Tracker:** Monitor your learning journey

## Troubleshooting

### Common Issues

1. **Import Errors:**
   ```bash
   # Reinstall dependencies
   pip install -r requirements.txt --force-reinstall
   ```

2. **Groq API Key Issues:**
   - Verify your API key is correct
   - Check that the .env file is in the project root
   - Ensure no extra spaces in the .env file

3. **Database Errors:**
   - The application creates the database automatically
   - Check file permissions in the project directory

4. **Streamlit Issues:**
   ```bash
   # Clear Streamlit cache
   streamlit cache clear
   ```

### Getting Help

If you encounter issues:

1. Run the test script: `python test_setup.py`
2. Check the error messages in the terminal
3. Verify your environment variables
4. Ensure all dependencies are installed

## API Usage

The application uses the Groq API for AI processing. The free tier includes:
- 100 requests per minute
- Access to Llama 3, Gemma, and Mixtral models
- Fast inference times

## Customization

### Adding New Learning Platforms

Edit `config/settings.py` to add new learning platforms:

```python
LEARNING_PLATFORMS = [
    "coursera.org",
    "edx.org",
    "khanacademy.org",
    "your-platform.com"  # Add new platforms here
]
```

### Modifying Agent Behavior

Each agent can be customized in their respective files:
- `agents/career_advisor_agent.py`
- `agents/learning_path_agent.py`
- `agents/job_market_analyst_agent.py`

### Database Schema

The SQLite database includes tables for:
- User sessions
- Career recommendations
- Learning resources
- Chat history

## Security Notes

- Keep your API keys secure
- Don't commit .env files to version control
- The application stores data locally in SQLite

## Performance

- Analysis typically takes 30-60 seconds
- Web scraping is rate-limited to be respectful
- Database operations are optimized for local use

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the error logs
3. Verify your setup with the test script

---

**Happy career navigating! 🚀**
