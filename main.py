from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# -----------------------------
# Create MCP Server
# -----------------------------
server = Server(
    name="ga4-ai-mcp",
    version="0.1.0"
)

# -----------------------------
# Tool logic (mock GA4)
# -----------------------------
def get_ga4_insight(metric: str, dimension: str, date_range: str):
    # Mock current & previous values
    current_value = 12345
    previous_value = 15000

    change = current_value - previous_value
    change_percent = round((change / previous_value) * 100, 2)

    if change > 0:
        trend = "increased"
    else:
        trend = "decreased"

    insight = (
        f"{metric} has {trend} by {abs(change_percent)}% "
        f"compared to the previous period. "
        f"Current value is {current_value}, "
        f"previous value was {previous_value}."
    )

    return [
        TextContent(
            type="text",
            text=insight
        )
    ]


# -----------------------------
# Tool definition
# -----------------------------
tool = Tool(
    name="get_ga4_insight",
    description="Returns mock GA4 analytics insight",
    inputSchema={
        "type": "object",
        "properties": {
            "metric": {"type": "string"},
            "dimension": {"type": "string"},
            "date_range": {"type": "string"}
        },
        "required": ["metric", "dimension", "date_range"]
    },
    handler=get_ga4_insight
)

# Register tools
server.tools = [tool]

# -----------------------------
# Run MCP server using STDIO
# -----------------------------
def main():
    stdio_server(server)

if __name__ == "__main__":
    main()
