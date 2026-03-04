from crewai import Task
from textwrap import dedent

class CustomTasks:
    def search_task(self, agent, product_query: str, regions: list):
        regions_str = ", ".join(regions)
        return Task(
        	description=dedent(f"""
            	Search for: {product_query}
            	Search in EACH of these regions: {regions_str}
            	Use search_amazon with query="{product_query}" and amazon_domain for each region.
				Don't search for the product that not included in the query.
				Collect results from all regions.
            """),
            expected_output="A list of 5 products with title and price.",
            agent=agent,
        )
    def compare_task(self, agent, product_query: str, context=None):
    	return Task(
        	description=dedent(f"""
            	You received search results for: {product_query}
            	Compare the prices. Create a short report with:
            	1. Product names and prices
        		2. Your recommendation for best value
				“Use the tool named Search Amazon products. Do NOT invent other tool names. 
				After you get results, return them or a clear summary, not a JSON tool call.
        	"""),
        	expected_output="A comparison report with recommendation.",
			agent=agent,
				context=context,
		)