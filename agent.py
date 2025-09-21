from mcp import StdioServerParameters
from smolagents import ToolCallingAgent, ToolCollection, LiteLLMModel

llm = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:7b-instruct",
    api_base="http://localhost:11434",
    num_ctx=8192,
    temperature=0.1,  # Lower temperature for more consistent JSON
    max_tokens=512,   # Limit response length
)

server_params = StdioServerParameters(
    command="uv",
    args=["run", "server.py"],  # Fixed typo: "anrgs" -> "args"
    environment=None,
)

try:
    with ToolCollection.from_mcp(server_params, trust_remote_code=True) as tools_collection:
        agent = ToolCallingAgent(model=llm, tools=[*tools_collection.tools])
        result = agent.run("what is ARM stock price?")
        print(f"Agent response: {result}")
except Exception as e:
    print(f"Error: {e}")
    print("Make sure:")
    print("1. Ollama is running: ollama serve")
    print("2. The model is pulled: ollama pull qwen2.5:7b-instruct")
    print("3. Dependencies are installed: pip install yfinance mcp fastmcp smolagents")