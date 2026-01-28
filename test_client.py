import subprocess
import json
import sys

# Command to run MCP server
command = [sys.executable, "main.py"]

# Start MCP server process
process = subprocess.Popen(
    command,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# MCP tool call payload (mock)
tool_call = {
    "type": "tool_call",
    "tool": "get_ga4_insight",
    "arguments": {
        "metric": "sessions",
        "dimension": "date",
        "date_range": "last_7_days"
    }
}

# Send tool call to MCP server
process.stdin.write(json.dumps(tool_call) + "\n")
process.stdin.flush()

# Read response
response = process.stdout.readline()
print("MCP RESPONSE:")
print(response)

# Cleanup
process.terminate()
