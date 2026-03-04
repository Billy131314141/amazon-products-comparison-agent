import os
from dotenv import load_dotenv
from crewai import Crew

from agents import CustomAgents
from tasks import CustomTasks

load_dotenv()  # Loads .env (including SERPAPI_API_KEY)

agents = CustomAgents()
tasks = CustomTasks()
product = input("Product to compare: ").strip()
regions = ["amazon.com", "amazon.co.uk", "amazon.de"]

analyst = agents.analyst()
researcher = agents.researcher()
search_task = tasks.search_task(researcher, product, regions)
compare_task = tasks.compare_task(analyst, product, context=[search_task])


crew = Crew(agents=[researcher, analyst], tasks=[search_task, compare_task], verbose=True)
result = crew.kickoff()
print(result)