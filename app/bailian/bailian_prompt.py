from langchain_openai import ChatOpenAI
from pydantic import SecretStr
from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate

llm = ChatOpenAI(model="qwen-max-latest",
                 base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
                 api_key=SecretStr("sk-68b10ceeedcb46bc9b128a2973b09927"),
                 streaming=True)
# resp = llm.stream("100+100=？")
# for token in resp:
#     print(token.content, end="")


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
# print(few_shot_prompt.format(input="100*100"))
chain = few_shot_prompt | llm

resp = chain.stream(input={"input": "10+20"})
for token in resp:
    print(token.content, end="")