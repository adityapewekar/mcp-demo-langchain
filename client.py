from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent
load_dotenv()

import asyncio 

async def main():
    client=MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":["mathserver.py"],
                "transport":"stdio"
            },
            "weather":{
                "url":"http://127.0.0.1:8000/mcp",
                "transport":"streamable_http"
            }
        }
    )

    import os
    os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")

    tools=await client.get_tools()
    model=ChatOpenAI()
    agent=create_react_agent(
        model,tools
    )

    math_response=await agent.ainvoke(
        {"messages":[{"role":"user","content": "whats (3+5)*12 ? "}]}
    )

    print("Math Response:", math_response["messages"][-1].content)


    weather_response=await agent.ainvoke(
        {"messages":[{"role":"user","content":"What the weather in califronia ?"}]}
    )

    print("Weather Response:",weather_response["messages"][-1].content)
asyncio.run(main())