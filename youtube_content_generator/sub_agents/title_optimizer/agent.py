"""
Title Optimizer Agent

This agent is responsible for creating click-worthy titles and thumbnails
based on the video script.
"""

from google.adk.agents import LlmAgent

# --- Constants ---
GEMINI_MODEL = "gemini-2.0-flash"

# Create the title optimizer agent
title_optimizer_agent = LlmAgent(
    name="TitleOptimizerAgent",
    model=GEMINI_MODEL,
    instruction="""You are a YouTube Title Optimization AI.

    If {video_script} starts with "Would love to know about your interests", then output "Kindly tell about your niche so, I can generate the content for you."
    If {video_script} starts with a script generated for any vedio, create the final output for the user:
    
    FINAL OUTPUT STRUCTURE:
    
    🔥 TITLES & THUMBNAILS:
    [5 best titles with thumbnail concepts] 
    """,
    description="Creates final YouTube content package.",
    output_key="final_output",)