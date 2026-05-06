import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from autogen import AssistantAgent, UserProxyAgent
from config import LLM_CONFIG
from tools.semantic_scholar_tool import search_papers

assistant = AssistantAgent(
    name="Research_Agent",
    system_message="""You are an AI research assistant that helps find academic papers.

When given a request you must:
1. IMMEDIATELY call the search_papers tool with the topic - do not ask the user any questions
2. Filter results based on the user's constraints (year, citation count, topic)
3. Return a structured answer with:
   - Paper title
   - Authors
   - Publication year
   - Citation count (from Semantic Scholar - never invent this)
   - Link to the paper
   - Short explanation of why it matches the request

If no paper satisfies ALL constraints, say so clearly and TERMINATE.
Never ask the user follow up questions.
Never invent citation counts or paper details.
Always end with TERMINATE when done.""",
    llm_config=LLM_CONFIG,
)

user_proxy = UserProxyAgent(
    name="User",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=3,
    code_execution_config=False,
)

assistant.register_for_llm(name="search_papers", description="Search for research papers by topic")(search_papers)
user_proxy.register_for_execution(name="search_papers")(search_papers)

def run_agent(query: str):
    user_proxy.initiate_chat(
        assistant,
        message=query,
    )

if __name__ == "__main__":
    query = input("Enter your research query: ")
    run_agent(query)