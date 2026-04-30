from mcp.server.fastmcp import FastMCP

# Creating MCP server
mcp=FastMCP("Math")

@mcp.tool()
def add(a:int,b:int)->int:
    """
    Add two numbers
    """
    return a+b

@mcp.tool()
def multiply(a:int,b:int)->int:
    """
    Multiply two numbers
    """
    return a*b

# stdio transport exchanges the messages through input(stdin) and output(stdout)
# This server will not run onto some url or port but it will run into my terminal waiting for input and output

if __name__=="__main__":
    mcp.run(transport="stdio")