# SkillNavigator - AI-Powered Career Path Explorer

A full-stack Python application that uses CrewAI to create a multi-agent AI system for career exploration and skill development recommendations.

## Features

- **Multi-Agent AI System**: Career Advisor, Learning Path Agent, and Job Market Analyst collaborate to provide comprehensive career guidance
- **Personalized Recommendations**: Custom career trajectories based on user skills, interests, and goals
- **Learning Roadmaps**: Step-by-step skill development plans
- **Resource Discovery**: Curated free learning resources from the web
- **Interactive UI**: Streamlit-based chat interface with visual career roadmaps
- **Persistent Storage**: SQLite database for saving user sessions and recommendations

## Architecture

```
SkillNavigator/
├── agents/           # CrewAI agent modules
├── tools/            # Custom tools for web scraping and APIs
├── database/         # Database models and operations
├── utils/            # Utility functions and helpers
├── frontend/         # Streamlit UI components
├── config/           # Configuration files
└── main.py          # Main application entry point
```

## Setup

1. **Clone the repository**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   - Copy `env_example.txt` to `.env`
   - Add your Groq API key to the `.env` file

4. **Run the application**:
   ```bash
   streamlit run main.py
   ```

## Usage

1. Open the application in your browser
2. Enter your current skills, interests, and career goals
3. Chat with the AI system to explore career paths
4. View personalized learning roadmaps and resource recommendations
5. Save and revisit your career development plan

## Technologies Used

- **CrewAI**: Multi-agent orchestration framework
- **Groq API**: Fast LLM inference (Gemma/LLaMA models)
- **Streamlit**: Interactive web interface
- **SQLite**: Persistent data storage
- **BeautifulSoup**: Web scraping for learning resources
- **Plotly**: Interactive visualizations

## License

MIT License
