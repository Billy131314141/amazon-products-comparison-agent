from crewai import Agent, LLM
from crewai.tools.base_tool import Tool
from tools.amazon_search_tools import search_amazon

# Convert LangChain tool to CrewAI format before passing to Agent
amazon_search_tool = Tool.from_langchain(search_amazon)

class CustomAgents:
    def __init__(self):
        self.llm = LLM(model="ollama/phi3:latest")

    def researcher(self):
        return Agent(
            role="Amazon Product Researcher",
            backstory="You search Amazon for products and collect prices.",
            goal="Find products on Amazon and return their titles and prices.",
            tools=[amazon_search_tool],  # Use the converted tool
            llm=self.llm,
            verbose=True,
        )

    def analyst(self):
    	return Agent(
        	role="Price Comparison Analyst",
        	backstory="You compare prices across regions and recommend the best deal.",
        	goal="Compare prices and produce a clear comparison report.",
        	llm=self.llm,
        	verbose=True,
    	)