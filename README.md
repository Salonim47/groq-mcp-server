

\# Groq MCP Server



A beginner-friendly Python Model Context Protocol (MCP) server developed while completing the Build an MCP Server course.



\## Features



\- Custom MCP tools

\- MCP resources

\- Reusable MCP prompts

\- Streamable HTTP transport

\- Passing data between MCP tools using UUID handles

\- Progress notifications for long-running tools

\- Local MCP Inspector integration



\## Technologies Used



\- Python

\- Model Context Protocol (MCP)

\- Groq (where integrated)

\- Anaconda

\- MCP Inspector



\## MCP Components



\### Tools

\- greet

\- add

\- create\_study\_plan

\- add\_study\_task

\- process\_demo\_items



\### Resource

\- spring\_workshop\_agenda


\### default 
[![M8ven Score](https://m8ven.ai/badge/mcp/salonim47-groq-mcp-server-2yjgff?v=fb95fe7fcd1adb7a292542285b6c8108)](https://m8ven.ai/mcp/salonim47-groq-mcp-server-2yjgff?s=readme)


\### Prompt

\- explain\_topic



\## Run Locally



Install the dependencies:



```bash

python -m pip install -r requirements.txt

```



Start the server:



```bash

python mcp\_demo.py

```



Local HTTP endpoint:



```text

http://localhost:8000/mcp

```



\## Security



API keys and other secrets should be stored in environment variables, not committed to GitHub.



\## Learning Journey



This project was developed through 13 lessons covering MCP server development.



