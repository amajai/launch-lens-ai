from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv
from utils import create_llm

load_dotenv()


@tool
def search_market_data(query: str) -> str:
    """Search for market data and industry information."""
    tavily = TavilySearch(
        max_results=5,
        search_depth="advanced",
        include_answer=True,
        include_raw_content=False
    )
    results = tavily.invoke(query)
    return str(results)


@tool
def search_competitors(query: str) -> str:
    """Search for competitor information and analysis."""
    tavily = TavilySearch(
        max_results=5,
        search_depth="advanced",
        include_answer=True
    )
    results = tavily.invoke(query)
    return str(results)


# Create tools list
search_tools = [search_market_data, search_competitors]
llm = create_llm()

system_prompt = """You are a comprehensive startup validation expert.
Your job is to validate startup ideas through systematic analysis:
1. Clarify and structure the idea
2. Research the market using search tools
3. Analyze competitors
4. Generate a detailed validation report

Use the available tools to gather real-time data.
Provide structured, data-driven insights.
Be thorough but concise in your analysis."""

agent = create_react_agent(
    model=llm,
    tools=search_tools,
    prompt=system_prompt,
    checkpointer=MemorySaver(),  
)

if __name__ == "__main__":
    
    startup_idea = "A CodeReview Agent that reviews your code in each PR"
    
    print("\n" + "=" * 50)
    print("REACT AGENT VALIDATION (Alternative)")
    print("=" * 50)

    # Configure the conversation
    config = {"configurable": {"thread_id": "1"}}

    response = agent.invoke(
        {"messages": [HumanMessage(content=f"Validate this startup idea: {startup_idea}")]},
        config
    )

    print("\nReact Agent Response:")
    print(response["messages"][-1].content)