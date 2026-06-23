import builtins
import uuid
builtins.uuid=uuid
from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import Tool
from datetime import datetime
import os
os.environ["WIKIPEDIA_USER_AGENT"] = "MyResearchAgent/1.0 (contact: asmaessaedi30@gmail.com)"

def save_to_txt(data:str, filename:str="research_output.txt"):
    timestamp = datetime.now().strftime("%y-%m-%d %H:%M:%S")
    formatted_text = f"--- Research output ---\n\n{timestamp}\n{data}\n\n"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)
    return f"Data successfully saved to{filename}"
# we called the Tool class from langchain_core.tools and it is reqiured that these parameters are named that way
# name, func, description

# here we call Tool() and hand it three parameters to build a neat package that an AI can Understand
save_tool = Tool(
    name = "save_text_to_file", # it can be any string but shouldnot have any spaces
    func= save_to_txt,# the name of the file
    description="Saves structured research data to a text file.",

)

# instantiates a pre-made search engine engine.
#pass its internal running capability (search.run) into a standard LangChain Tool wrapper.
search = DuckDuckGoSearchRun()
search_tool = Tool(
    name = "search",
    func=search.run,# this part is constant becuase DuckDuckGoSearchRun object requires an invokation to its .run()
    description="Search the web for information",

)

#api_wrapper=, top_k_result=, and doc_content_chars_max= are strict rules defined inside the Wikipedia integration library.
api_wrapper = WikipediaAPIWrapper(top_k_result=1, doc_content_chars_max=100)

wiki_tool = WikipediaQueryRun(
    api_wrapper=api_wrapper,
    handle_tool_error=True)

