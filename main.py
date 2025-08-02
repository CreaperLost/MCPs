from mcp.server import FastMCP

mcp = FastMCP(
    name="Calculator",
    host="0.0.0.0", # Localhost for testing
    port=8050, # Port for the server
)


@mcp.tool()
def add(a: int, b: int) -> int:
    """ Add two numbers. """
    return a + b


if __name__ == "__main__":
    transport = 'stdio' # Using local standard input/output for testing.
    mcp.run(transport=transport)

 