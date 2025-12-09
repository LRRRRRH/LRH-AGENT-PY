from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain.agents.structured_output import ToolStrategy
from langchain_core.messages import ToolMessage
from pydantic import BaseModel, Field

from app.bailian.common import llm, create_calc_tool

tools = create_calc_tool()


@wrap_tool_call
def handle_tool_errors(request, handler):
    """Handle tool execution errors with custom messages."""
    try:
        return handler(request)
    except Exception as e:
        # Return a custom error message to the model
        return ToolMessage(
            content=f"Tool error: Please check your input and try again. ({str(e)})",
            tool_call_id=request.tool_call["id"]
        )


agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[handle_tool_errors]
)


# result = agent.invoke(
#     {"messages": [{"role": "user", "content": "调用工具，200+200=?"}]}
# )
# print(result)

# @tool
# def search(query: str) -> str:
#     """Search for information."""
#     return f"Results for: {query}"
#
# @tool
# def get_weather(location: str) -> str:
#     """Get weather information for a location."""
#     return f"Weather in {location}: Sunny, 72°F"
#
# agent = create_agent(llm, tools=[search, get_weather])
# result = agent.invoke(
#     {"messages": [{"role": "user", "content": "What's the weather in San Francisco?"}]}
# )
# print(result)


# 结构化输出
class ContactInfo(BaseModel):
    output: str=Field(description="the output result")


agent = create_agent(
    model=llm,
    tools=tools,
    response_format=ToolStrategy(ContactInfo)
)

result = agent.invoke({
    "messages": [{"role": "user", "content": "100+200=?"}]
})

print(result)
# class ContactInfo(BaseModel):
#     name: str
#     email: str
#     phone: str
#
#
# agent = create_agent(
#     model=llm,
#     tools=tools,
#     response_format=ToolStrategy(ContactInfo)
# )
#
# result = agent.invoke({
#     "messages": [{"role": "user", "content": "Extract contact info from: John Doe, john@example.com, (555) 123-4567"}]
# })
# print(result)
