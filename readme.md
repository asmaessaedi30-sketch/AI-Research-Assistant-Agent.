AI Research Assistant Agent
##Description:
This agent takes an input from the user, uses the tools I provided it with, along with the Anthropic API connection, structures the output in the schema defined in the ResearchOutput class, and presents it in a cleanly organized file.

##Requirements:
Various libraries were installed, including the following:
1/ load_dotenv to access the API stored in the .env
2/ from langchain.agents, the create_agent function was imported to create the agent.
3/ from langchain_anthropic, ChatAnthropic class was imported, so the LLM can be initialized.
4/ BaseModel and Field were also uploaded from Pydantic
5/ lastly the tools that have been created in `my_agent_tools.py file`.


# Project Functions
* First, the model was initialized with the correct API connection. ChatAnthropic from langchain_anthropic was used, and the model was set to "claude-sonnet-4-6" as the latest anthropic version.

* A class, namely ResearchOutput, was created, where the structure of the output was defined. This class inherits from the BaseModel functions, and new fields, like topic, summary, tools_used, and sources, along with their types, were added. 

* create_agent from langchain.agents was used to create the agent. Model sets to llm, tools to the tools created in my_agent_tools.py file, and system prompt.

* The built-in Python function input was used to get input from the user. The output was stored in a query variable. The ".invoke" function was used to wake up the agent. This function accepts only dictionaries with a "messages" key and a list of dictionary values where the message history is stored. The dictionary inside the list has two keys: "content" and "role". The user was passed as the value for the key "role" and the query as the value for the "content" key.

* The agent uses the DuckDuckGo search and wiki_tool to get a response to the user's inquiry. However, the response will contain metadata in addition to the actual response. The name of the dictionary "agent_response" will be used to access the key "messages"[-1]
Instructs Python to grab the last message, and ".content" ignores the metadata and gets the actual response. 

* In a structured_llm variable, a with_structured_output function from langchain_anthropic was used, and the class ResearchOutput was passed as an argument, so the output of the llm matches the pre-built class schema.

* The structured LLM wrapper (structured_llm) was invoked by passing an f-string that contains the raw context as an argument. The Anthropic model reads this text and extracts the data to match the pre-built ResearchOutput class.


* The final output was clean and presented neatly with the model_dump_json function, which converts the Pydantic object to a JSON string.

