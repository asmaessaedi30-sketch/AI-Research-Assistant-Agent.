from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from pydantic import BaseModel, Field
from my_agent_tools import search_tool, wiki_tool, save_tool

# 1. Load your .env file
load_dotenv()

# 2. Define the expected output structure using Pydantic
class ResearchOutput(BaseModel):
    topic: str = Field(description="The topic that was researched")
    summary: str = Field(description="A comprehensive summary of the research findings")
    sources: list[str] = Field(description="List of sources used")
    tools_used: list[str] = Field(description="List of tools utilized during the research")

# 3. Initialize the model with the CORRECT API ID
# This fixes the 404 NotFoundError!
llm = ChatAnthropic(model='claude-sonnet-4-6')


tools = [search_tool, wiki_tool, save_tool]

# 5. Create the modern agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
        "You are an expert research assistant. Research the topic thoroughly. "
        "Keep track of any tools and sources you use."
    )
)

# 6. Run the agent to get raw research data
query = input("What can I help you research? ")
agent_response = agent.invoke({"messages": [{"role": "user", "content": query}]})

# Extract the text content from the agent's final message
raw_context = agent_response["messages"][-1].content

# 7. Use structured output to format it into your Pydantic schema
structured_llm = llm.with_structured_output(ResearchOutput)
final_parsed_result = structured_llm.invoke(
    f"Based on this research context, format the output cleanly: {raw_context}"
)

# 8. Print your beautifully structured JSON
print(final_parsed_result.model_dump_json(indent=2))

