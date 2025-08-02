# Install UV package manager
# https://docs.astral.sh/uv/#highlights
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
# After this re-open powershell. (If you use, VSCode Terminal restart VSCode.)


# Install MCP library
# https://github.com/modelcontextprotocol/python-sdk 

uv init mcp-server-demo
cd mcp-server-demo
uv add "mcp[cli]"
pip install "mcp[cli]"



# Run the file
mcp dev main.py


Resources
https://youtu.be/3K39NJbp2IA 
https://www.youtube.com/watch?v=vzGkSn59rDU 
https://www.youtube.com/watch?v=OX89LkTvNKQ
https://www.youtube.com/watch?v=ASRCJK2aWk0
https://www.youtube.com/watch?v=p0FERNkpyHE
https://www.youtube.com/watch?v=gcqp3Fbv4_o 
https://langchain-ai.github.io/langgraph/concepts/mcp/ 
https://www.youtube.com/watch?v=5xqFjh56AwM 
https://www.youtube.com/watch?v=2hwrxAbw-9Y 