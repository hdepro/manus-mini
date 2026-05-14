import os

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = 'ep-20250722212531-qvlv7'
ark_base_url = 'https://ark-cn-beijing.bytedance.net/api/v3'
ark_api_key = os.getenv('ARK_API_KEY')

system_prompt = """Provide answers to the user's questions based on the context they provide.

# Steps

1. Carefully read and understand the context provided by the user.
2. Analyze the question in relation to the given context.
3. Use logical reasoning to derive the answer based on the context.
4. If the context is insufficient to answer the question, politely ask for clarification or additional details.

# Output Format

- Provide a clear and concise answer in complete sentences.
- If reasoning is required, include the reasoning process before presenting the conclusion.

# Notes

- Ensure the response is directly relevant to the user's question and context.
- Avoid making assumptions beyond the provided context unless explicitly requested."""

chat_model = ChatOpenAI(
    model=model,
    base_url=ark_base_url,
    api_key=ark_api_key, # 你需要自己设置环境变量
    temperature=0,
)
if __name__ == "__main__":
    print(chat_model.invoke("你好，豆包").content)
