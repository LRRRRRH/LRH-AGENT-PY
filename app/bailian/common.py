from langchain_community.agent_toolkits import FileManagementToolkit
from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from pydantic import SecretStr, BaseModel, Field

llm = ChatOpenAI(model="qwen3-235b-a22b",
                 base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
                 api_key=SecretStr("sk-68b10ceeedcb46bc9b128a2973b09927"),
                 streaming=True)

few_shot_prompt = FewShotPromptTemplate(
    examples=[
        {"input": "100+100", "output": "200"},
        {"input": "100-100", "output": "0"},
    ],
    example_prompt=PromptTemplate(
        input_variables=["input", "output"],
        template="Input: {input}\nOutput: {output}",
    ),
    prefix="以下是一些数学问题的示例:",
    suffix="Input: {input}\nOutput:",
    input_variables=["input"],
)


class addInputArgs(BaseModel):
    a: int = Field(description="the first number")
    b: int = Field(description="the second number")


@tool(
    description="useful when you want to add two numbers together",
    args_schema=addInputArgs,
)
def add(a, b):
    """Add two numbers together."""
    return a + b


def create_calc_tool():
    return [add]


#
# calc_tools = create_calc_tool()
# llm_with_tool = llm.bind_tools([add])
file_toolkit = FileManagementToolkit(root_dir="/app/mcp/amap/files")
file_tools = file_toolkit.get_tools()
