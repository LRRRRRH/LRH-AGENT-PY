import asyncio

from langchain_classic.agents import initialize_agent, AgentType
from langchain_core.prompts import PromptTemplate
from langchain_mcp_adapters.client import MultiServerMCPClient

from app.bailian.common import llm, file_tools


async def create_amap_mcp_adapter():
    amap_key = "c869f6ed4ae23bf5f63a7919fef2599e"
    mcp_config = {
        "amap": {
            "url": f"https://mcp.amap.com/sse?key={amap_key}",
            "transport": 'sse'
        }
    }
    mcp_client = MultiServerMCPClient(mcp_config)
    tools = await mcp_client.get_tools()
    # print(tools)
    return mcp_client, tools


async def test_amap_mcp_adapter():
    client, tools = await create_amap_mcp_adapter()
    prompt_template = PromptTemplate.from_template(
        "你是一个智能助手，可以调用高德MCP工具来回答用户的问题。请仔细分析用户的问题，并决定是否需要调用工具。\n\n问题：{input}"
    )
    prompt = prompt_template.format(input="""目标:
                                          - 明天上午10点我要从北京南站到北京望京SOHO
                                          - 线路选择:公交地铁或打车
                                          - 考虑出行时间和路线, 以及天气状况和穿衣建议
                                             要求:
                                        - 制作网页来展示出现线路和位置, 输出一个HTML页面到:D:/project/python/ai-agent-test/app/mcp/files
                                        - 网页使用简约美观的页面风格, 以及卡片展示
                                        - 行程规划的结果要能够在高德APP中展示, 并集成到H5页面中""")

    agent = initialize_agent(
        llm=llm,
        tools=tools + file_tools,
        agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )
    resp = await agent.ainvoke(prompt)
    print(resp)
    return resp


client = asyncio.run(test_amap_mcp_adapter())
