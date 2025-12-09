import asyncio

from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from mcp import StdioServerParameters, stdio_client, ClientSession

from app.bailian.common import llm


async def mcp_playwright_client():
    server_params = StdioServerParameters(
        command="node",
        args=[r"D:\software\nvm\v22.9.0\node_modules\@executeautomation\playwright-mcp-server\dist\index.js"],
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            print(tools)
            agent = create_react_agent(
                model=llm,
                tools=tools,
                debug=True
            )
            resp = await agent.ainvoke(input={"message": [("user", "在百度中查询北京今天的天气")]})
            print(resp)


asyncio.run(mcp_playwright_client())
