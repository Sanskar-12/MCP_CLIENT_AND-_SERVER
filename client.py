from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq
import asyncio
from dotenv import load_dotenv
import os


load_dotenv()

async def main():
    # Creating MCP client
    client=MultiServerMCPClient(
        {
            "math": {
                "command":"python",
                "args":["mathserver.py"], # Give absolute path
                "transport":"stdio"
            },
            "weather":{
                "url":"http://127.0.0.1:8000/mcp", # Give server url
                "transport":"streamable_http"
            }
        }
    )

    os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY") # type: ignore

    tools=await client.get_tools()

    model=ChatGroq(
        model="llama-3.1-8b-instant"
    )

    agent=create_agent(
        tools=tools,
        model=model
    )

    math_response=await agent.ainvoke(
        {
            "messages":[
                {
                    "role":"user",
                    "content":"What is (3+5)"
                }
            ]
        }
    )

    print("Math Response : ",math_response['messages'][-1].content)

    weather_response=await agent.ainvoke(
        {
            "messages":[
                {
                    "role":"user",
                    "content":"Use only provided tools,What is the weather in california"
                }
            ]
        }
    )

    print("Math Response : ",weather_response['messages'][-1].content)


asyncio.run(main())






