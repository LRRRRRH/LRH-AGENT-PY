from langchain_core.tools import tool

from app.bailian.common import llm, few_shot_prompt


@tool(
    description="useful when you want to add two numbers together",
    args_schema={
        "a": {"type": "string", "description": "the first number"},
        "b": {"type": "string", "description": "the second number"},
    },
    return_direct=True

)
def add(a, b):
    """Add two numbers together."""
    return a + b


def create_calc_tool():
    return [add]


calc_tools = create_calc_tool()
llm_with_tool = llm.bind_tools([add])

chain = few_shot_prompt | llm_with_tool

resp = chain.invoke({"input": "使用工具，100+100"})
print(resp)

for tool_call in resp.tool_calls:
    print(tool_call)
    args = tool_call["args"]
    func_name = tool_call["name"]
    print(func_name, args)
    tool_func = create_calc_tool[func_name]
    result = tool_func.invoke(args)
    print(result)
