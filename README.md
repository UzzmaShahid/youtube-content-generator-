# YouTube Content Generator

AI-powered pipeline that generates complete YouTube content using sequential agents.

##  Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Setup environment
echo "GOOGLE_API_KEY=your_key_here" > .env

# 3. Run the agent
adk web
```

## Workflow
Input Topic → Idea Generation → Script Writing → Title Optimization → Final Content

## Requirements
Google ADK

Gemini API access

Python 3.9+

Add your GOOGLE_API_KEY to .env file (not committed to Git).

## Project Structure
youtube-content-generator/
├── .env
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── youtube_content_generator/
    ├── __init__.py
    ├── agent.py
    └── sub_agents/
        ├── __init__.py
        ├── idea_generator/
        │   ├── __init__.py
        │   └── agent.py
        ├── script_writer/
        │   ├── __init__.py
        │   └── agent.py
        └── title_optimizer/
            ├── __init__.py
            └── agent.py