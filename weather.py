from mcp.server.fastmcp import FastMCP

# Creating MCP server
mcp=FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:
    """
    Get the weather of the location
    """
    return "It's always raining in Calfornia"

# streamable-http transport will run on a uri and port like a server

if __name__=="__main__":
    mcp.run(transport="streamable-http")