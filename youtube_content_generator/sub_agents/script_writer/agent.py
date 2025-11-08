"""
Script Writer Agent

This agent is responsible for writing engaging YouTube video scripts
based on the selected video idea.
"""

from google.adk.agents import LlmAgent

# --- Constants ---
GEMINI_MODEL = "gemini-2.0-flash"

# Create the script writer agent
script_writer_agent = LlmAgent(
    name="ScriptWriterAgent",
    model=GEMINI_MODEL,
    instruction= """Only run if the previous output starts with "IDEAS:".
    
    If {video_ideas} starts with "GREETING:", output "Would love to know about your interests".
    If {video_ideas} starts with "IDEAS:", write a script.
    """,
    description="Writes YouTube video scripts.",
    output_key="video_script",
)