import asyncio
from mcp.client.stdio import stdio_client

async def main():
    async with stdio_client(
        command=["python", "main.py"]
    ) as client:

        # List available tools
        tools = await client.list_tools()
        print("AVAILABLE TOOLS:")
        print(tools)

        # Call GA4 mock tool
        result = await client.call_tool(
            "get_ga4_insight",
            {
                "metric": "sessions",
                "dimension": "date",
                "date_range": "last_7_days"
            }
        )

        print("\nTOOL RESPONSE:")
        print(result)

asyncio.run(main())
