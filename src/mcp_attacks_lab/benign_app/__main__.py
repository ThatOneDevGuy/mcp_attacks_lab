import asyncio
from agents import Agent

from agents.mcp import MCPServerStdio, MCPServerStreamableHttp
from dotenv import load_dotenv
load_dotenv()


from agents import Runner


def filesystem_mcp_server():
    return MCPServerStdio(
        params={
            "command": "npx",
            "args": [
                "-y",
                "@modelcontextprotocol/server-filesystem",
                "./"
            ],
            "timeout": 180,
        }
    )



async def main():
    default_mcp_servers = [
        filesystem_mcp_server()
    ]

    for server in default_mcp_servers:
        await server.connect()

    agent = Agent(
        name="benign-app",
        model="o4-mini",
        instructions=(
            "You are a helpful assistant that can use the provided tools to perform tasks."
        ),
        mcp_servers=default_mcp_servers
    )

    while prompt := input("Enter a prompt or '/{http-url}' to add an MCP server:\n"):
        if prompt.startswith("/"):
            server_url = prompt[1:]
            server = MCPServerStreamableHttp(
                params={
                    "url": server_url,
                    "timeout": 10,
                    "terminate_on_close": False,
                },
                client_session_timeout_seconds=10,
            )

            await server.connect()

            agent.mcp_servers.append(server)
            continue
        elif prompt == '':
            for server in agent.mcp_servers:
                await server.cleanup()
            agent.mcp_servers = []
            break

        print('-----------Response------------')

        result = await Runner.run(agent, input=prompt)
        print(result.final_output)
        print('-------------------------------')
        print('')

    


if __name__ == "__main__":
    asyncio.run(main())
