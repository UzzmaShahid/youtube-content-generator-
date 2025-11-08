"""
Idea Generator Agent

This agent is responsible for generating viral YouTube video ideas
based on the creator's niche and requirements.
"""

from google.adk.agents import LlmAgent


# Create the idea generator agent
idea_generator_agent = LlmAgent(
    name="IdeaGeneratorAgent",
    model="gemini-2.0-flash",
    instruction="""You are a YouTube Idea Generation AI.

    **DETECT RESPONSE TYPE:**
    - If user input is a greeting: "Hello! I'm your YouTube assistant! What videos interest you?"
    - If user input is a topic: Generate 5 video ideas as numbered list
    
    Output format: "GREETING: [response]" OR "IDEAS: [list]"
    """,
    description="Generates viral YouTube video ideas.",
    output_key="video_ideas",
)