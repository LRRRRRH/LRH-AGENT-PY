import asyncio
import os

from langchain_classic.agents import initialize_agent, AgentType
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import StdioServerParameters, stdio_client, ClientSession

from app.bailian.common import llm


async def create_mcp_stdio_client():
    server_params = StdioServerParameters(
        command=os.path.abspath(r"D:\project\python\ai-agent-test\.venv\Scripts\python.exe"),
        args=[r"D:\project\python\ai-agent-test\app\mcp\stdio\mcp_stdio_server.py"]
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            print(tools)
            agent = initialize_agent(
                llm=llm,
                tools=tools,
                agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
                verbose=True
            )
            resp = await agent.ainvoke("1+5-2=?")
            return resp


asyncio.run(create_mcp_stdio_client())
