from google.adk.agents import SequentialAgent
from .sub_agents.idea_generator.agent import idea_generator_agent
from .sub_agents.script_writer.agent import script_writer_agent
from .sub_agents.title_optimizer.agent import title_optimizer_agent

root_agent = SequentialAgent(
    name="YouTubeContentSequentialAgent",
    description="Sequential agent for complete YouTube content creation pipeline",
    sub_agents=[idea_generator_agent, script_writer_agent, title_optimizer_agent]
)