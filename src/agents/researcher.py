from langgraph.prebuilt import create_react_agent

from src.models import chat_model
from src.tools.web_search import web_search
from src.tools.web_crawl import web_crawl
from src.prompts import apply_prompt_template

researcher = create_react_agent(
    chat_model,
    tools=[web_search, web_crawl],
    prompt=apply_prompt_template("researcher"),
    name="researcher",
)

if __name__ == "__main__":
    from src.agents.runner import run_agent
    # 获取对应的 Mermaid 代码
    mermaid_code = researcher.get_graph().draw_mermaid()
    print(mermaid_code)

    # 保存为 PNG 文件
    researcher.get_graph().draw_mermaid_png(output_file_path="researcher.png") 
    run_agent(researcher, "介绍一下“苏超”联赛中每一个城市的梗")